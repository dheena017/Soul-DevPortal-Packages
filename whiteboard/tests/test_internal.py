"""Isolated internal unit tests for whiteboard."""

import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    export_mermaid_flowchart,
    load_graph_sqlite,
    save_graph_sqlite,
    validate_graph,
)
from internal.models import GraphEdge, GraphNode, WhiteboardGraph


def test_graph_validation_mermaid_and_sqlite() -> None:
    graph = WhiteboardGraph(
        id="arch-1",
        title="Pipeline",
        nodes=[
            GraphNode(id="n1", label="Ingest", shape="rounded"),
            GraphNode(id="n2", label="Valid?", shape="diamond"),
            GraphNode(id="n3", label="Orphan"),
        ],
        edges=[
            GraphEdge(id="e1", source="n1", target="n2", label="ok"),
            GraphEdge(id="e2", source="n2", target="n1", label="retry"),
        ],
    )
    val = validate_graph(graph)
    assert val.valid
    assert val.has_cycle is True
    assert "n3" in val.orphan_node_ids

    mermaid = export_mermaid_flowchart(graph, direction="LR")
    assert mermaid.startswith("flowchart LR")
    assert 'n1("Ingest")' in mermaid
    assert 'n2{"Valid?"}' in mermaid

    with tempfile.TemporaryDirectory() as tmp:
        db = str(Path(tmp) / "boards.db")
        save_graph_sqlite(db, graph)
        loaded = load_graph_sqlite(db, "arch-1")
        assert loaded.title == "Pipeline"
        assert len(loaded.nodes) == 3


if __name__ == "__main__":
    test_graph_validation_mermaid_and_sqlite()
    print("OK internal: whiteboard")
