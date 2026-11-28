"""Isolated public facade tests for ai-rigging."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import (
    BlenderRigScriptRequest,
    Joint3D,
    RetargetRequest,
    SkeletonNormalizeRequest,
    SkeletonValidationRequest,
    get_humanoid_topology,
    router,
)


def test_facade_and_routes() -> None:
    assert router.prefix == "/api/ai-rigging"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    models_resp = client.get("/api/ai-rigging/models")
    assert models_resp.status_code == 200
    assert len(models_resp.json()) == 2

    topo_resp = client.get("/api/ai-rigging/topology")
    assert topo_resp.status_code == 200
    assert "hips" in topo_resp.json()

    mappings_resp = client.get("/api/ai-rigging/mappings")
    assert mappings_resp.status_code == 200
    assert "vrm" in mappings_resp.json()

    presets_resp = client.get("/api/ai-rigging/presets")
    assert presets_resp.status_code == 200
    assert len(presets_resp.json()) >= 2

    # Partial skeleton should report missing_required_joints
    req = SkeletonValidationRequest(
        joints=[Joint3D(name="hips", x=0, y=1), Joint3D(name="spine", x=0, y=1.2, parent="hips")]
    )
    val_resp = client.post("/api/ai-rigging/validate-skeleton", json=req.model_dump())
    assert val_resp.status_code == 200
    assert val_resp.json()["valid"] is False
    assert len(val_resp.json()["missing_required_joints"]) == len(get_humanoid_topology()) - 2

    retarget_req = RetargetRequest(
        joints=[
            Joint3D(name="leftUpperArm", x=-0.2, y=1.4),
            Joint3D(name="leftLowerArm", x=-0.4, y=1.4),
        ],
        source_format="vrm",
        target_format="mixamo",
    )
    retarget_resp = client.post("/api/ai-rigging/retarget", json=retarget_req.model_dump())
    assert retarget_resp.status_code == 200
    assert any(j["name"] == "mixamorig:LeftArm" for j in retarget_resp.json()["joints"])

    norm_req = SkeletonNormalizeRequest(
        joints=[Joint3D(name="hips", x=1.0, y=1.0), Joint3D(name="head", x=1.0, y=2.0)],
        target_height_m=1.7,
    )
    norm_resp = client.post("/api/ai-rigging/normalize", json=norm_req.model_dump())
    assert norm_resp.status_code == 200
    assert norm_resp.json()["normalized_height_m"] == 1.7

    bpy_req = BlenderRigScriptRequest(
        joints=[Joint3D(name="hips", x=0, y=1), Joint3D(name="spine", x=0, y=1.2, parent="hips")],
        armature_name="TestRig",
    )
    bpy_resp = client.post("/api/ai-rigging/blender-script", json=bpy_req.model_dump())
    assert bpy_resp.status_code == 200
    assert bpy_resp.json()["bone_count"] == 2
    assert "TestRig" in bpy_resp.json()["script"]


def test_preview_runner() -> None:
    """Verify Preview/run_ai_rigging.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ai_rigging.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ai_rigging", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: ai-rigging")
