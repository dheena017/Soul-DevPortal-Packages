"""Isolated internal unit tests for npc-ai."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import select_utility_action, tick_behavior_tree
from internal.models import (
    Blackboard,
    BTNode,
    BTTickRequest,
    UtilityAction,
    UtilitySelectRequest,
)


def test_behavior_tree_selector_and_sequence() -> None:
    tree = BTNode(
        id="root",
        kind="selector",
        children=[
            BTNode(
                id="flee_seq",
                kind="sequence",
                children=[
                    BTNode(id="low_hp", kind="condition", key="hp", op="lt", expected=20),
                    BTNode(id="act_flee", kind="action", set_key="state", set_value="fleeing"),
                ],
            ),
            BTNode(id="act_patrol", kind="action", set_key="state", set_value="patrolling"),
        ],
    )
    res_flee = tick_behavior_tree(BTTickRequest(root=tree, blackboard=Blackboard(values={"hp": 10})))
    assert res_flee.status == "SUCCESS"
    assert res_flee.blackboard.values["state"] == "fleeing"

    res_patrol = tick_behavior_tree(BTTickRequest(root=tree, blackboard=Blackboard(values={"hp": 80})))
    assert res_patrol.status == "SUCCESS"
    assert res_patrol.blackboard.values["state"] == "patrolling"


def test_utility_ai_selection() -> None:
    res = select_utility_action(
        UtilitySelectRequest(
            actions=[
                UtilityAction(name="heal", weights={"low_hp": 2.0, "threat": -0.5}),
                UtilityAction(name="attack", weights={"low_hp": -1.0, "threat": 1.5}),
            ],
            blackboard=Blackboard(values={"low_hp": 0.9, "threat": 0.4}),
        )
    )
    assert res.selected_action == "heal"


if __name__ == "__main__":
    test_behavior_tree_selector_and_sequence()
    test_utility_ai_selection()
    print("OK internal: npc-ai")
