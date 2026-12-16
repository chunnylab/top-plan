# top-plan

Lightweight, zero-notification second brain for agentic coding environments.

Instead of keeping upcoming project plans in an external note app and manually recalling them later, store a `TOP_PLAN.md` file inside each target repository. When you open a coding session in that repository, your agent reads `TOP_PLAN.md` and summarizes the active goal and next action before you start.

## What is here

- `SKILL.md`: Agent skill definition and `TOP_PLAN.md` format specification.
- `scripts/top-plan.py`: Zero-dependency Python 3 CLI for checking the current repository or scanning active plans across all repositories (`--all`, `--json`).
- `scripts/install.sh`: Symlinks the skill into local agent skill directories (`~/.agents/skills`, `~/.claude/skills`, `~/.codex/skills`, `~/.gemini/skills`) and links `top-plan` into `~/.local/bin`.
- `examples/`: Sanitized templates for `TOP_PLAN.md`, global agent rules, and `SessionStart` hook settings.
- `tests/`: Unit tests for parsing, filtering, and sorting plans.

## Install

```bash
git clone https://github.com/chunnylab/top-plan.git
cd top-plan
./scripts/install.sh
```

To also append the scoped auto-recall rule to existing global instruction files (`~/.gemini/GEMINI.md`, `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`) idempotently:

```bash
./scripts/install.sh --with-rule
```

Ensure `~/.local/bin` is on your `PATH`.

## Usage

Check the current repository (silent when no active `TOP_PLAN.md` exists):

```bash
top-plan
```

List all active plans across repositories under `$TOP_PLAN_ROOT` (defaults to `~/projects`):

```bash
top-plan --all
top-plan --all --json
```

See [examples/global-rule.example.md](examples/global-rule.example.md) and [examples/hook-settings.example.json](examples/hook-settings.example.json) to trigger automatic recall when a session starts.
