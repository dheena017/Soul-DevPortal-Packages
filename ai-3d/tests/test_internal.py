"""Isolated internal unit tests for ai-3d."""

import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    Job3DStore,
    analyze_mesh_budget,
    enhance_3d_prompt,
    list_3d_models,
    plan_3d_generation,
    plan_lod_pipeline,
    recommend_3d_model,
)
from internal.models import (
    Generation3DRequest,
    Job3DStatus,
    MeshFormat,
    MeshStatsRequest,
    MeshTargetPlatform,
    Recommend3DRequest,
)


def test_model_registry_and_recommender() -> None:
    assert len(list_3d_models()) == 5
    rec_local = recommend_3d_model(Recommend3DRequest(prefer_local=True, max_vram_gb=16.0, needs_pbr=True))
    assert rec_local.recommended_model_id == "hunyuan3d"
    rec_cloud = recommend_3d_model(Recommend3DRequest(prefer_local=False, needs_pbr=True))
    assert rec_cloud.recommended_model_id == "meshy"


def test_prompt_enhancer_and_generation_plan() -> None:
    enhanced = enhance_3d_prompt("vintage camera", style="realistic")
    assert "watertight manifold" in enhanced
    plan = plan_3d_generation(Generation3DRequest(model_id="hunyuan3d", prompt="vintage camera", output_format=MeshFormat.GLB))
    assert plan.valid is True
    assert plan.enhanced_prompt is not None


def test_mesh_budget_and_lod_pipeline() -> None:
    budget = analyze_mesh_budget(MeshStatsRequest(vertices=60000, faces=100000, target_platform=MeshTargetPlatform.WEB))
    assert budget.within_budget is False
    assert budget.recommended_decimation_ratio == 0.5

    lod = plan_lod_pipeline(source_faces=120000, platform=MeshTargetPlatform.WEB)
    assert len(lod.levels) == 3
    assert lod.levels[0].target_faces == 50000


def test_job_store_sqlite_wal() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        store = Job3DStore(Path(tmp) / "jobs_3d.db")
        job = store.create_job(Generation3DRequest(model_id="meshy", prompt="cyberpunk helmet"))
        assert job.status == Job3DStatus.QUEUED
        updated = store.update_status(job.job_id, Job3DStatus.COMPLETED, mesh_url="/meshes/helmet.glb", face_count=28000)
        assert updated is not None
        assert updated.status == Job3DStatus.COMPLETED
        assert len(store.list_jobs()) == 1
        store.close()


if __name__ == "__main__":
    test_model_registry_and_recommender()
    test_prompt_enhancer_and_generation_plan()
    test_mesh_budget_and_lod_pipeline()
    test_job_store_sqlite_wal()
    print("OK internal: ai-3d")
