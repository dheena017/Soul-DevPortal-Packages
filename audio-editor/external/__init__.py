"""Public facade for workspace-audio-editor."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    EFFECT_PRESETS,
    compile_dsp_chain,
    compute_waveform_peaks,
    detect_silence_regions,
    plan_edit_graph,
    validate_regions,
)
from internal.models import (  # noqa: E402
    DSPNode,
    EditGraphPlan,
    EditGraphRequest,
    EffectType,
    RegionSelection,
    RegionValidationResult,
    SilenceDetectRequest,
    SilenceDetectResult,
    WaveformPeaksRequest,
    WaveformPeaksResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "DSPNode",
    "EFFECT_PRESETS",
    "EditGraphPlan",
    "EditGraphRequest",
    "EffectType",
    "RegionSelection",
    "RegionValidationResult",
    "SilenceDetectRequest",
    "SilenceDetectResult",
    "WaveformPeaksRequest",
    "WaveformPeaksResult",
    "compile_dsp_chain",
    "compute_waveform_peaks",
    "detect_silence_regions",
    "plan_edit_graph",
    "router",
    "validate_regions",
]
