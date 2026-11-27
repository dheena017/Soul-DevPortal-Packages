"""Isolated internal unit tests for ui-prototype."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_flow_graph, validate_prototype_flow
from internal.models import (
    ComponentNode,
    PrototypeFlow,
    PrototypeScreen,
    ScreenTransition,
)


def test_valid_prototype_flow() -> None:
    flow = PrototypeFlow(
        id="auth-flow",
        name="Auth Flow",
        entry_screen_id="login",
        screens=[
            PrototypeScreen(
                id="login",
                name="Login",
                route="/login",
                root=ComponentNode(
                    id="root-login",
                    component_type="Container",
                    children=[
                        ComponentNode(
                            id="btn-submit",
                            component_type="Button",
                            on_click_target="dashboard",
                        )
                    ],
                ),
            ),
            PrototypeScreen(
                id="dashboard",
                name="Dashboard",
                route="/dashboard",
                root=ComponentNode(id="root-dash", component_type="Container"),
            ),
        ],
        transitions=[
            ScreenTransition(
                from_screen="login",
                to_screen="dashboard",
                trigger_node_id="btn-submit",
            )
        ],
    )
    report = validate_prototype_flow(flow)
    assert report.valid is True
    assert report.screen_count == 2
    assert report.node_count == 3

    graph = build_flow_graph(flow)
    assert graph.adjacency["login"] == ["dashboard"]


def test_broken_target_detected() -> None:
    flow = PrototypeFlow(
        id="broken",
        name="Broken",
        entry_screen_id="home",
        screens=[
            PrototypeScreen(
                id="home",
                name="Home",
                route="/",
                root=ComponentNode(
                    id="btn",
                    component_type="Button",
                    on_click_target="missing-screen",
                ),
            )
        ],
    )
    report = validate_prototype_flow(flow)
    assert report.valid is False
    assert any("Broken on_click_target" in i.message for i in report.issues)


if __name__ == "__main__":
    test_valid_prototype_flow()
    test_broken_target_detected()
    print("OK internal: ui-prototype")
