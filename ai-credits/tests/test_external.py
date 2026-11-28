"""Isolated public facade tests for ai-credits."""

import os
import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import CostEstimateRequest, estimate_cost, router


def test_facade_and_routes() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["AI_CREDITS_DB_PATH"] = str(Path(tmp) / "test_ext.db")
        import internal.engine as eng
        eng._default_ledger = None

        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)

        assert client.get("/api/ai-credits/health").status_code == 200
        assert client.get("/api/ai-credits/pricing").status_code == 200
        assert (
            estimate_cost(
                CostEstimateRequest(model_id="default", input_tokens=1000, output_tokens=500)
            ).estimated_credits
            == 2
        )

        gpu = client.post("/api/ai-credits/estimate-gpu", json={"gpu_tier": "l4", "seconds": 10})
        assert gpu.status_code == 200
        assert gpu.json()["estimated_credits"] == 3

        top = client.post(
            "/api/ai-credits/top-up",
            json={"account_id": "u1", "amount_credits": 200, "idempotency_key": "t1"},
        )
        assert top.status_code == 200
        assert top.json()["balance_after"] == 200

        deb = client.post(
            "/api/ai-credits/debit",
            json={"account_id": "u1", "amount_credits": 50, "model_id": "gemini-2.5-flash"},
        )
        assert deb.status_code == 200
        assert deb.json()["balance_after"] == 150

        # Overdraft returns 402 Payment Required
        over = client.post("/api/ai-credits/debit", json={"account_id": "u1", "amount_credits": 9999})
        assert over.status_code == 402

        # Reserve & capture flow
        res = client.post(
            "/api/ai-credits/reserve",
            json={"account_id": "u1", "amount_credits": 40, "model_id": "gemini-2.5-pro"},
        )
        assert res.status_code == 200
        res_id = res.json()["reservation_id"]

        cap = client.post(
            "/api/ai-credits/capture",
            json={"reservation_id": res_id, "actual_credits": 25},
        )
        assert cap.status_code == 200
        assert cap.json()["captured_credits"] == 25

        # Transfer & summary
        xfer = client.post(
            "/api/ai-credits/transfer",
            json={"from_account_id": "u1", "to_account_id": "u2", "amount_credits": 25},
        )
        assert xfer.status_code == 200
        assert xfer.json()["to_event"]["balance_after"] == 25

        quota = client.put(
            "/api/ai-credits/quota/u1",
            json={"daily_limit_credits": 500, "low_balance_threshold": 120},
        )
        assert quota.status_code == 200

        summary = client.get("/api/ai-credits/summary/u1")
        assert summary.status_code == 200
        assert summary.json()["balance_credits"] == 100
        assert summary.json()["low_balance_alert"] is True
        assert len(summary.json()["by_model"]) >= 2

        accounts = client.get("/api/ai-credits/accounts")
        assert accounts.status_code == 200
        assert len(accounts.json()) == 2

        eng._default_ledger = None


def test_preview_runner() -> None:
    """Verify Preview/run_ai_credits.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ai_credits.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ai_credits", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: ai-credits")
