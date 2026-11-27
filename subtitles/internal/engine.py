"""Core internal engine for subtitles."""

import re
from typing import List
from .models import (
    ReadabilityIssue,
    ReadabilityReport,
    SubtitleCue,
    WordTimestamp,
)

_TS_RE = re.compile(r"(?:(\d{1,2}):)?(\d{2}):(\d{2})[,.](\d{3})")


def _parse_ts(ts: str) -> float:
    m = _TS_RE.match(ts.strip())
    if not m:
        raise ValueError(f"Invalid subtitle timestamp: '{ts}'")
    h = int(m.group(1) or 0)
    minutes = int(m.group(2))
    secs = int(m.group(3))
    ms = int(m.group(4))
    return round(h * 3600 + minutes * 60 + secs + ms / 1000.0, 3)


def _fmt_ts(seconds: float, sep: str) -> str:
    total_ms = int(round(max(0.0, seconds) * 1000))
    ms = total_ms % 1000
    total_s = total_ms // 1000
    s = total_s % 60
    total_m = total_s // 60
    m = total_m % 60
    h = total_m // 60
    return f"{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}"


def parse_srt(content: str) -> List[SubtitleCue]:
    """Parse SRT subtitle text into SubtitleCue items."""
    blocks = re.split(r"\r?\n\s*\r?\n", content.strip())
    cues: List[SubtitleCue] = []
    for block in blocks:
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        if not lines:
            continue
        arrow_idx = next((i for i, ln in enumerate(lines) if "-->" in ln), -1)
        if arrow_idx == -1:
            raise ValueError(f"Missing '-->' timing line in SRT block: {lines[0]}")
        start_str, end_str = [p.strip().split()[0] for p in lines[arrow_idx].split("-->", 1)]
        text = "\n".join(lines[arrow_idx + 1 :]).strip()
        if not text:
            continue
        cues.append(
            SubtitleCue(
                index=len(cues) + 1,
                start_sec=_parse_ts(start_str),
                end_sec=_parse_ts(end_str),
                text=text,
            )
        )
    return cues


def parse_vtt(content: str) -> List[SubtitleCue]:
    """Parse WebVTT subtitle text into SubtitleCue items."""
    cleaned = content.lstrip("\ufeff").strip()
    if not cleaned.startswith("WEBVTT"):
        raise ValueError("WebVTT content must start with 'WEBVTT'")
    body = re.sub(r"^WEBVTT[^\n]*\r?\n", "", cleaned, count=1).strip()
    if not body:
        return []
    return parse_srt(body)


def serialize_srt(cues: List[SubtitleCue]) -> str:
    """Serialize SubtitleCue items into SRT format."""
    blocks: List[str] = []
    for i, cue in enumerate(cues, start=1):
        blocks.append(f"{i}\n{_fmt_ts(cue.start_sec, ',')} --> {_fmt_ts(cue.end_sec, ',')}\n{cue.text}")
    return "\n\n".join(blocks) + ("\n" if blocks else "")


def serialize_vtt(cues: List[SubtitleCue]) -> str:
    """Serialize SubtitleCue items into WebVTT format."""
    blocks: List[str] = ["WEBVTT"]
    for cue in cues:
        blocks.append(f"{_fmt_ts(cue.start_sec, '.')} --> {_fmt_ts(cue.end_sec, '.')}\n{cue.text}")
    return "\n\n".join(blocks) + "\n"


def check_readability(
    cues: List[SubtitleCue],
    max_cps: float = 20.0,
    min_duration_sec: float = 0.7,
    max_duration_sec: float = 7.0,
) -> ReadabilityReport:
    """Check caption readability using characters-per-second (CPS) and duration thresholds."""
    if not cues:
        return ReadabilityReport(total_cues=0, avg_cps=0.0, max_cps=0.0, passed=True, issues=[])

    issues: List[ReadabilityIssue] = []
    cps_list: List[float] = []

    for cue in cues:
        dur = round(cue.end_sec - cue.start_sec, 3)
        char_count = len(cue.text.replace("\n", " ").strip())
        cps = round(char_count / max(dur, 0.001), 2)
        cps_list.append(cps)

        if cps > max_cps:
            issues.append(
                ReadabilityIssue(
                    cue_index=cue.index,
                    cps=cps,
                    duration_sec=dur,
                    reason=f"Reading speed {cps} CPS exceeds limit {max_cps} CPS",
                )
            )
        if dur < min_duration_sec:
            issues.append(
                ReadabilityIssue(
                    cue_index=cue.index,
                    cps=cps,
                    duration_sec=dur,
                    reason=f"Duration {dur}s is below minimum {min_duration_sec}s",
                )
            )
        elif dur > max_duration_sec:
            issues.append(
                ReadabilityIssue(
                    cue_index=cue.index,
                    cps=cps,
                    duration_sec=dur,
                    reason=f"Duration {dur}s exceeds maximum {max_duration_sec}s",
                )
            )

    return ReadabilityReport(
        total_cues=len(cues),
        avg_cps=round(sum(cps_list) / len(cps_list), 2),
        max_cps=max(cps_list),
        passed=len(issues) == 0,
        issues=issues,
    )


def group_karaoke_words(
    words: List[WordTimestamp],
    max_chars: int = 42,
    max_duration_sec: float = 4.0,
) -> List[SubtitleCue]:
    """Group word-level ASR timestamps into readable subtitle cues."""
    ordered = sorted(words, key=lambda w: w.start_sec)
    cues: List[SubtitleCue] = []
    bucket: List[WordTimestamp] = []

    def _flush() -> None:
        if not bucket:
            return
        cues.append(
            SubtitleCue(
                index=len(cues) + 1,
                start_sec=bucket[0].start_sec,
                end_sec=bucket[-1].end_sec,
                text=" ".join(w.word.strip() for w in bucket),
            )
        )
        bucket.clear()

    for w in ordered:
        if not bucket:
            bucket.append(w)
            continue
        candidate_text = " ".join([*(b.word.strip() for b in bucket), w.word.strip()])
        candidate_dur = w.end_sec - bucket[0].start_sec
        if len(candidate_text) > max_chars or candidate_dur > max_duration_sec:
            _flush()
        bucket.append(w)

    _flush()
    return cues
