"""Core internal engine for scriptwriter (Fountain screenplay parser & shot-list extractor)."""

import re
from typing import List, Optional
from .models import ParsedScreenplay, ScriptElement, ShotItem

_SCENE_HEADING_RE = re.compile(
    r"^(INT\.?/EXT\.?|EXT\.?/INT\.?|INT\.?|EXT\.?|EST\.?|I/E)\s+.+",
    re.IGNORECASE,
)
_TRANSITION_RE = re.compile(r"^[A-Z0-9\s]+TO:$")


def _is_character_cue(line: str, prev_blank: bool, next_non_blank: bool) -> bool:
    if not prev_blank or not next_non_blank:
        return False
    if line.startswith("@"):
        return True
    cleaned = re.sub(r"\s*\(.*?\)\s*$", "", line).strip()
    if not cleaned or len(cleaned) > 45:
        return False
    return cleaned == cleaned.upper() and any(ch.isalpha() for ch in cleaned)


def parse_fountain(fountain_text: str, title: Optional[str] = None) -> ParsedScreenplay:
    """Parse Fountain-formatted screenplay text into structured elements."""
    raw_lines = fountain_text.splitlines()
    elements: List[ScriptElement] = []
    characters_seen: List[str] = []
    in_dialogue = False
    scene_count = 0

    for idx, raw in enumerate(raw_lines):
        line = raw.strip()
        if not line:
            in_dialogue = False
            continue

        prev_blank = idx == 0 or not raw_lines[idx - 1].strip()
        next_non_blank = idx + 1 < len(raw_lines) and bool(raw_lines[idx + 1].strip())

        if line.startswith(".") and len(line) > 1 and not line.startswith(".."):
            elements.append(ScriptElement(type="scene_heading", text=line[1:].strip(), line_number=idx + 1))
            scene_count += 1
            in_dialogue = False
        elif _SCENE_HEADING_RE.match(line):
            elements.append(ScriptElement(type="scene_heading", text=line, line_number=idx + 1))
            scene_count += 1
            in_dialogue = False
        elif line.startswith(">") and not line.endswith("<"):
            elements.append(ScriptElement(type="transition", text=line[1:].strip(), line_number=idx + 1))
            in_dialogue = False
        elif _TRANSITION_RE.match(line) and prev_blank:
            elements.append(ScriptElement(type="transition", text=line, line_number=idx + 1))
            in_dialogue = False
        elif in_dialogue and line.startswith("(") and line.endswith(")"):
            elements.append(ScriptElement(type="parenthetical", text=line, line_number=idx + 1))
        elif in_dialogue:
            elements.append(ScriptElement(type="dialogue", text=line, line_number=idx + 1))
        elif _is_character_cue(line, prev_blank, next_non_blank):
            char_name = line.lstrip("@").strip()
            char_base = re.sub(r"\s*\(.*?\)\s*$", "", char_name).strip()
            if char_base and char_base not in characters_seen:
                characters_seen.append(char_base)
            elements.append(ScriptElement(type="character", text=char_name, line_number=idx + 1))
            in_dialogue = True
        else:
            elements.append(ScriptElement(type="action", text=line, line_number=idx + 1))
            in_dialogue = False

    # Standard screenplay heuristic: ~55 lines per page (~1 min per page)
    non_empty = sum(1 for l in raw_lines if l.strip())
    est_minutes = round(max(0.25, non_empty / 40.0), 2)

    return ParsedScreenplay(
        title=title,
        elements=elements,
        scene_count=scene_count,
        character_names=characters_seen,
        estimated_minutes=est_minutes,
    )


def _split_slugline(slugline: str) -> tuple[str, str, str]:
    match = re.match(r"^(INT\.?/EXT\.?|EXT\.?/INT\.?|INT\.?|EXT\.?|EST\.?|I/E)\s+(.*)$", slugline, re.I)
    if not match:
        return ("INT/EXT", slugline, "UNSPECIFIED")
    int_ext = match.group(1).upper().rstrip(".")
    rest = match.group(2).strip()
    if " - " in rest:
        loc, tod = rest.rsplit(" - ", 1)
        return (int_ext, loc.strip(), tod.strip().upper())
    return (int_ext, rest, "UNSPECIFIED")


def extract_shot_list(screenplay: ParsedScreenplay) -> List[ShotItem]:
    """Extract a production shot list from a parsed screenplay."""
    shots: List[ShotItem] = []
    current_slug: Optional[str] = None
    current_chars: List[str] = []
    current_actions: List[str] = []
    scene_num = 0

    def flush_scene() -> None:
        if current_slug is None:
            return
        int_ext, loc, tod = _split_slugline(current_slug)
        if len(current_chars) >= 2:
            suggested = "Master Wide + Over-the-Shoulder Two-Shot"
        elif len(current_chars) == 1:
            suggested = "Medium Close-Up (MCU) + Insert"
        else:
            suggested = "Establishing Wide Shot"
        summary = " ".join(current_actions)[:180] if current_actions else "Visual beat"
        shots.append(
            ShotItem(
                scene_number=scene_num,
                slugline=current_slug,
                int_ext=int_ext,
                location=loc,
                time_of_day=tod,
                characters=list(current_chars),
                suggested_shot=suggested,
                action_summary=summary,
            )
        )

    for el in screenplay.elements:
        if el.type == "scene_heading":
            flush_scene()
            scene_num += 1
            current_slug = el.text
            current_chars = []
            current_actions = []
        elif el.type == "character" and current_slug is not None:
            base = re.sub(r"\s*\(.*?\)\s*$", "", el.text).strip()
            if base and base not in current_chars:
                current_chars.append(base)
        elif el.type == "action" and current_slug is not None:
            current_actions.append(el.text)

    flush_scene()
    return shots
