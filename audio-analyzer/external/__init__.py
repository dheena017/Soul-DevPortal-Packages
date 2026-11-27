"""Public facade for workspace-audio-analyzer."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    estimate_musical_key,
    estimate_tempo_and_beats,
    summarize_spectrum,
)
from internal.models import (  # noqa: E402
    BeatAnalysisRequest,
    BeatGridResult,
    KeyAnalysisRequest,
    KeyEstimateResult,
    SpectralSummary,
    SpectrumBin,
)
from external.routes import router  # noqa: E402

__all__ = [
    "BeatAnalysisRequest",
    "BeatGridResult",
    "KeyAnalysisRequest",
    "KeyEstimateResult",
    "SpectralSummary",
    "SpectrumBin",
    "estimate_musical_key",
    "estimate_tempo_and_beats",
    "router",
    "summarize_spectrum",
]
