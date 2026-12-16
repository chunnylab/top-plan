#!/usr/bin/env python3
"""Inspect and summarize per-project TOP_PLAN.md files."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?", re.DOTALL)
HEADING_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)
SECTION_RE = re.compile(r"^##\s+(.+)$", re.MULTILINE)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text

    meta: dict[str, str] = {}
    for raw_line in match.group(1).splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.split("#", 1)[0].strip().strip("\"'")
        meta[key.strip().lower()] = value
    return meta, text[match.end() :]


def extract_sections(body: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    matches = list(SECTION_RE.finditer(body))
    for idx, match in enumerate(matches):
        name = match.group(1).strip().lower()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        content = body[start:end].strip()
        sections[name] = content
    return sections


def load_plan(plan_file: Path) -> dict[str, object] | None:
    if not plan_file.is_file():
        return None
    text = plan_file.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(text)
    title_match = HEADING_RE.search(body)
    title = title_match.group(1).strip() if title_match else plan_file.parent.name
    sections = extract_sections(body)
    return {
        "project": plan_file.parent.name,
        "path": str(plan_file),
        "status": meta.get("status", "active").lower(),
        "priority": meta.get("priority", "normal").lower(),
        "updated": meta.get("updated", ""),
        "source": meta.get("source", ""),
        "title": title,
        "goal": sections.get("goal", ""),
        "next_action": sections.get("next action", ""),
    }


def first_lines(text: str, limit: int = 3) -> list[str]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[:limit]


def format_plan_summary(plan: dict[str, object]) -> str:
    priority = str(plan["priority"]).upper()
    updated = f" ({plan['updated']})" if plan["updated"] else ""
    out = [f"[{priority}] {plan['project']}: {plan['title']}{updated}"]
    goal = str(plan.get("goal") or "").strip()
    if goal:
        out.append(f"  Goal: {' '.join(first_lines(goal, 2))}")
    next_action = str(plan.get("next_action") or "").strip()
    if next_action:
        out.append("  Next:")
        for line in first_lines(next_action, 3):
            out.append(f"    {line}")
    return "\n".join(out)


def scan_root(root: Path) -> list[dict[str, object]]:
    plans: list[dict[str, object]] = []
    if not root.is_dir():
        return plans
    for entry in sorted(root.iterdir()):
        if not entry.is_dir() or entry.name.startswith("."):
            continue
        plan = load_plan(entry / "TOP_PLAN.md")
        if plan and plan["status"] == "active":
            plans.append(plan)

    priority_rank = {"top": 0, "normal": 1}
    plans.sort(
        key=lambda p: (
            priority_rank.get(str(p["priority"]), 2),
            -(int(str(p["updated"]).replace("-", "")) if str(p["updated"]).replace("-", "").isdigit() else 0),
            str(p["project"]),
        )
    )
    return plans


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect active TOP_PLAN.md files.")
    parser.add_argument("--all", action="store_true", help="Scan all immediate subdirectories under --root.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(os.environ.get("TOP_PLAN_ROOT", str(Path.home() / "projects"))),
        help="Workspace root for --all (default: $TOP_PLAN_ROOT or ~/projects).",
    )
    parser.add_argument(
        "--path",
        type=Path,
        default=Path.cwd(),
        help="Project directory to check in single-project mode (default: cwd).",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of human-readable text.")
    args = parser.parse_args(argv)

    if args.all:
        plans = scan_root(args.root.expanduser())
        if args.json:
            print(json.dumps(plans, indent=2))
            return 0
        if not plans:
            return 0
        print("\n\n".join(format_plan_summary(plan) for plan in plans))
        return 0

    plan = load_plan(args.path.expanduser() / "TOP_PLAN.md")
    if not plan or plan["status"] != "active":
        if args.json:
            print("null")
        return 0

    if args.json:
        print(json.dumps(plan, indent=2))
    else:
        print(format_plan_summary(plan))
    return 0


if __name__ == "__main__":
    sys.exit(main())
