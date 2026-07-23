#!/usr/bin/env python3
"""Analyze edge-case coverage between spec.md and tasks.md."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from sdd_artifact_utils import discover_artifacts, extract_section_items, has_text_coverage, read_text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, help="Path to spec.md or specify.md")
    parser.add_argument("--tasks", type=Path, help="Path to tasks.md")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Project root for auto-discovery")
    args = parser.parse_args()

    spec_path = args.spec
    tasks_path = args.tasks
    if spec_path is None or tasks_path is None:
        discovered_spec, discovered_tasks = discover_artifacts(args.root)
        spec_path = spec_path or discovered_spec
        tasks_path = tasks_path or discovered_tasks

    if spec_path is None or not spec_path.exists():
        raise SystemExit("spec file not found; pass --spec or run from a Spec Kit feature folder")

    spec_text = read_text(spec_path)
    tasks_text = read_text(tasks_path) if tasks_path and tasks_path.exists() else ""
    edge_cases = extract_section_items(
        spec_text,
        heading_patterns=[r"edge cases?", r"rules and edge cases", r"failure modes?", r"边界", r"异常"],
        prefix="E",
    )

    covered = []
    uncovered = []
    for item in edge_cases:
        payload = {"id": item.item_id, "line": item.line_no, "text": item.text}
        if has_text_coverage(item, tasks_text):
            covered.append(payload)
        else:
            uncovered.append(payload)

    print(
        json.dumps(
            {
                "spec": str(spec_path),
                "tasks": str(tasks_path) if tasks_path else None,
                "total_edge_cases": len(edge_cases),
                "covered_count": len(covered),
                "uncovered_count": len(uncovered),
                "coverage_percent": round((len(covered) / max(len(edge_cases), 1)) * 100, 2),
                "covered": covered,
                "uncovered": uncovered,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
