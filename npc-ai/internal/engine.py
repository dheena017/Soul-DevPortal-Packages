"""Core Behavior Tree evaluator and Utility AI scorer for npc-ai."""

from typing import Dict, List
from .models import (
    Blackboard,
    BTNode,
    BTNodeStatus,
    BTTickRequest,
    BTTickResult,
    NpcAIHealthStatus,
    UtilitySelectRequest,
    UtilitySelectResult,
)


def _eval_condition(node: BTNode, bb: Blackboard) -> bool:
    if not node.key or node.key not in bb.values:
        return False
    actual = bb.values[node.key]
    expected = node.expected
    if node.op == "eq":
        return actual == expected
    if node.op == "neq":
        return actual != expected
    if isinstance(actual, (int, float)) and isinstance(expected, (int, float)):
        if node.op == "gt":
            return actual > expected
        if node.op == "lt":
            return actual < expected
        if node.op == "gte":
            return actual >= expected
        if node.op == "lte":
            return actual <= expected
    return False


def _tick_node(node: BTNode, bb: Blackboard, executed: List[str]) -> BTNodeStatus:
    executed.append(node.id)
    if node.kind == "sequence":
        for child in node.children:
            status = _tick_node(child, bb, executed)
            if status != "SUCCESS":
                return status
        return "SUCCESS"
    if node.kind == "selector":
        for child in node.children:
            status = _tick_node(child, bb, executed)
            if status != "FAILURE":
                return status
        return "FAILURE"
    if node.kind == "inverter":
        if not node.children:
            return "FAILURE"
        status = _tick_node(node.children[0], bb, executed)
        if status == "SUCCESS":
            return "FAILURE"
        if status == "FAILURE":
            return "SUCCESS"
        return "RUNNING"
    if node.kind == "condition":
        return "SUCCESS" if _eval_condition(node, bb) else "FAILURE"
    if node.kind == "action":
        if node.set_key is not None and node.set_value is not None:
            bb.values[node.set_key] = node.set_value
        return "SUCCESS"
    return "FAILURE"


def tick_behavior_tree(req: BTTickRequest) -> BTTickResult:
    """Evaluate a Behavior Tree against a mutable copy of the NPC blackboard."""
    bb = req.blackboard.model_copy(deep=True)
    executed: List[str] = []
    status = _tick_node(req.root, bb, executed)
    return BTTickResult(status=status, executed_nodes=executed, blackboard=bb)


def select_utility_action(req: UtilitySelectRequest) -> UtilitySelectResult:
    """Score candidate actions against numeric blackboard factors and pick the highest."""
    scores: Dict[str, float] = {}
    for action in req.actions:
        score = 0.0
        for factor, weight in action.weights.items():
            raw = req.blackboard.values.get(factor, 0.0)
            if isinstance(raw, bool):
                val = 1.0 if raw else 0.0
            elif isinstance(raw, (int, float)):
                val = float(raw)
            else:
                val = 0.0
            score += val * weight
        scores[action.name] = round(score, 4)

    best = max(scores, key=lambda k: scores[k]) if scores else None
    return UtilitySelectResult(selected_action=best, scores=scores)


def get_health() -> NpcAIHealthStatus:
    """Return service health metadata for npc-ai."""
    return NpcAIHealthStatus()
