"""Core internal engine for ai-3d: model registry, recommender, prompt enhancer, mesh budget, LOD planner, and SQLite WAL job store."""

from __future__ import annotations

import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

from .models import (
    Generation3DPlan,
    Generation3DRequest,
    Job3DRecord,
    Job3DStatus,
    LODLevelSpec,
    LODPipelinePlan,
    MeshBudgetReport,
    MeshFormat,
    MeshStatsRequest,
    MeshTargetPlatform,
    Model3DSpec,
    Recommend3DRequest,
    Recommend3DResult,
)

_3D_MODELS: Dict[str, Model3DSpec] = {
    "triposr": Model3DSpec(
        id="triposr",
        name="TripoSR",
        is_local=True,
        supports_pbr_textures=False,
        supports_text_to_3d=False,
        supports_image_to_3d=True,
        default_polycount=25000,
        min_vram_gb=6.0,
        best_for="Ultra-fast single-image 3D prototyping on 6GB+ GPUs",
    ),
    "hunyuan3d": Model3DSpec(
        id="hunyuan3d",
        name="Hunyuan3D",
        is_local=True,
        supports_pbr_textures=True,
        supports_text_to_3d=True,
        supports_image_to_3d=True,
        default_polycount=60000,
        min_vram_gb=16.0,
        best_for="High-detail open-weight hero props with PBR textures",
    ),
    "trellis": Model3DSpec(
        id="trellis",
        name="Trellis",
        is_local=True,
        supports_pbr_textures=True,
        supports_text_to_3d=True,
        supports_image_to_3d=True,
        default_polycount=50000,
        min_vram_gb=12.0,
        best_for="Structured 3D asset generation with clean topology and PBR",
    ),
    "meshy": Model3DSpec(
        id="meshy",
        name="Meshy",
        is_local=False,
        supports_pbr_textures=True,
        supports_text_to_3d=True,
        supports_image_to_3d=True,
        default_polycount=30000,
        min_vram_gb=0.0,
        best_for="Production cloud text/image-to-3D with full PBR maps",
    ),
    "fal-ai": Model3DSpec(
        id="fal-ai",
        name="fal.ai",
        is_local=False,
        supports_pbr_textures=True,
        supports_text_to_3d=True,
        supports_image_to_3d=True,
        default_polycount=40000,
        min_vram_gb=0.0,
        best_for="Low-latency serverless cloud 3D inference",
    ),
}

_PLATFORM_FACE_BUDGETS: Dict[MeshTargetPlatform, int] = {
    MeshTargetPlatform.MOBILE: 25_000,
    MeshTargetPlatform.WEB: 50_000,
    MeshTargetPlatform.DESKTOP: 250_000,
}


def list_3d_models(local_only: Optional[bool] = None) -> List[Model3DSpec]:
    """List registered 3D mesh generation models."""
    models = list(_3D_MODELS.values())
    if local_only is not None:
        models = [m for m in models if m.is_local == local_only]
    return models


def enhance_3d_prompt(prompt: str, style: str = "realistic") -> str:
    """Enrich a raw text prompt with 3D-friendly topology and PBR descriptors."""
    clean = prompt.strip()
    if not clean:
        return ""
    suffix = (
        "watertight manifold 3D asset, centered at origin, clean quad topology, "
        "neutral studio lighting, PBR albedo roughness and normal maps"
    )
    if style.strip().lower() == "stylized":
        suffix = (
            "stylized game-ready 3D prop, watertight manifold mesh, clean silhouettes, "
            "hand-painted PBR textures, centered at origin"
        )
    return f"{clean}, {suffix}"


def recommend_3d_model(req: Recommend3DRequest) -> Recommend3DResult:
    """Select the best local or cloud 3D model based on inputs, PBR needs, and VRAM."""
    if req.prefer_local and req.max_vram_gb >= 6.0:
        if req.has_image and not req.needs_pbr and req.max_vram_gb < 12.0:
            return Recommend3DResult(
                recommended_model_id="triposr",
                reason="Fast local image-to-3D within 6-11GB VRAM.",
                fallback_model_id="fal-ai",
            )
        if req.max_vram_gb >= 16.0:
            return Recommend3DResult(
                recommended_model_id="hunyuan3d",
                reason="16GB+ VRAM available for high-detail local PBR generation.",
                fallback_model_id="trellis",
            )
        if req.max_vram_gb >= 12.0:
            return Recommend3DResult(
                recommended_model_id="trellis",
                reason="12GB+ VRAM available for structured local PBR generation.",
                fallback_model_id="meshy",
            )

    if req.needs_pbr:
        return Recommend3DResult(
            recommended_model_id="meshy",
            reason="Cloud PBR text/image-to-3D without local GPU requirements.",
            fallback_model_id="fal-ai",
        )
    return Recommend3DResult(
        recommended_model_id="fal-ai",
        reason="Fast cloud 3D generation fallback.",
        fallback_model_id="meshy",
    )


def analyze_mesh_budget(req: MeshStatsRequest) -> MeshBudgetReport:
    """Analyze triangle/face budget, texture VRAM, and decimation ratio for a target platform."""
    max_faces = _PLATFORM_FACE_BUDGETS[req.target_platform]
    warnings: List[str] = []

    if not req.has_uvs:
        warnings.append("Mesh has no UV coordinates; PBR textures will not map cleanly.")
    if not req.has_normals:
        warnings.append("Mesh has no vertex normals; flat shading fallback will be used.")

    within_budget = req.faces <= max_faces
    decimation_ratio = 1.0 if within_budget else round(max_faces / req.faces, 4)
    if not within_budget:
        warnings.append(
            f"Face count {req.faces} exceeds {req.target_platform.value} budget ({max_faces}); decimate to {decimation_ratio:.2%}."
        )

    geom_mb = (req.vertices * 32 + req.faces * 12) / (1024 * 1024)
    tex_vram_mb = (req.texture_resolution * req.texture_resolution * 4 * 3) / (1024 * 1024)
    if req.target_platform in (MeshTargetPlatform.WEB, MeshTargetPlatform.MOBILE) and req.texture_resolution > 2048:
        warnings.append("Texture resolution > 2048px is heavy for web/mobile; consider 1024px or 2048px.")

    return MeshBudgetReport(
        within_budget=within_budget,
        target_platform=req.target_platform,
        max_recommended_faces=max_faces,
        face_count=req.faces,
        estimated_file_mb=round(geom_mb + tex_vram_mb * 0.25, 2),
        estimated_vram_texture_mb=round(tex_vram_mb, 2),
        recommended_decimation_ratio=decimation_ratio,
        warnings=warnings,
    )


def plan_3d_generation(req: Generation3DRequest) -> Generation3DPlan:
    """Validate 3D generation inputs, enhance text prompt, and estimate VRAM and runtime."""
    key = req.model_id.strip().lower()
    if key not in _3D_MODELS:
        raise ValueError(f"Unknown 3D model '{req.model_id}'.")
    spec = _3D_MODELS[key]
    warnings: List[str] = []

    if not req.prompt and not req.image_url:
        raise ValueError("Either prompt or image_url must be provided for 3D generation.")
    if req.prompt and not req.image_url and not spec.supports_text_to_3d:
        raise ValueError(f"{spec.name} requires an image_url (image-to-3D only).")

    if req.target_polycount > spec.default_polycount * 2:
        warnings.append(
            f"Requested polycount {req.target_polycount} is high for {spec.name}; post-remeshing recommended."
        )

    enhanced = enhance_3d_prompt(req.prompt) if req.prompt else None
    est_time = 8.0 if spec.id == "triposr" else (25.0 if spec.is_local else 35.0)
    return Generation3DPlan(
        valid=True,
        model_id=spec.id,
        is_local=spec.is_local,
        estimated_vram_gb=spec.min_vram_gb,
        estimated_time_sec=est_time,
        output_format=req.output_format,
        enhanced_prompt=enhanced,
        warnings=warnings,
    )


def plan_lod_pipeline(source_faces: int, platform: MeshTargetPlatform = MeshTargetPlatform.WEB) -> LODPipelinePlan:
    """Build a 3-tier LOD + Draco compression plan for R3F / model-viewer delivery."""
    budget = _PLATFORM_FACE_BUDGETS[platform]
    lod0 = min(source_faces, budget)
    lod1 = max(2_500, int(lod0 * 0.45))
    lod2 = max(1_000, int(lod0 * 0.15))
    tex0 = 1024 if platform == MeshTargetPlatform.MOBILE else 2048
    return LODPipelinePlan(
        source_faces=source_faces,
        target_platform=platform,
        levels=[
            LODLevelSpec(level="LOD0", target_faces=lod0, texture_resolution=tex0, draco_compression=True),
            LODLevelSpec(level="LOD1", target_faces=lod1, texture_resolution=max(512, tex0 // 2), draco_compression=True),
            LODLevelSpec(level="LOD2", target_faces=lod2, texture_resolution=512, draco_compression=True),
        ],
    )


class Job3DStore:
    """SQLite WAL-backed store for tracking async 3D mesh generation jobs."""

    def __init__(self, db_path: str | Path = ":memory:") -> None:
        self.db_path = str(db_path)
        self._conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        if self.db_path != ":memory:":
            self._conn.execute("PRAGMA journal_mode=WAL;")
            self._conn.execute("PRAGMA synchronous=NORMAL;")
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS jobs_3d (
                job_id TEXT PRIMARY KEY,
                model_id TEXT NOT NULL,
                status TEXT NOT NULL,
                prompt TEXT,
                image_url TEXT,
                output_format TEXT NOT NULL,
                mesh_url TEXT,
                face_count INTEGER,
                created_at TEXT NOT NULL
            )
            """
        )
        self._conn.commit()

    def create_job(self, req: Generation3DRequest) -> Job3DRecord:
        plan_3d_generation(req)
        job = Job3DRecord(
            job_id=f"3d_{uuid.uuid4().hex[:12]}",
            model_id=req.model_id.strip().lower(),
            status=Job3DStatus.QUEUED,
            prompt=req.prompt,
            image_url=req.image_url,
            output_format=req.output_format,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
        self._conn.execute(
            """
            INSERT INTO jobs_3d (job_id, model_id, status, prompt, image_url, output_format, mesh_url, face_count, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                job.job_id,
                job.model_id,
                job.status.value,
                job.prompt,
                job.image_url,
                job.output_format.value,
                job.mesh_url,
                job.face_count,
                job.created_at,
            ),
        )
        self._conn.commit()
        return job

    def list_jobs(self, limit: int = 25) -> List[Job3DRecord]:
        rows = self._conn.execute(
            "SELECT * FROM jobs_3d ORDER BY created_at DESC LIMIT ?",
            (limit,),
        ).fetchall()
        return [
            Job3DRecord(
                job_id=r["job_id"],
                model_id=r["model_id"],
                status=Job3DStatus(r["status"]),
                prompt=r["prompt"],
                image_url=r["image_url"],
                output_format=MeshFormat(r["output_format"]),
                mesh_url=r["mesh_url"],
                face_count=r["face_count"],
                created_at=r["created_at"],
            )
            for r in rows
        ]

    def update_status(
        self,
        job_id: str,
        status: Job3DStatus,
        mesh_url: Optional[str] = None,
        face_count: Optional[int] = None,
    ) -> Optional[Job3DRecord]:
        self._conn.execute(
            "UPDATE jobs_3d SET status = ?, mesh_url = COALESCE(?, mesh_url), face_count = COALESCE(?, face_count) WHERE job_id = ?",
            (status.value, mesh_url, face_count, job_id),
        )
        self._conn.commit()
        row = self._conn.execute("SELECT * FROM jobs_3d WHERE job_id = ?", (job_id,)).fetchone()
        if not row:
            return None
        return Job3DRecord(
            job_id=row["job_id"],
            model_id=row["model_id"],
            status=Job3DStatus(row["status"]),
            prompt=row["prompt"],
            image_url=row["image_url"],
            output_format=MeshFormat(row["output_format"]),
            mesh_url=row["mesh_url"],
            face_count=row["face_count"],
            created_at=row["created_at"],
        )

    def close(self) -> None:
        self._conn.close()
