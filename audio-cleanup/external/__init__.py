"""Public facade for workspace-audio-cleanup."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    CleanupJobStore,
    analyze_pcm_samples,
    build_cleanup_pipeline,
    estimate_noise_floor,
    get_default_job_store,
    get_health,
    list_cleanup_profiles,
    process_pcm_samples,
    recommend_cleanup_config,
)
from internal.models import (  # noqa: E402
    AudioCleanupHealthStatus,
    AudioMetrics,
    CleanupConfig,
    CleanupJobRecord,
    CleanupPipelinePlan,
    CleanupProfile,
    CleanupRecommendation,
    CleanupStage,
    NoiseFloorEstimate,
    PcmProcessRequest,
    PcmProcessResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AudioCleanupHealthStatus",
    "AudioMetrics",
    "CleanupConfig",
    "CleanupJobRecord",
    "CleanupJobStore",
    "CleanupPipelinePlan",
    "CleanupProfile",
    "CleanupRecommendation",
    "CleanupStage",
    "NoiseFloorEstimate",
    "PcmProcessRequest",
    "PcmProcessResult",
    "analyze_pcm_samples",
    "build_cleanup_pipeline",
    "estimate_noise_floor",
    "get_default_job_store",
    "get_health",
    "list_cleanup_profiles",
    "process_pcm_samples",
    "recommend_cleanup_config",
    "router",
]
