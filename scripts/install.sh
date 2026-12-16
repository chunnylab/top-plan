#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL_NAME="top-plan"
WITH_RULE=false

for arg in "$@"; do
  case "$arg" in
    --with-rule)
      WITH_RULE=true
      ;;
    *)
      echo "Unknown option: $arg" >&2
      echo "Usage: $0 [--with-rule]" >&2
      exit 1
      ;;
  esac
done

SKILL_ROOTS=(
  "$HOME/.agents/skills"
  "$HOME/.claude/skills"
  "$HOME/.codex/skills"
  "$HOME/.gemini/skills"
)

for root in "${SKILL_ROOTS[@]}"; do
  if [[ -d "$root" ]]; then
    ln -sfn "$REPO_DIR" "$root/$SKILL_NAME"
    echo "Linked $root/$SKILL_NAME -> $REPO_DIR"
  fi
done

mkdir -p "$HOME/.local/bin"
chmod +x "$REPO_DIR/scripts/top-plan.py"
ln -sfn "$REPO_DIR/scripts/top-plan.py" "$HOME/.local/bin/top-plan"
echo "Linked $HOME/.local/bin/top-plan -> $REPO_DIR/scripts/top-plan.py"

if [[ "$WITH_RULE" == true ]]; then
  RULE_FILES=(
    "$HOME/.gemini/GEMINI.md"
    "$HOME/.claude/CLAUDE.md"
    "$HOME/.codex/AGENTS.md"
  )

  for file in "${RULE_FILES[@]}"; do
    if [[ -f "$file" ]]; then
      if grep -qE '^# Top Plan$' "$file"; then
        echo "Rule already present in $file"
      else
        printf '\n# Top Plan\n\n- Scoped recall only (never scan unrelated projects): when starting work on a project that has `TOP_PLAN.md` with `status: active`, read that file first and summarize its Goal and Next Action in 2-3 bullets before proceeding.\n' >> "$file"
        echo "Added Top Plan rule to $file"
      fi
    fi
  done
fi
