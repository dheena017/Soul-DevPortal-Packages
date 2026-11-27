"""Isolated internal unit tests for node-pipelines."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_execution_plan, validate_and_sort_pipeline
from internal.models import PipelineEdge, PipelineGraph, PipelineNode


def test_kahn_topological_and_stages() -> None:
    graph = PipelineGraph(
        pipeline_id="pipe_1",
        nodes=[
            PipelineNode(node_id="load_a", kind="input"),
            PipelineNode(node_id="load_b", kind="input"),
            PipelineNode(node_id="merge", kind="composite"),
            PipelineNode(node_id="export", kind="output"),
        ],
        edges=[
            PipelineEdge(source_node_id="load_a", target_node_id="merge"),
            PipelineEdge(source_node_id="load_b", target_node_id="merge"),
            PipelineEdge(source_node_id="merge", target_node_id="export"),
        ],
    )
    plan = build_execution_plan(graph)
    assert plan.total_stages == 3
    assert plan.stages[0].node_ids == ["load_a", "load_b"]
    assert plan.stages[1].node_ids == ["merge"]
    assert plan.stages[2].node_ids == ["export"]


def test_cycle_detection() -> None:
    cyclic = PipelineGraph(
        pipeline_id="bad",
        nodes=[PipelineNode(node_id="a", kind="op"), PipelineNode(node_id="b", kind="op")],
        edges=[
            PipelineEdge(source_node_id="a", target_node_id="b"),
            PipelineEdge(source_node_id="b", target_node_id="a"),
        ],
    )
    res = validate_and_sort_pipeline(cyclic)
    assert res.valid is False
    assert res.has_cycle is True
    assert set(res.cycle_nodes) == {"a", "b"}


if __name__ == "__main__":
    test_kahn_topological_and_stages()
    test_cycle_detection()
    print("OK internal: node-pipelines")
