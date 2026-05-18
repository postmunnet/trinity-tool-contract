#!/usr/bin/env python3
"""Validate Trinity Tool Contract v1.0 envelopes."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import jsonschema


ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = {
    "input": ROOT / "schema" / "input-envelope.v1.schema.json",
    "output": ROOT / "schema" / "output-envelope.v1.schema.json",
}


def load_json(path: Path) -> object:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema", choices=sorted(SCHEMAS), required=True)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()

    schema = load_json(SCHEMAS[args.schema])
    ok = True
    for path in args.files:
        try:
            jsonschema.validate(load_json(path), schema)
        except Exception as exc:  # jsonschema exposes multiple exception types.
            print(f"FAIL {path}: {exc}", file=sys.stderr)
            ok = False
        else:
            print(f"PASS {path}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
