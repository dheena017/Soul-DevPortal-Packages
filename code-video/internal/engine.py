"""Core internal engine for code-video (line diffing & typing animation timeline builder)."""

import difflib
from typing import List
from .models import (
    CodeDiffResult,
    CodeLineDiff,
    CodeSlideSpec,
    CodeTimeline,
    TypingStep,
)


def compute_code_diff(before_code: str, after_code: str, language: str = "python") -> CodeDiffResult:
    """Compute a structured line-by-line diff between two code snippets."""
    before_lines = before_code.splitlines()
    after_lines = after_code.splitlines()
    matcher = difflib.SequenceMatcher(a=before_lines, b=after_lines)

    diffs: List[CodeLineDiff] = []
    added = removed = unchanged = 0

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            for offset in range(i2 - i1):
                diffs.append(
                    CodeLineDiff(
                        op="keep",
                        line_number_before=i1 + offset + 1,
                        line_number_after=j1 + offset + 1,
                        content=before_lines[i1 + offset],
                    )
                )
                unchanged += 1
        elif tag in ("replace", "delete"):
            for idx in range(i1, i2):
                diffs.append(
                    CodeLineDiff(
                        op="delete",
                        line_number_before=idx + 1,
                        line_number_after=None,
                        content=before_lines[idx],
                    )
                )
                removed += 1
            if tag == "replace":
                for idx in range(j1, j2):
                    diffs.append(
                        CodeLineDiff(
                            op="insert",
                            line_number_before=None,
                            line_number_after=idx + 1,
                            content=after_lines[idx],
                        )
                    )
                    added += 1
        elif tag == "insert":
            for idx in range(j1, j2):
                diffs.append(
                    CodeLineDiff(
                        op="insert",
                        line_number_before=None,
                        line_number_after=idx + 1,
                        content=after_lines[idx],
                    )
                )
                added += 1

    return CodeDiffResult(
        language=language,
        added_lines=added,
        removed_lines=removed,
        unchanged_lines=unchanged,
        lines=diffs,
    )


def build_code_timeline(slides: List[CodeSlideSpec], chars_per_sec: float = 35.0) -> CodeTimeline:
    """Build an animated typing & diff-highlight timeline across sequential code slides."""
    if not slides:
        raise ValueError("slides must not be empty")

    steps: List[TypingStep] = []
    cursor_sec = 0.0
    prev_code = ""

    for idx, slide in enumerate(slides):
        diff = compute_code_diff(prev_code, slide.code, slide.language)
        inserted_lines = [d for d in diff.lines if d.op == "insert"]
        typed_chars = sum(len(d.content) for d in inserted_lines)
        highlighted = [
            d.line_number_after for d in inserted_lines if d.line_number_after is not None
        ]

        typing_dur = typed_chars / chars_per_sec if typed_chars > 0 else 0.3
        step_dur = typing_dur + slide.hold_sec
        start_sec = round(cursor_sec, 3)
        end_sec = round(cursor_sec + step_dur, 3)

        steps.append(
            TypingStep(
                slide_index=idx,
                title=slide.title,
                start_sec=start_sec,
                end_sec=end_sec,
                typed_chars=typed_chars,
                highlighted_lines=highlighted,
                diff_from_prev=diff.lines,
            )
        )
        cursor_sec = end_sec
        prev_code = slide.code

    return CodeTimeline(total_duration_sec=round(cursor_sec, 3), steps=steps)
