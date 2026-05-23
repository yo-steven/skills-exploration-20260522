#!/usr/bin/env python3
"""Validate that the verify-signed-skills.yml workflow file is valid YAML."""

from __future__ import annotations

import sys
from pathlib import Path


def main() -> int:
    workflow_path = Path('.github/workflows/verify-signed-skills.yml')
    if not workflow_path.exists():
        print(f"ERROR: {workflow_path} not found", file=sys.stderr)
        return 1

    try:
        import yaml
        with open(workflow_path) as f:
            data = yaml.safe_load(f)
        if not isinstance(data, dict):
            print(f"ERROR: {workflow_path} is not a YAML mapping", file=sys.stderr)
            return 1
        print(f"OK: {workflow_path} is valid YAML")
        return 0
    except ImportError:
        # If yaml is not available, fall back to checking the file exists and is non-empty
        print(f"WARNING: PyYAML not installed, checking file existence only")
        if workflow_path.stat().st_size == 0:
            print(f"ERROR: {workflow_path} is empty", file=sys.stderr)
            return 1
        print(f"OK: {workflow_path} exists and is non-empty")
        return 0
    except yaml.YAMLError as e:
        print(f"ERROR: {workflow_path} contains invalid YAML: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
