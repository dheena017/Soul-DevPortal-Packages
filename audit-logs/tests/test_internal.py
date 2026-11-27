"""Isolated internal unit tests for audit-logs."""

import sqlite3
import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import AuditLogger, mask_pii_dict
from internal.models import AuditEventInput


def test_pii_masking_and_immutability() -> None:
    masked = mask_pii_dict(
        {
            "api_key": "sk-secret1234567890",
            "password": "hunter2",
            "header": "Bearer abc.def.ghi",
            "token_str": "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxIn0.sig12345",
        }
    )
    assert masked["api_key"] == "[REDACTED]"
    assert masked["password"] == "[REDACTED]"
    assert masked["header"] == "Bearer [REDACTED]"
    assert masked["token_str"] == "[REDACTED_JWT]"

    with tempfile.TemporaryDirectory() as tmp:
        db_path = Path(tmp) / "audit.db"
        logger = AuditLogger(db_path)
        r1 = logger.append(
            AuditEventInput(
                actor="alice",
                action="login",
                resource="/auth",
                metadata={"jwt": "eyJabc.def.ghi", "ip": "10.0.0.1"},
            )
        )
        r2 = logger.append(
            AuditEventInput(actor="alice", action="export", resource="/reports")
        )
        assert r1.metadata["jwt"] == "[REDACTED]"
        assert r2.prev_hash == r1.record_hash
        assert logger.verify_chain().valid is True

        # Verify SQLite immutability trigger
        conn = sqlite3.connect(str(db_path))
        try:
            conn.execute("DELETE FROM audit_events WHERE id = 1")
            raise AssertionError("Expected immutability trigger to abort DELETE")
        except sqlite3.DatabaseError as exc:
            assert "immutable" in str(exc)
        finally:
            conn.close()


if __name__ == "__main__":
    test_pii_masking_and_immutability()
    print("OK internal: audit-logs")
