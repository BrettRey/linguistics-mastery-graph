#!/usr/bin/env python3
"""
Cross-file quality checks for a mastery graph.

Usage:
  python3 scripts/quality.py data/graph.json
"""
import json
import sys
from pathlib import Path


RELATION_FIELDS = ("prerequisites", "depends_on", "confusables", "applies_to")


def duplicate_values(values: list[str]) -> list[str]:
    seen = set()
    duplicates = []
    for value in values:
        if value in seen and value not in duplicates:
            duplicates.append(value)
        seen.add(value)
    return duplicates


def main(graph_path: Path) -> int:
    try:
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"{graph_path}: JSON decode error: {exc}", file=sys.stderr)
        return 1

    errors = []
    warnings = []
    source_ids = {source["id"] for source in graph.get("sources", [])}
    source_kinds = {source["id"]: source["kind"] for source in graph.get("sources", [])}
    node_ids = [node.get("id", "") for node in graph.get("nodes", [])]
    node_id_set = set(node_ids)

    for duplicate in duplicate_values(node_ids):
        errors.append(f"duplicate node id: {duplicate}")

    for node in graph.get("nodes", []):
        node_id = node["id"]
        for source_id in node.get("sources", []):
            if source_id not in source_ids:
                errors.append(f"{node_id}: unknown node source {source_id}")

        for field in RELATION_FIELDS:
            for related in node.get(field, []):
                if related not in node_id_set:
                    errors.append(f"{node_id}: dangling {field} reference {related}")

        for field in RELATION_FIELDS:
            duplicates = duplicate_values(node.get(field, []))
            for duplicate in duplicates:
                warnings.append(f"{node_id}: duplicate {field} reference {duplicate}")

        if not node.get("diagnostics"):
            errors.append(f"{node_id}: missing diagnostics")
        if not node.get("mastery_tasks"):
            errors.append(f"{node_id}: missing mastery tasks")

        for example in node.get("examples", []):
            example_source = example.get("source_id")
            if example_source not in source_ids:
                errors.append(f"{node_id}: example has unknown source_id {example_source}")
                continue
            if example.get("kind") == "constructed" and source_kinds.get(example_source) != "constructed":
                errors.append(f"{node_id}: constructed example cites non-constructed source {example_source}")
            if example.get("kind") == "source-backed" and source_kinds.get(example_source) == "constructed":
                errors.append(f"{node_id}: source-backed example cites constructed source")

        for task in node.get("mastery_tasks", []):
            prompt = task.get("prompt", "").lower()
            if "define " in prompt and task.get("kind") == "explain":
                warnings.append(f"{node_id}: mastery task may be definition-recall-heavy: {task.get('id')}")

    for edge in graph.get("edges", []):
        if edge.get("source") not in node_id_set:
            errors.append(f"{edge.get('id')}: edge source is unknown: {edge.get('source')}")
        if edge.get("target") not in node_id_set:
            errors.append(f"{edge.get('id')}: edge target is unknown: {edge.get('target')}")

    cgelbank_nodes = [node["id"] for node in graph.get("nodes", []) if "cgelbank" in node.get("tags", [])]
    if cgelbank_nodes and "lingputation-registry-cgelbank" not in source_ids:
        errors.append("CGELBank-tagged nodes exist but lingputation registry source is missing")

    if warnings:
        print("Warnings:")
        for warning in warnings:
            print(f"  - {warning}")

    if errors:
        print("Errors:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("OK: quality checks passed.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        sys.exit(2)
    sys.exit(main(Path(sys.argv[1])))
