"""Core internal engine for branch-video (interactive narrative graph & state machine)."""

from collections import deque
from typing import Dict, List, Set
from .models import (
    BranchGraph,
    BranchValidationReport,
    PlaybackState,
    VideoNode,
)


def _node_map(graph: BranchGraph) -> Dict[str, VideoNode]:
    return {n.node_id: n for n in graph.nodes}


def validate_branch_graph(graph: BranchGraph) -> BranchValidationReport:
    """Validate reachability, missing targets, dead ends, and cycles in a branching video graph."""
    nodes = _node_map(graph)
    missing_targets: List[str] = []
    dead_end_nodes: List[str] = []

    if graph.start_node_id not in nodes:
        return BranchValidationReport(
            valid=False,
            missing_targets=[graph.start_node_id],
            unreachable_nodes=list(nodes.keys()),
        )

    for node in graph.nodes:
        if not node.is_terminal and not node.choices:
            dead_end_nodes.append(node.node_id)
        for ch in node.choices:
            if ch.target_node_id not in nodes:
                missing_targets.append(f"{node.node_id}->{ch.target_node_id}")

    visited: Set[str] = set()
    queue: deque[str] = deque([graph.start_node_id])
    while queue:
        cur = queue.popleft()
        if cur in visited or cur not in nodes:
            continue
        visited.add(cur)
        for ch in nodes[cur].choices:
            if ch.target_node_id in nodes and ch.target_node_id not in visited:
                queue.append(ch.target_node_id)

    unreachable = [nid for nid in nodes if nid not in visited]

    # Cycle detection via DFS coloring (0=unvisited, 1=visiting, 2=done)
    color: Dict[str, int] = {nid: 0 for nid in nodes}
    has_cycle = False

    def dfs(nid: str) -> None:
        nonlocal has_cycle
        color[nid] = 1
        for ch in nodes[nid].choices:
            tgt = ch.target_node_id
            if tgt not in nodes:
                continue
            if color[tgt] == 1:
                has_cycle = True
            elif color[tgt] == 0:
                dfs(tgt)
        color[nid] = 2

    for nid in nodes:
        if color[nid] == 0:
            dfs(nid)

    valid = not missing_targets and not unreachable and not dead_end_nodes
    return BranchValidationReport(
        valid=valid,
        missing_targets=missing_targets,
        unreachable_nodes=unreachable,
        dead_end_nodes=dead_end_nodes,
        has_cycle=has_cycle,
    )


def advance_playback(graph: BranchGraph, state: PlaybackState, choice_id: str) -> PlaybackState:
    """Advance interactive playback state by applying a user choice."""
    if state.is_ended:
        raise ValueError("Playback has already ended")

    nodes = _node_map(graph)
    current = nodes.get(state.current_node_id)
    if current is None:
        raise ValueError(f"Unknown current node: {state.current_node_id}")

    chosen = next((c for c in current.choices if c.choice_id == choice_id), None)
    if chosen is None:
        raise ValueError(f"Invalid choice_id '{choice_id}' for node '{current.node_id}'")

    if chosen.required_flag and not state.flags.get(chosen.required_flag, False):
        raise ValueError(f"Choice '{choice_id}' requires flag '{chosen.required_flag}'")

    target = nodes.get(chosen.target_node_id)
    if target is None:
        raise ValueError(f"Target node '{chosen.target_node_id}' does not exist")

    new_flags = dict(state.flags)
    if chosen.set_flag:
        new_flags[chosen.set_flag] = True

    new_visited = list(state.visited_nodes)
    if not new_visited or new_visited[-1] != state.current_node_id:
        new_visited.append(state.current_node_id)
    new_visited.append(target.node_id)

    return PlaybackState(
        current_node_id=target.node_id,
        visited_nodes=new_visited,
        flags=new_flags,
        is_ended=target.is_terminal,
    )


def find_paths_to_endings(graph: BranchGraph, max_depth: int = 20) -> List[List[str]]:
    """Enumerate all acyclic paths from start_node_id to terminal nodes."""
    nodes = _node_map(graph)
    if graph.start_node_id not in nodes:
        return []

    paths: List[List[str]] = []

    def backtrack(nid: str, path: List[str]) -> None:
        if len(path) > max_depth:
            return
        node = nodes[nid]
        if node.is_terminal:
            paths.append(list(path))
            return
        for ch in node.choices:
            if ch.target_node_id in nodes and ch.target_node_id not in path:
                path.append(ch.target_node_id)
                backtrack(ch.target_node_id, path)
                path.pop()

    backtrack(graph.start_node_id, [graph.start_node_id])
    return paths
