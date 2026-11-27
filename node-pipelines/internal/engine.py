"""Core internal engine for node-pipelines (Kahn's topological sort, cycle detection, stage planner)."""

from collections import deque
from typing import Dict, List, Set
from .models import ExecutionPlan, ExecutionStage, PipelineGraph, ValidationResult


def validate_and_sort_pipeline(graph: PipelineGraph) -> ValidationResult:
    """Run Kahn's algorithm to detect cycles and compute a topological order."""
    node_ids: Set[str] = {n.node_id for n in graph.nodes}
    missing: List[str] = []

    adj: Dict[str, List[str]] = {nid: [] for nid in node_ids}
    in_degree: Dict[str, int] = {nid: 0 for nid in node_ids}

    for edge in graph.edges:
        if edge.source_node_id not in node_ids:
            missing.append(edge.source_node_id)
        if edge.target_node_id not in node_ids:
            missing.append(edge.target_node_id)
        if edge.source_node_id in node_ids and edge.target_node_id in node_ids:
            adj[edge.source_node_id].append(edge.target_node_id)
            in_degree[edge.target_node_id] += 1

    if missing:
        return ValidationResult(valid=False, has_cycle=False, missing_node_refs=sorted(set(missing)))

    queue: deque[str] = deque(sorted(nid for nid, deg in in_degree.items() if deg == 0))
    order: List[str] = []

    while queue:
        cur = queue.popleft()
        order.append(cur)
        for nxt in sorted(adj[cur]):
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)

    if len(order) != len(node_ids):
        cycle_nodes = sorted(nid for nid in node_ids if nid not in set(order))
        return ValidationResult(
            valid=False,
            has_cycle=True,
            topological_order=order,
            cycle_nodes=cycle_nodes,
        )

    return ValidationResult(valid=True, has_cycle=False, topological_order=order)


def build_execution_plan(graph: PipelineGraph) -> ExecutionPlan:
    """Group DAG nodes into parallel execution stages (waves) using longest-path depth."""
    validation = validate_and_sort_pipeline(graph)
    if not validation.valid:
        if validation.missing_node_refs:
            raise ValueError(f"Missing node references: {validation.missing_node_refs}")
        raise ValueError(f"Cycle detected involving nodes: {validation.cycle_nodes}")

    preds: Dict[str, List[str]] = {n.node_id: [] for n in graph.nodes}
    for edge in graph.edges:
        preds[edge.target_node_id].append(edge.source_node_id)

    depth: Dict[str, int] = {}
    for nid in validation.topological_order:
        if not preds[nid]:
            depth[nid] = 0
        else:
            depth[nid] = max(depth[p] for p in preds[nid]) + 1

    max_stage = max(depth.values(), default=0)
    stages: List[ExecutionStage] = []
    for s_idx in range(max_stage + 1):
        stage_nodes = sorted(nid for nid, d in depth.items() if d == s_idx)
        if stage_nodes:
            stages.append(ExecutionStage(stage_index=s_idx, node_ids=stage_nodes))

    return ExecutionPlan(
        pipeline_id=graph.pipeline_id,
        total_nodes=len(graph.nodes),
        total_stages=len(stages),
        topological_order=validation.topological_order,
        stages=stages,
    )
