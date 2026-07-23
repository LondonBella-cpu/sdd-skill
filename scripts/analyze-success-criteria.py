#!/usr/bin/env python3
"""Analyze success-criteria coverage between spec.md and tasks.md."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from sdd_artifact_utils import (
    discover_artifacts,
    extract_identified_items,
    extract_section_items,
    has_text_coverage,
    is_measurable,
    read_text,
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
    criteria = extract_identified_items(spec_text, prefix="SC")
    if not criteria:
        criteria = extract_section_items(
            spec_text,
            heading_patterns=[r"success criteria", r"acceptance criteria", r"验收"],
            prefix="SC",
        )

    covered = []
    missing_verification = []
    unmeasurable = []
    for item in criteria:
        if has_text_coverage(item, tasks_text):
            covered.append(item.item_id)
        else:
            missing_verification.append(item.item_id)
        if not is_measurable(item.text):
            unmeasurable.append({"id": item.item_id, "line": item.line_no, "text": item.text})

    print(
        json.dumps(
            {
                "spec": str(spec_path),
                "tasks": str(tasks_path) if tasks_path else None,
                "total_success_criteria": len(criteria),
                "covered_count": len(covered),
                "missing_verification_count": len(missing_verification),
                "coverage_percent": round((len(covered) / max(len(criteria), 1)) * 100, 2),
                "covered": covered,
                "missing_verification": missing_verification,
                "unmeasurable": unmeasurable,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
