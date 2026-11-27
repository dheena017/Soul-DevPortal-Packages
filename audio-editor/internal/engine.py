"""Core waveform region validator, Pedalboard/FFmpeg DSP compiler, and waveform/silence analyzer for audio-editor."""

import math
from typing import Dict, List

from .models import (
    DSPNode,
    EditGraphPlan,
    EditGraphRequest,
    EffectType,
    RegionSelection,
    RegionValidationResult,
    SilenceDetectRequest,
    SilenceDetectResult,
    WaveformPeaksRequest,
    WaveformPeaksResult,
)

EFFECT_PRESETS: Dict[str, List[DSPNode]] = {
    "vocal_warmth": [
        DSPNode(id="hp", effect=EffectType.HIGHPASS, params={"cutoff_hz": 85.0}),
        DSPNode(id="comp", effect=EffectType.COMPRESSOR, params={"threshold_db": -18.0, "ratio": 3.5, "attack_ms": 8.0, "release_ms": 80.0}),
        DSPNode(id="lim", effect=EffectType.LIMITER, params={"threshold_db": -1.0, "release_ms": 50.0}),
    ],
    "radio_punch": [
        DSPNode(id="hp", effect=EffectType.HIGHPASS, params={"cutoff_hz": 100.0}),
        DSPNode(id="comp", effect=EffectType.COMPRESSOR, params={"threshold_db": -22.0, "ratio": 6.0, "attack_ms": 4.0, "release_ms": 45.0}),
        DSPNode(id="gain", effect=EffectType.GAIN, params={"gain_db": 3.0}),
        DSPNode(id="lim", effect=EffectType.LIMITER, params={"threshold_db": -0.5, "release_ms": 30.0}),
    ],
    "podcast_clean": [
        DSPNode(id="hp", effect=EffectType.HIGHPASS, params={"cutoff_hz": 80.0}),
        DSPNode(id="gate", effect=EffectType.NOISE_GATE, params={"threshold_db": -42.0, "ratio": 4.0, "attack_ms": 5.0, "release_ms": 120.0}),
        DSPNode(id="comp", effect=EffectType.COMPRESSOR, params={"threshold_db": -18.0, "ratio": 3.0, "attack_ms": 10.0, "release_ms": 90.0}),
        DSPNode(id="norm", effect=EffectType.NORMALIZE, params={"target_lufs": -16.0, "true_peak_db": -1.5}),
    ],
    "lofi_warm": [
        DSPNode(id="hp", effect=EffectType.HIGHPASS, params={"cutoff_hz": 140.0}),
        DSPNode(id="lp", effect=EffectType.LOWPASS, params={"cutoff_hz": 4500.0}),
        DSPNode(id="rev", effect=EffectType.REVERB, params={"room_size": 0.45, "wet_level": 0.2}),
    ],
}


def validate_regions(regions: List[RegionSelection], source_duration_sec: float) -> RegionValidationResult:
    """Validate trim/keep regions against source duration and check for overlaps."""
    errors: List[str] = []
    if not regions:
        return RegionValidationResult(valid=True, output_duration_sec=round(source_duration_sec, 4))

    sorted_regions = sorted(regions, key=lambda r: r.start_sec)
    total_dur = 0.0
    prev_end = -1.0
    for idx, reg in enumerate(sorted_regions):
        if reg.end_sec <= reg.start_sec:
            errors.append(f"Region {idx}: end_sec ({reg.end_sec}) must be greater than start_sec ({reg.start_sec}).")
        if reg.end_sec > source_duration_sec:
            errors.append(f"Region {idx}: end_sec ({reg.end_sec}) exceeds source duration ({source_duration_sec}).")
        dur = max(0.0, reg.end_sec - reg.start_sec)
        if reg.fade_in_sec + reg.fade_out_sec > dur:
            errors.append(f"Region {idx}: combined fade_in + fade_out exceeds region duration ({dur:.3f}s).")
        if reg.start_sec < prev_end:
            errors.append(f"Region {idx}: overlaps previous region ending at {prev_end:.3f}s.")
        prev_end = max(prev_end, reg.end_sec)
        total_dur += dur

    return RegionValidationResult(
        valid=len(errors) == 0,
        output_duration_sec=round(total_dur, 4),
        errors=errors,
    )


def compile_dsp_chain(nodes: List[DSPNode]) -> tuple[str, List[Dict[str, object]], float]:
    """Compile DSP nodes into an FFmpeg -af filter string and Pedalboard stage descriptors."""
    af_parts: List[str] = []
    pb_stages: List[Dict[str, object]] = []
    net_gain_db = 0.0

    for node in nodes:
        if not node.enabled:
            continue
        p = node.params
        if node.effect == EffectType.GAIN:
            gain_db = float(p.get("gain_db", 0.0))
            net_gain_db += gain_db
            af_parts.append(f"volume={gain_db:.2f}dB")
            pb_stages.append({"plugin": "Gain", "gain_db": gain_db})
        elif node.effect == EffectType.HIGHPASS:
            cutoff = float(p.get("cutoff_hz", 80.0))
            af_parts.append(f"highpass=f={cutoff:.1f}")
            pb_stages.append({"plugin": "HighpassFilter", "cutoff_frequency_hz": cutoff})
        elif node.effect == EffectType.LOWPASS:
            cutoff = float(p.get("cutoff_hz", 12000.0))
            af_parts.append(f"lowpass=f={cutoff:.1f}")
            pb_stages.append({"plugin": "LowpassFilter", "cutoff_frequency_hz": cutoff})
        elif node.effect == EffectType.BANDPASS:
            center = float(p.get("center_hz", 1000.0))
            q = max(0.1, float(p.get("q", 1.0)))
            width_hz = center / q
            af_parts.append(f"bandpass=f={center:.1f}:width_type=h:w={width_hz:.1f}")
            pb_stages.append({"plugin": "BandpassFilter", "center_frequency_hz": center, "q": q})
        elif node.effect == EffectType.COMPRESSOR:
            thresh = float(p.get("threshold_db", -18.0))
            ratio = float(p.get("ratio", 4.0))
            attack = float(p.get("attack_ms", 5.0))
            release = float(p.get("release_ms", 50.0))
            af_parts.append(f"acompressor=threshold={thresh:.1f}dB:ratio={ratio:.2f}:attack={attack:.1f}:release={release:.1f}")
            pb_stages.append({"plugin": "Compressor", "threshold_db": thresh, "ratio": ratio, "attack_ms": attack, "release_ms": release})
        elif node.effect == EffectType.LIMITER:
            thresh = float(p.get("threshold_db", -1.0))
            release = float(p.get("release_ms", 50.0))
            linear_limit = max(0.0625, min(1.0, 10 ** (thresh / 20.0)))
            af_parts.append(f"alimiter=limit={linear_limit:.4f}:release={release:.1f}")
            pb_stages.append({"plugin": "Limiter", "threshold_db": thresh, "release_ms": release})
        elif node.effect == EffectType.NOISE_GATE:
            thresh = float(p.get("threshold_db", -40.0))
            ratio = float(p.get("ratio", 4.0))
            attack = float(p.get("attack_ms", 5.0))
            release = float(p.get("release_ms", 100.0))
            linear_thresh = max(0.0001, min(1.0, 10 ** (thresh / 20.0)))
            af_parts.append(f"agate=threshold={linear_thresh:.5f}:ratio={ratio:.2f}:attack={attack:.1f}:release={release:.1f}")
            pb_stages.append({"plugin": "NoiseGate", "threshold_db": thresh, "ratio": ratio, "attack_ms": attack, "release_ms": release})
        elif node.effect == EffectType.NORMALIZE:
            target_lufs = float(p.get("target_lufs", -16.0))
            true_peak = float(p.get("true_peak_db", -1.5))
            lra = float(p.get("lra", 11.0))
            af_parts.append(f"loudnorm=I={target_lufs:.1f}:TP={true_peak:.1f}:LRA={lra:.1f}")
            pb_stages.append({"plugin": "LoudnessNormalize", "target_lufs": target_lufs, "true_peak_db": true_peak})
        elif node.effect == EffectType.REVERB:
            room = float(p.get("room_size", 0.35))
            wet = float(p.get("wet_level", 0.25))
            af_parts.append(f"aecho=0.8:0.88:{int(room * 120)}:{wet:.2f}")
            pb_stages.append({"plugin": "Reverb", "room_size": room, "wet_level": wet})
        elif node.effect == EffectType.DELAY:
            delay_ms = float(p.get("delay_ms", 250.0))
            feedback = float(p.get("feedback", 0.3))
            af_parts.append(f"aecho=0.8:0.9:{int(delay_ms)}:{feedback:.2f}")
            pb_stages.append({"plugin": "Delay", "delay_seconds": delay_ms / 1000.0, "feedback": feedback})

    return ",".join(af_parts) if af_parts else "anull", pb_stages, round(net_gain_db, 2)


def _build_region_filter_complex(regions: List[RegionSelection], af_chain: str) -> str:
    """Build an FFmpeg filter_complex graph that trims, fades, concatenates regions, and applies DSP."""
    if not regions:
        return f"[0:a]{af_chain}[outa]"

    sorted_regions = sorted(regions, key=lambda r: r.start_sec)
    chains: List[str] = []
    labels: List[str] = []
    for idx, reg in enumerate(sorted_regions):
        dur = reg.end_sec - reg.start_sec
        filters = [f"atrim=start={reg.start_sec:.4f}:end={reg.end_sec:.4f}", "asetpts=PTS-STARTPTS"]
        if reg.fade_in_sec > 0:
            filters.append(f"afade=t=in:st=0:d={reg.fade_in_sec:.4f}")
        if reg.fade_out_sec > 0:
            fade_start = max(0.0, dur - reg.fade_out_sec)
            filters.append(f"afade=t=out:st={fade_start:.4f}:d={reg.fade_out_sec:.4f}")
        label = f"[r{idx}]"
        chains.append(f"[0:a]{','.join(filters)}{label}")
        labels.append(label)

    if len(labels) == 1:
        chains.append(f"{labels[0]}{af_chain}[outa]")
    else:
        chains.append(f"{''.join(labels)}concat=n={len(labels)}:v=0:a=1[joined]")
        chains.append(f"[joined]{af_chain}[outa]")
    return ";".join(chains)


def _estimate_output_bytes(duration_sec: float, sample_rate_hz: int, channels: int, output_format: str) -> int:
    """Estimate output file size in bytes based on format, sample rate, and channels."""
    fmt = output_format.lower().lstrip(".")
    if fmt == "wav":
        # 16-bit PCM WAV + 44-byte header
        return int(round(duration_sec * sample_rate_hz * channels * 2)) + 44
    if fmt == "flac":
        return int(round(duration_sec * sample_rate_hz * channels * 2 * 0.55))
    if fmt in {"mp3", "aac", "m4a", "ogg", "opus"}:
        # Assume ~192 kbps compressed stream
        return int(round(duration_sec * (192_000 / 8)))
    return int(round(duration_sec * sample_rate_hz * channels * 2))


def plan_edit_graph(req: EditGraphRequest) -> EditGraphPlan:
    """Validate regions and compile the full DSP graph, FFmpeg filter_complex, and CLI args."""
    reg_res = validate_regions(req.regions, req.source_duration_sec)
    af_chain, pb_stages, net_gain_db = compile_dsp_chain(req.dsp_chain)
    filter_complex = _build_region_filter_complex(req.regions, af_chain) if reg_res.valid else ""

    out_path = req.output_path or f"output.{req.output_format.lower().lstrip('.')}"
    cmd_args: List[str] = []
    if reg_res.valid:
        cmd_args = [
            "ffmpeg",
            "-y",
            "-i",
            req.input_path,
            "-filter_complex",
            filter_complex,
            "-map",
            "[outa]",
            "-ar",
            str(req.sample_rate_hz),
            "-ac",
            str(req.channels),
            out_path,
        ]

    est_bytes = _estimate_output_bytes(
        reg_res.output_duration_sec,
        req.sample_rate_hz,
        req.channels,
        req.output_format,
    )

    return EditGraphPlan(
        valid=reg_res.valid,
        output_duration_sec=reg_res.output_duration_sec,
        ffmpeg_af_chain=af_chain,
        ffmpeg_filter_complex=filter_complex,
        ffmpeg_command_args=cmd_args,
        pedalboard_stages=pb_stages,
        estimated_peak_gain_db=net_gain_db,
        estimated_output_bytes=est_bytes,
        errors=reg_res.errors,
    )


def compute_waveform_peaks(req: WaveformPeaksRequest) -> WaveformPeaksResult:
    """Downsample PCM samples into min/max/RMS buckets and compute dBFS & clipping stats."""
    samples = req.samples
    n = len(samples)
    buckets = min(req.num_buckets, n)

    peaks_min: List[float] = []
    peaks_max: List[float] = []
    rms_buckets: List[float] = []

    for b in range(buckets):
        start = (b * n) // buckets
        end = max(start + 1, ((b + 1) * n) // buckets)
        chunk = samples[start:end]
        peaks_min.append(round(min(chunk), 6))
        peaks_max.append(round(max(chunk), 6))
        rms = math.sqrt(sum(x * x for x in chunk) / len(chunk))
        rms_buckets.append(round(rms, 6))

    peak_abs = max(abs(x) for x in samples)
    total_rms = math.sqrt(sum(x * x for x in samples) / n)
    peak_dbfs = round(20.0 * math.log10(max(peak_abs, 1e-9)), 2)
    rms_dbfs = round(20.0 * math.log10(max(total_rms, 1e-9)), 2)
    clipped = sum(1 for x in samples if abs(x) >= 1.0)

    return WaveformPeaksResult(
        num_buckets=buckets,
        peaks_min=peaks_min,
        peaks_max=peaks_max,
        rms_buckets=rms_buckets,
        peak_dbfs=peak_dbfs,
        rms_dbfs=rms_dbfs,
        clipped_samples=clipped,
    )


def detect_silence_regions(req: SilenceDetectRequest) -> SilenceDetectResult:
    """Detect silent spans below threshold_db and derive non-silent keep regions."""
    samples = req.samples
    sr = req.sample_rate_hz
    total_dur = len(samples) / sr
    thresh_lin = 10.0 ** (req.threshold_db / 20.0)
    min_samples = max(1, int(round(req.min_silence_sec * sr)))

    silent_spans: List[tuple[float, float]] = []
    run_start: int | None = None

    for idx, amp in enumerate(samples):
        if abs(amp) <= thresh_lin:
            if run_start is None:
                run_start = idx
        else:
            if run_start is not None and (idx - run_start) >= min_samples:
                silent_spans.append((run_start / sr, idx / sr))
            run_start = None

    if run_start is not None and (len(samples) - run_start) >= min_samples:
        silent_spans.append((run_start / sr, len(samples) / sr))

    silent_regions = [
        RegionSelection(start_sec=round(s, 4), end_sec=round(e, 4))
        for s, e in silent_spans
    ]

    keep_regions: List[RegionSelection] = []
    cursor = 0.0
    for s, e in silent_spans:
        if s > cursor:
            keep_end = min(total_dur, s + req.padding_sec)
            keep_regions.append(RegionSelection(start_sec=round(cursor, 4), end_sec=round(keep_end, 4)))
        cursor = total_dur if e >= total_dur else max(cursor, e - req.padding_sec)

    if total_dur > cursor:
        keep_regions.append(RegionSelection(start_sec=round(cursor, 4), end_sec=round(total_dur, 4)))

    return SilenceDetectResult(
        source_duration_sec=round(total_dur, 4),
        silent_regions=silent_regions,
        keep_regions=keep_regions,
    )
