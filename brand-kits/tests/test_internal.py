"""Isolated internal unit tests for brand-kits."""

import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import BrandKitStore, generate_tailwind_theme
from internal.models import BrandColor, BrandFonts, BrandKitCreate, BrandKitUpdate


def test_sqlite_wal_crud_and_tailwind_theme() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        db_file = Path(tmp) / "brands.db"
        store = BrandKitStore(db_file)
        created = store.create(
            BrandKitCreate(
                name="Acme Studio",
                slug="acme-studio",
                colors=[
                    BrandColor(name="Primary", hex="#3B82F6"),
                    BrandColor(name="Accent Warm", hex="#F97316"),
                ],
                fonts=BrandFonts(heading="Outfit, sans-serif", body="Inter, sans-serif", mono="Fira Code, monospace"),
                border_radius_px=12,
            )
        )
        assert created.slug == "acme-studio"
        assert len(store.list_all()) == 1

        theme = generate_tailwind_theme(created)
        assert "@theme {" in theme.css
        assert "--color-primary: #3b82f6;" in theme.css
        assert "--color-accent-warm: #f97316;" in theme.css
        assert "--radius-brand: 12px;" in theme.css
        assert theme.token_count == 6

        updated = store.update(created.id, BrandKitUpdate(border_radius_px=16))
        assert updated is not None and updated.border_radius_px == 16
        assert store.delete(created.id) is True
        assert store.get(created.id) is None
        store.close()


if __name__ == "__main__":
    test_sqlite_wal_crud_and_tailwind_theme()
    print("OK internal: brand-kits")
