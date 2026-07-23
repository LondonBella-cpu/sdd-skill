#!/usr/bin/env python3
"""Shared helpers for lightweight SDD artifact analysis scripts."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class ArtifactItem:
    item_id: str
    text: str
    line_no: int


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def discover_artifacts(root: Path) -> tuple[Path | None, Path | None]:
    """Find a nearby spec/specify file and matching tasks file."""
    candidates = sorted(
        list(root.rglob("spec.md")) + list(root.rglob("specify.md")),
        key=lambda item: (len(item.parts), str(item)),
    )
    for spec_path in candidates:
        tasks_path = spec_path.with_name("tasks.md")
        if tasks_path.exists():
            return spec_path, tasks_path
    if candidates:
        return candidates[0], None
    tasks = sorted(root.rglob("tasks.md"), key=lambda item: (len(item.parts), str(item)))
    return None, tasks[0] if tasks else None


def normalize_id(prefix: str, raw: str | int) -> str:
    return f"{prefix.upper()}-{int(raw):03d}"


def extract_identified_items(text: str, *, prefix: str) -> list[ArtifactItem]:
    """Extract lines containing identifiers such as FR-001 or SC_002."""
    pattern = re.compile(rf"\b{re.escape(prefix)}[-_\s]?(\d{{1,4}})\b", re.IGNORECASE)
    items: dict[str, ArtifactItem] = {}
    for line_no, line in enumerate(text.splitlines(), start=1):
        match = pattern.search(line)
        if not match:
            continue
        item_id = normalize_id(prefix, match.group(1))
        cleaned = line.strip().lstrip("-*0123456789. )\t")
        items.setdefault(item_id, ArtifactItem(item_id=item_id, text=cleaned, line_no=line_no))
    return list(items.values())


def extract_section_items(text: str, *, heading_patterns: Iterable[str], prefix: str) -> list[ArtifactItem]:
    """Extract bullet or numbered items from a markdown section."""
    heading_res = [re.compile(pattern, re.IGNORECASE) for pattern in heading_patterns]
    section_started = False
    items: list[ArtifactItem] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("#"):
            if any(regex.search(stripped) for regex in heading_res):
                section_started = True
                continue
            if section_started:
                break
        if not section_started:
            continue
        if not stripped or stripped.startswith("|"):
            continue
        bullet = re.match(r"^(?:[-*]|\d+[.)])\s+(.*)$", stripped)
        if not bullet:
            continue
        item_text = bullet.group(1).strip()
        if not item_text:
            continue
        items.append(ArtifactItem(item_id=normalize_id(prefix, len(items) + 1), text=item_text, line_no=line_no))
    return items


def significant_terms(text: str) -> set[str]:
    terms = set()
    for raw in re.findall(r"[A-Za-z0-9_./:-]{3,}|[\u4e00-\u9fff]{2,}", text):
        value = raw.lower().strip(".,;:()[]{}")
        if len(value) >= 3 or re.search(r"[\u4e00-\u9fff]", value):
            terms.add(value)
    return terms


def has_text_coverage(item: ArtifactItem, tasks_text: str) -> bool:
    haystack = tasks_text.lower()
    if item.item_id.lower() in haystack:
        return True
    terms = significant_terms(item.text)
    if not terms:
        return False
    hits = sum(1 for term in terms if term in haystack)
    return hits >= min(3, max(1, len(terms) // 2))


def is_measurable(text: str) -> bool:
    lowered = text.lower()
    if re.search(r"\d+|%|ms|s\b|sec|second|minute|hour|<=|>=|<|>", lowered):
        return True
    measurable_words = {
        "must",
        "shall",
        "returns",
        "rejects",
        "passes",
        "fails",
        "exactly",
        "only",
        "never",
        "always",
    }
    return any(word in lowered for word in measurable_words)


def vague_terms(text: str) -> list[str]:
    lowered = text.lower()
    terms = [
        "fast",
        "simple",
        "easy",
        "robust",
        "secure",
        "efficient",
        "appropriate",
        "reasonable",
        "good",
        "better",
        "optimize",
        "improve",
        "as needed",
        "etc",
    ]
    return [term for term in terms if term in lowered]
