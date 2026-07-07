#!/usr/bin/env python3
"""
Build a combined browser graph from graph/spine JSON files.

Usage:
  python3 scripts/build_graph.py data data/graph.json
  python3 scripts/build_graph.py data data/graph.json --check
"""
import json
import sys
from pathlib import Path


RELATION_FIELDS = {
    "prerequisites": "prerequisite_of",
    "depends_on": "depends_on",
    "confusables": "contrasts_with",
    "applies_to": "applies_to",
}


def load_graphs(data_dir: Path, output_path: Path) -> list[tuple[Path, dict]]:
    graphs = []
    for path in sorted(data_dir.glob("*.json")):
        if path.resolve() == output_path.resolve():
            continue
        try:
            graph = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}: JSON decode error: {exc}") from exc
        if "nodes" in graph and "sources" in graph:
            graphs.append((path, graph))
    return graphs


def edge_id(edge_type: str, source: str, target: str) -> str:
    return f"{edge_type}.{source}.{target}".replace("_", "-")


def relation_edges(nodes: list[dict]) -> list[dict]:
    edges = {}
    node_ids = {node["id"] for node in nodes}

    for node in nodes:
        target = node["id"]
        for field, edge_type in RELATION_FIELDS.items():
            for related in node.get(field, []):
                if related not in node_ids:
                    continue
                if field == "prerequisites":
                    source, dest = related, target
                elif field == "confusables":
                    source, dest = sorted([target, related])
                else:
                    source, dest = target, related
                key = (edge_type, source, dest)
                edges[key] = {
                    "id": edge_id(edge_type, source, dest),
                    "type": edge_type,
                    "source": source,
                    "target": dest
                }

    return sorted(edges.values(), key=lambda item: (item["type"], item["source"], item["target"]))


def build(data_dir: Path, output_path: Path) -> dict:
    graphs = load_graphs(data_dir, output_path)
    if not graphs:
        raise ValueError(f"No graph files found in {data_dir}")

    sources = {}
    nodes = {}
    generated_from = []
    for path, graph in graphs:
        generated_from.append(str(path))
        for source in graph.get("sources", []):
            source_id = source["id"]
            if source_id in sources and sources[source_id] != source:
                raise ValueError(f"Conflicting source definition for {source_id}")
            sources[source_id] = source
        for node in graph.get("nodes", []):
            node_id = node["id"]
            if node_id in nodes and nodes[node_id] != node:
                raise ValueError(f"Conflicting node definition for {node_id}")
            nodes[node_id] = node

    node_list = sorted(nodes.values(), key=lambda item: item["id"])
    return {
        "schema_version": "0.1.0",
        "graph_id": "linguistics-mastery",
        "title": "Linguistics Mastery Graph",
        "description": "Combined mastery graph assembled from local spines. Initial content is CGEL Core.",
        "generated_from": generated_from,
        "sources": sorted(sources.values(), key=lambda item: item["id"]),
        "nodes": node_list,
        "edges": relation_edges(node_list)
    }


def main(data_dir: Path, output_path: Path, check: bool) -> int:
    try:
        graph = build(data_dir, output_path)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if check:
        if not output_path.exists():
            print(f"Missing output file: {output_path}", file=sys.stderr)
            return 1
        try:
            existing = json.loads(output_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            print(f"{output_path}: JSON decode error: {exc}", file=sys.stderr)
            return 1
        if existing != graph:
            print(f"{output_path} is out of sync with {data_dir}", file=sys.stderr)
            return 1
        print("OK: graph JSON is in sync.")
        return 0

    output_path.write_text(json.dumps(graph, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    print(f"Wrote {output_path}")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) not in {2, 3}:
        print(__doc__.strip(), file=sys.stderr)
        sys.exit(2)
    check = len(args) == 3 and args[2] == "--check"
    if len(args) == 3 and not check:
        print("Unknown option. Use --check.", file=sys.stderr)
        sys.exit(2)
    sys.exit(main(Path(args[0]), Path(args[1]), check))
