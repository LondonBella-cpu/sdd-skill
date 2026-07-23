#!/usr/bin/env python3
"""Analyze requirement coverage between spec.md and tasks.md."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from sdd_artifact_utils import (
    discover_artifacts,
    extract_identified_items,
    has_text_coverage,
    is_measurable,
    read_text,
    vague_terms,
)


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
    requirements = extract_identified_items(spec_text, prefix="FR")

    covered = []
    uncovered = []
    vague = []
    for item in requirements:
        if has_text_coverage(item, tasks_text):
            covered.append(item.item_id)
        else:
            uncovered.append(item.item_id)
        vague_words = vague_terms(item.text)
        if vague_words or not is_measurable(item.text):
            vague.append(
                {
                    "id": item.item_id,
                    "line": item.line_no,
                    "text": item.text,
                    "vague_terms": vague_words,
                    "measurable": is_measurable(item.text),
                }
            )

    print(
        json.dumps(
            {
                "spec": str(spec_path),
                "tasks": str(tasks_path) if tasks_path else None,
                "total_requirements": len(requirements),
                "covered_count": len(covered),
                "uncovered_count": len(uncovered),
                "coverage_percent": round((len(covered) / max(len(requirements), 1)) * 100, 2),
                "covered": covered,
                "uncovered": uncovered,
                "vague_or_unmeasurable": vague,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
