"""Core wireframe tree validation and screen flow analyzer for ui-prototype."""

from typing import Dict, List, Set
from .models import (
    ComponentNode,
    FlowGraphResponse,
    PrototypeFlow,
    PrototypeHealthStatus,
    PrototypeValidationReport,
    ValidationIssue,
)


def _walk_nodes(node: ComponentNode, visited: List[ComponentNode]) -> None:
    visited.append(node)
    for child in node.children:
        _walk_nodes(child, visited)


def validate_prototype_flow(flow: PrototypeFlow) -> PrototypeValidationReport:
    """Validate screen routes, unique node IDs, and transition targets."""
    issues: List[ValidationIssue] = []
    screen_ids: Set[str] = {s.id for s in flow.screens}
    seen_routes: Set[str] = set()
    total_nodes = 0

    if flow.entry_screen_id not in screen_ids:
        issues.append(
            ValidationIssue(
                severity="error",
                node_id=flow.entry_screen_id,
                message=f"Entry screen '{flow.entry_screen_id}' does not exist in flow.",
            )
        )

    all_node_ids: Set[str] = set()
    for screen in flow.screens:
        if screen.route in seen_routes:
            issues.append(
                ValidationIssue(
                    severity="warning",
                    node_id=screen.id,
                    message=f"Duplicate route '{screen.route}' across screens.",
                )
            )
        seen_routes.add(screen.route)

        nodes: List[ComponentNode] = []
        _walk_nodes(screen.root, nodes)
        total_nodes += len(nodes)

        screen_node_ids: Set[str] = set()
        for node in nodes:
            if node.id in screen_node_ids:
                issues.append(
                    ValidationIssue(
                        severity="error",
                        node_id=node.id,
                        message=f"Duplicate node id '{node.id}' in screen '{screen.id}'.",
                    )
                )
            screen_node_ids.add(node.id)
            all_node_ids.add(node.id)

            if node.on_click_target and node.on_click_target not in screen_ids:
                issues.append(
                    ValidationIssue(
                        severity="error",
                        node_id=node.id,
                        message=f"Broken on_click_target '{node.on_click_target}'.",
                    )
                )

    for tr in flow.transitions:
        if tr.from_screen not in screen_ids or tr.to_screen not in screen_ids:
            issues.append(
                ValidationIssue(
                    severity="error",
                    node_id=tr.trigger_node_id,
                    message=f"Transition '{tr.from_screen} -> {tr.to_screen}' references unknown screen.",
                )
            )
        if tr.trigger_node_id not in all_node_ids:
            issues.append(
                ValidationIssue(
                    severity="warning",
                    node_id=tr.trigger_node_id,
                    message=f"Trigger node '{tr.trigger_node_id}' not found in any screen.",
                )
            )

    has_errors = any(i.severity == "error" for i in issues)
    return PrototypeValidationReport(
        valid=not has_errors,
        screen_count=len(flow.screens),
        node_count=total_nodes,
        issues=issues,
    )


def build_flow_graph(flow: PrototypeFlow) -> FlowGraphResponse:
    """Build screen-to-screen adjacency list from transitions and click targets."""
    adjacency: Dict[str, List[str]] = {s.id: [] for s in flow.screens}
    for tr in flow.transitions:
        if tr.from_screen in adjacency and tr.to_screen not in adjacency[tr.from_screen]:
            adjacency[tr.from_screen].append(tr.to_screen)
    for screen in flow.screens:
        nodes: List[ComponentNode] = []
        _walk_nodes(screen.root, nodes)
        for node in nodes:
            if node.on_click_target and node.on_click_target not in adjacency[screen.id]:
                adjacency[screen.id].append(node.on_click_target)
    return FlowGraphResponse(
        flow_id=flow.id,
        entry_screen_id=flow.entry_screen_id,
        adjacency=adjacency,
    )


def get_health() -> PrototypeHealthStatus:
    """Return service health metadata for ui-prototype."""
    return PrototypeHealthStatus()
