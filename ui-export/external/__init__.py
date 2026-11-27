"""Public facade for workspace-ui-export."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    generate_ui_code,
    get_health,
    sanitize_component_name,
)
from internal.models import (  # noqa: E402
    ExportedArtifact,
    ExportHealthStatus,
    ExportRequest,
    ExportTarget,
    UINode,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ExportHealthStatus",
    "ExportRequest",
    "ExportTarget",
    "ExportedArtifact",
    "UINode",
    "generate_ui_code",
    "get_health",
    "router",
    "sanitize_component_name",
]
