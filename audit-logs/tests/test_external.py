"""Isolated public facade tests for audit-logs."""

import os
import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import mask_pii_dict, router


def test_facade_and_routes() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["AUDIT_LOGS_DB_PATH"] = str(Path(tmp) / "audit_ext.db")
        import internal.engine as eng
        eng._default_logger = None

        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)

        assert client.get("/api/audit-logs/health").status_code == 200
        assert mask_pii_dict({"api_key": "123"})["api_key"] == "[REDACTED]"

        post = client.post(
            "/api/audit-logs/events",
            json={
                "actor": "bob",
                "action": "deploy",
                "resource": "prod-app",
                "metadata": {"password": "secret"},
            },
        )
        assert post.status_code == 200
        assert post.json()["metadata"]["password"] == "[REDACTED]"

        verify = client.get("/api/audit-logs/verify-chain")
        assert verify.status_code == 200
        assert verify.json()["valid"] is True

        eng._default_logger = None


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: audit-logs")
