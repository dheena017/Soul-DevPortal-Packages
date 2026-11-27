"""Core internal engine for text-video-edit: word-level transcript diff-to-EDL cut engine + FFmpeg filter builder."""

import difflib
import re
from typing import List, Tuple
from .models import (
    EDLAction,
    EDLCutEntry,
    TextVideoEditPlan,
    TimeRange,
    TranscriptEditRequest,
    WordToken,
)


def _normalize_word(word: str) -> str:
    return re.sub(r"[^a-z0-9']+", "", word.lower())


def build_ffmpeg_select_expr(kept_ranges: List[TimeRange]) -> Tuple[str, str, str]:
    """Build FFmpeg select, aselect, and combined filter_complex expressions for kept time ranges."""
    if not kept_ranges:
        return "select='0',setpts=N/FRAME_RATE/TB", "aselect='0',asetpts=N/SR/TB", ""

    clauses = [f"between(t,{r.start_sec:.3f},{r.end_sec:.3f})" for r in kept_ranges]
    expr = "+".join(clauses)
    v_filter = f"select='{expr}',setpts=N/FRAME_RATE/TB"
    a_filter = f"aselect='{expr}',asetpts=N/SR/TB"
    filter_complex = f"[0:v]{v_filter}[v];[0:a]{a_filter}[a]"
    return v_filter, a_filter, filter_complex


def diff_transcript_to_edl(req: TranscriptEditRequest) -> TextVideoEditPlan:
    """Diff original word-level transcript against edited text to produce kept/cut ranges and FFmpeg filters."""
    orig_tokens: List[WordToken] = req.original_words
    orig_norm = [_normalize_word(w.word) for w in orig_tokens]
    edited_raw = re.findall(r"\S+", req.edited_text)
    edited_norm = [_normalize_word(w) for w in edited_raw]

    matcher = difflib.SequenceMatcher(a=orig_norm, b=edited_norm, autojunk=False)
    keep_flags = [False] * len(orig_tokens)
    for tag, i1, i2, _j1, _j2 in matcher.get_opcodes():
        if tag == "equal":
            for idx in range(i1, i2):
                keep_flags[idx] = True

    total_end = max(w.end_sec for w in orig_tokens)
    total_start = min(w.start_sec for w in orig_tokens)
    original_duration = round(max(0.0, total_end - total_start), 3)

    # Group contiguous kept/cut word spans
    raw_kept: List[Tuple[float, float]] = []
    edl_entries: List[EDLCutEntry] = []

    i = 0
    entry_idx = 0
    while i < len(orig_tokens):
        flag = keep_flags[i]
        j = i + 1
        while j < len(orig_tokens) and keep_flags[j] == flag:
            j += 1
        span_words = orig_tokens[i:j]
        span_start = span_words[0].start_sec
        span_end = span_words[-1].end_sec
        span_text = " ".join(w.word for w in span_words)

        if flag:
            padded_start = max(0.0, round(span_start - req.padding_sec, 3))
            padded_end = min(total_end, round(span_end + req.padding_sec, 3))
            raw_kept.append((padded_start, padded_end))
            edl_entries.append(
                EDLCutEntry(
                    index=entry_idx,
                    action=EDLAction.KEEP,
                    start_sec=padded_start,
                    end_sec=padded_end,
                    text=span_text,
                )
            )
        else:
            edl_entries.append(
                EDLCutEntry(
                    index=entry_idx,
                    action=EDLAction.CUT,
                    start_sec=round(span_start, 3),
                    end_sec=round(span_end, 3),
                    text=span_text,
                )
            )
        entry_idx += 1
        i = j

    # Merge overlapping or closely adjacent kept ranges
    merged_kept: List[Tuple[float, float]] = []
    for start, end in sorted(raw_kept):
        if not merged_kept:
            merged_kept.append((start, end))
        else:
            prev_s, prev_e = merged_kept[-1]
            if start <= prev_e + req.min_gap_merge_sec:
                merged_kept[-1] = (prev_s, max(prev_e, end))
            else:
                merged_kept.append((start, end))

    kept_ranges = [
        TimeRange(start_sec=round(s, 3), end_sec=round(e, 3), duration_sec=round(e - s, 3))
        for s, e in merged_kept
        if e > s
    ]

    # Compute complement cut ranges within [total_start, total_end]
    cut_ranges: List[TimeRange] = []
    cursor = total_start
    for kr in kept_ranges:
        if kr.start_sec > cursor:
            cut_ranges.append(
                TimeRange(
                    start_sec=round(cursor, 3),
                    end_sec=kr.start_sec,
                    duration_sec=round(kr.start_sec - cursor, 3),
                )
            )
        cursor = max(cursor, kr.end_sec)
    if cursor < total_end:
        cut_ranges.append(
            TimeRange(
                start_sec=round(cursor, 3),
                end_sec=round(total_end, 3),
                duration_sec=round(total_end - cursor, 3),
            )
        )

    edited_duration = round(sum(r.duration_sec for r in kept_ranges), 3)
    time_saved = round(max(0.0, original_duration - edited_duration), 3)
    v_filter, a_filter, filter_complex = build_ffmpeg_select_expr(kept_ranges)

    return TextVideoEditPlan(
        kept_ranges=kept_ranges,
        cut_ranges=cut_ranges,
        edl_entries=edl_entries,
        original_duration_sec=original_duration,
        edited_duration_sec=edited_duration,
        time_saved_sec=time_saved,
        ffmpeg_select_filter=v_filter,
        ffmpeg_aselect_filter=a_filter,
        ffmpeg_filter_complex=filter_complex,
    )
