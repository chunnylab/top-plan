---
name: top-plan
description: Manage and recall per-project TOP_PLAN.md files as a lightweight, zero-notification second brain inside agentic coding environments. Use when starting a session in a project with TOP_PLAN.md, when saving upcoming work plans to a target repo, or when listing active priorities across projects.
---

# Top Plan

Store upcoming project plans inside the target repository as `TOP_PLAN.md` so any coding agent can recall and summarize them when you return to that project.

## File Location and Format

Place `TOP_PLAN.md` at the root of the target project:

```markdown
---
status: active
priority: top
updated: 2026-12-16
---

# Top Plan: Short descriptive title

## Goal
One or two sentences describing the outcome.

## Next Action
1. First concrete step.
2. Second concrete step.

## Constraints
- Any scope or technical boundaries.
```

### Frontmatter Fields

| Field | Values | Meaning |
|---|---|---|
| `status` | `active`, `paused`, `done` | Only `active` plans are surfaced on session start or by `top-plan`. |
| `priority` | `top`, `normal` | `top` plans sort before `normal` plans in cross-project scans. |
| `updated` | `YYYY-MM-DD` | Last modified date, used as tie-breaker when sorting. |
| `source` | optional string | Origin tag (for example `roadmap` or `research`). |

## Agent Workflow

1. **At session start:** If `TOP_PLAN.md` exists in the current repository and has `status: active`, read it before starting work and present a 2-3 bullet summary (title, priority, goal, first next action).
2. **When capturing a new plan:** Write or update `TOP_PLAN.md` in the target repository with `status: active` and today's date in `updated`. Keep Goal and Next Action concise and actionable.
3. **When finishing or shelving a plan:** Update `status` to `done` or `paused` and refresh `updated`, or remove `TOP_PLAN.md` if the work is tracked elsewhere (such as `CHANGELOG.md`).

## CLI Helper

`scripts/top-plan.py` (installed as `top-plan` in `~/.local/bin`) inspects `TOP_PLAN.md` files using Python stdlib only:

```bash
top-plan                  # Summarize ./TOP_PLAN.md if status is active (silent otherwise)
top-plan --all            # List all active plans under $TOP_PLAN_ROOT (default: ~/projects)
top-plan --all --json     # Machine-readable JSON output for external tools or schedulers
```
