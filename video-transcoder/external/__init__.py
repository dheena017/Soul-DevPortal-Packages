"""Public facade for workspace-video-transcoder."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    build_transcode_command,
    generate_hls_abr_ladder,
    resolve_encoder,
)
from internal.models import (  # noqa: E402
    ABRLadderRung,
    HWAccelBackend,
    TranscodeCommandSpec,
    TranscodeProfile,
    VideoCodec,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ABRLadderRung",
    "HWAccelBackend",
    "TranscodeCommandSpec",
    "TranscodeProfile",
    "VideoCodec",
    "build_transcode_command",
    "generate_hls_abr_ladder",
    "resolve_encoder",
    "router",
]
