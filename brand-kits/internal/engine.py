"""Core internal engine for brand-kits: Tailwind 4 @theme CSS generator + SQLite WAL CRUD store."""

import json
import re
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional
from .models import (
    BrandColor,
    BrandFonts,
    BrandKit,
    BrandKitCreate,
    BrandKitUpdate,
    TailwindThemeResponse,
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _sanitize_token_name(name: str) -> str:
    cleaned = re.sub(r"[^a-z0-9-]+", "-", name.strip().lower()).strip("-")
    return cleaned or "token"


def generate_tailwind_theme(kit: BrandKit) -> TailwindThemeResponse:
    """Generate a Tailwind CSS v4 @theme block with CSS custom properties from a BrandKit."""
    lines: List[str] = ["@theme {"]
    token_count = 0

    for color in kit.colors:
        token = _sanitize_token_name(color.name)
        lines.append(f"  --color-{token}: {color.hex};")
        token_count += 1

    lines.append(f"  --font-heading: {kit.fonts.heading};")
    lines.append(f"  --font-body: {kit.fonts.body};")
    lines.append(f"  --font-mono: {kit.fonts.mono};")
    lines.append(f"  --radius-brand: {kit.border_radius_px}px;")
    token_count += 4
    lines.append("}")

    return TailwindThemeResponse(slug=kit.slug, css="\n".join(lines), token_count=token_count)


class BrandKitStore:
    """SQLite WAL-mode persistence store for brand_kits."""

    def __init__(self, db_path: str | Path = ":memory:") -> None:
        self._db_path = str(db_path)
        if self._db_path != ":memory:":
            Path(self._db_path).parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(self._db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._init_db()

    def _init_db(self) -> None:
        if self._db_path != ":memory:":
            self._conn.execute("PRAGMA journal_mode=WAL;")
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS brand_kits (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                slug TEXT NOT NULL UNIQUE,
                colors_json TEXT NOT NULL,
                fonts_json TEXT NOT NULL,
                border_radius_px INTEGER NOT NULL,
                logo_url TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        self._conn.commit()

    def _row_to_kit(self, row: sqlite3.Row) -> BrandKit:
        colors = [BrandColor(**c) for c in json.loads(row["colors_json"])]
        fonts = BrandFonts(**json.loads(row["fonts_json"]))
        return BrandKit(
            id=row["id"],
            name=row["name"],
            slug=row["slug"],
            colors=colors,
            fonts=fonts,
            border_radius_px=row["border_radius_px"],
            logo_url=row["logo_url"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    def create(self, data: BrandKitCreate) -> BrandKit:
        now = _utc_now()
        kit_id = str(uuid.uuid4())
        colors_json = json.dumps([c.model_dump() for c in data.colors])
        fonts_json = json.dumps(data.fonts.model_dump())
        try:
            self._conn.execute(
                """
                INSERT INTO brand_kits (id, name, slug, colors_json, fonts_json, border_radius_px, logo_url, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (kit_id, data.name, data.slug, colors_json, fonts_json, data.border_radius_px, data.logo_url, now, now),
            )
            self._conn.commit()
        except sqlite3.IntegrityError as exc:
            raise ValueError(f"Brand kit with slug '{data.slug}' already exists.") from exc
        return self.get(kit_id)  # type: ignore[return-value]

    def list_all(self) -> List[BrandKit]:
        rows = self._conn.execute("SELECT * FROM brand_kits ORDER BY created_at DESC").fetchall()
        return [self._row_to_kit(r) for r in rows]

    def get(self, kit_id: str) -> Optional[BrandKit]:
        row = self._conn.execute("SELECT * FROM brand_kits WHERE id = ? OR slug = ?", (kit_id, kit_id)).fetchone()
        return self._row_to_kit(row) if row else None

    def update(self, kit_id: str, patch: BrandKitUpdate) -> Optional[BrandKit]:
        existing = self.get(kit_id)
        if existing is None:
            return None
        name = patch.name if patch.name is not None else existing.name
        colors = patch.colors if patch.colors is not None else existing.colors
        fonts = patch.fonts if patch.fonts is not None else existing.fonts
        radius = patch.border_radius_px if patch.border_radius_px is not None else existing.border_radius_px
        logo_url = patch.logo_url if patch.logo_url is not None else existing.logo_url
        now = _utc_now()
        self._conn.execute(
            """
            UPDATE brand_kits
            SET name = ?, colors_json = ?, fonts_json = ?, border_radius_px = ?, logo_url = ?, updated_at = ?
            WHERE id = ?
            """,
            (
                name,
                json.dumps([c.model_dump() for c in colors]),
                json.dumps(fonts.model_dump()),
                radius,
                logo_url,
                now,
                existing.id,
            ),
        )
        self._conn.commit()
        return self.get(existing.id)

    def delete(self, kit_id: str) -> bool:
        cur = self._conn.execute("DELETE FROM brand_kits WHERE id = ? OR slug = ?", (kit_id, kit_id))
        self._conn.commit()
        return cur.rowcount > 0

    def close(self) -> None:
        self._conn.close()


_default_store = BrandKitStore(":memory:")


def get_default_store() -> BrandKitStore:
    """Return the process-wide default BrandKitStore."""
    return _default_store
