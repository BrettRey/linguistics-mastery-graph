#!/usr/bin/env python3
"""
Validate a JSON file against a JSON Schema.

Usage:
  python3 scripts/validate.py data/cgel-core.json schema/graph.schema.json
"""
import json
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    print("Missing dependency: jsonschema. Install with: pip install jsonschema", file=sys.stderr)
    sys.exit(2)


def record_id(record: dict) -> str:
    for key in ("graph_id", "id"):
        if key in record:
            return str(record[key])
    return "<missing-id>"


def main(input_path: Path, schema_path: Path) -> int:
    try:
        document = json.loads(input_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"{input_path}: JSON decode error: {exc}", file=sys.stderr)
        return 1

    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(document), key=lambda err: list(err.path))

    if errors:
        print(f"id={record_id(document)}", file=sys.stderr)
        for error in errors:
            path = ".".join(str(part) for part in error.path) if error.path else "<root>"
            print(f"  - {path}: {error.message}", file=sys.stderr)
        return 1

    print(f"OK: {input_path} validates against {schema_path}.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__.strip(), file=sys.stderr)
        sys.exit(2)
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2])))
