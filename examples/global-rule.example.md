# Top Plan Recall Rule

Add these lines to your global agent instructions (such as `~/.gemini/GEMINI.md`, `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, or a project `AGENTS.md`), or run `./scripts/install.sh --with-rule` to append them idempotently:

```markdown
# Top Plan

- Scoped recall only (never scan unrelated projects): when starting work on a project that has `TOP_PLAN.md` with `status: active`, read that file first and summarize its Goal and Next Action in 2-3 bullets before proceeding.
```
