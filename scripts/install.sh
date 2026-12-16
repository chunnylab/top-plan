#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL_NAME="top-plan"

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
