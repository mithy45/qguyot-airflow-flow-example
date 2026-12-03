#!/usr/bin/env python3
"""This repository *is* one data flow. It owns a single `flow.json` and nothing
else — the orchestration comes from the shared library.

This script shows what a flow repo does: hand its config to the shared
`DataformDagBuilder`, which returns the full DAG. In a real deployment the
library is installed as a dependency; here we point at a local checkout so the
example runs with the standard library only.

    python3 build.py
"""
import json
import os
import sys

# Point at a local checkout of qguyot-airflow-dag-builders (sibling folder).
LIB_SRC = os.environ.get(
    "DAGBUILDERS_SRC",
    os.path.join(os.path.dirname(__file__), "..", "qguyot-airflow-dag-builders", "src"),
)
sys.path.insert(0, LIB_SRC)

try:
    from dagbuilders import DataformDagBuilder
except ModuleNotFoundError:
    sys.exit(
        "Could not import dagbuilders. Clone qguyot-airflow-dag-builders next to this\n"
        "repo, or set DAGBUILDERS_SRC to its src/ directory."
    )


def main() -> int:
    with open(os.path.join(os.path.dirname(__file__), "flow.json")) as f:
        config = json.load(f)

    plan = DataformDagBuilder(config).build()
    print(f"Generated DAG '{plan.dag_id}' from flow.json")
    print(f"  scheduled on input assets: {plan.input_assets}")
    print(f"  tasks: {plan.task_ids()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
