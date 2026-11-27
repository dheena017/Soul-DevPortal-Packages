"""Core internal engine for whiteboard."""

from contextlib import closing
import json
import re
import sqlite3
from typing import Dict, List, Set
from .models import (
    FlowDirection,
    GraphNode,
    GraphValidationResult,
    WhiteboardGraph,
)


def validate_graph(graph: WhiteboardGraph) -> GraphValidationResult:
    """Validate node/edge integrity, detect orphans, dangling edges, and directed cycles."""
    errors: List[str] = []
    node_ids: Set[str] = set()
    for n in graph.nodes:
        if n.id in node_ids:
            errors.append(f"Duplicate node id '{n.id}'")
        node_ids.add(n.id)

    edge_ids: Set[str] = set()
    dangling: List[str] = []
    adj: Dict[str, List[str]] = {nid: [] for nid in node_ids}
    connected: Set[str] = set()

    for e in graph.edges:
        if e.id in edge_ids:
            errors.append(f"Duplicate edge id '{e.id}'")
        edge_ids.add(e.id)
        if e.source not in node_ids or e.target not in node_ids:
            dangling.append(e.id)
            errors.append(f"Edge '{e.id}' references missing node ({e.source} -> {e.target})")
            continue
        adj[e.source].append(e.target)
        connected.add(e.source)
        connected.add(e.target)

    orphans = [n.id for n in graph.nodes if len(graph.nodes) > 1 and n.id not in connected]

    # 3-color DFS cycle detection (0=unvisited, 1=visiting, 2=done)
    state: Dict[str, int] = {nid: 0 for nid in node_ids}
    cycle_nodes: List[str] = []

    def _dfs(u: str) -> bool:
        state[u] = 1
        for v in adj.get(u, []):
            if state[v] == 1:
                cycle_nodes.append(v)
                return True
            if state[v] == 0 and _dfs(v):
                cycle_nodes.append(v)
                return True
        state[u] = 2
        return False

    has_cycle = False
    for nid in node_ids:
        if state[nid] == 0 and _dfs(nid):
            has_cycle = True
            break

    return GraphValidationResult(
        valid=len(errors) == 0,
        has_cycle=has_cycle,
        cycle_nodes=list(dict.fromkeys(cycle_nodes)),
        orphan_node_ids=orphans,
        dangling_edge_ids=dangling,
        errors=errors,
    )


def _safe_mermaid_id(raw_id: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_]", "_", raw_id)


def _format_node(node: GraphNode) -> str:
    mid = _safe_mermaid_id(node.id)
    lbl = node.label.replace('"', "'")
    if node.shape == "rounded":
        return f'{mid}("{lbl}")'
    if node.shape == "diamond":
        return f'{mid}{{"{lbl}"}}'
    if node.shape == "circle":
        return f'{mid}(("{lbl}"))'
    return f'{mid}["{lbl}"]'


def export_mermaid_flowchart(graph: WhiteboardGraph, direction: FlowDirection = "TD") -> str:
    """Export a WhiteboardGraph to a Mermaid flowchart string."""
    lines: List[str] = [f"flowchart {direction}"]
    for node in graph.nodes:
        lines.append(f"    {_format_node(node)}")
    for edge in graph.edges:
        src = _safe_mermaid_id(edge.source)
        dst = _safe_mermaid_id(edge.target)
        arrow = "-->" if edge.directed else "---"
        if edge.label.strip():
            lbl = edge.label.replace('"', "'")
            lines.append(f'    {src} {arrow}|"{lbl}"| {dst}')
        else:
            lines.append(f"    {src} {arrow} {dst}")
    return "\n".join(lines)


def save_graph_sqlite(db_path: str, graph: WhiteboardGraph) -> None:
    """Persist a WhiteboardGraph as JSON in a SQLite WAL table."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS whiteboard_graphs (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                payload_json TEXT NOT NULL,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            INSERT INTO whiteboard_graphs (id, title, payload_json, updated_at)
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(id) DO UPDATE SET
                title = excluded.title,
                payload_json = excluded.payload_json,
                updated_at = CURRENT_TIMESTAMP
            """,
            (graph.id, graph.title, graph.model_dump_json()),
        )
        conn.commit()


def load_graph_sqlite(db_path: str, graph_id: str) -> WhiteboardGraph:
    """Load a WhiteboardGraph from SQLite by graph_id."""
    with closing(sqlite3.connect(db_path)) as conn:
        row = conn.execute(
            "SELECT payload_json FROM whiteboard_graphs WHERE id = ?",
            (graph_id,),
        ).fetchone()
    if row is None:
        raise KeyError(f"Whiteboard graph '{graph_id}' not found")
    return WhiteboardGraph.model_validate(json.loads(row[0]))
