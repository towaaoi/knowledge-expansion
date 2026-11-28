#!/usr/bin/env python3
"""Validate syntax and top-level shapes of structured files under data/.

This generic validator is intentionally modest: domain-specific schemas are
the responsibility of repositories created from this template.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml


def validate(root: Path) -> int:
    data_dir = root / "data"
    failures: list[str] = []
    count = 0
    if not data_dir.exists():
        print("data/ is absent: nothing to validate")
        return 0
    for path in sorted(data_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in {".yaml", ".yml", ".json"}:
            continue
        count += 1
        try:
            with path.open(encoding="utf-8") as stream:
                if path.suffix.lower() == ".json":
                    value = json.load(stream)
                else:
                    value = yaml.safe_load(stream)
            if not isinstance(value, (dict, list)):
                raise ValueError("top-level content must be an object or array")
        except (OSError, UnicodeError, ValueError, yaml.YAMLError) as exc:
            failures.append(f"{path.relative_to(root)}: {exc}")
    if failures:
        for message in failures:
            print(f"ERROR: {message}", file=sys.stderr)
        return 1
    print(f"Validated {count} structured file(s); syntax and top-level shape only.")
    return 0


if __name__ == "__main__":
    sys.exit(validate(Path(__file__).resolve().parents[1]))
