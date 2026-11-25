#!/usr/bin/env bash
# Beeclue Skills — Universal AI Agent Installer
# Installs Beeclue skills to AGY, Claude Code, Codex, OpenCode, and ~/.agents/skills/

set -e

# Supported Agent Directories
AGY_DIR="$HOME/.gemini/config/skills"
CLAUDE_DIR="$HOME/.claude/skills"
CODEX_DIR="$HOME/.codex/skills"
OPENCODE_DIR="$HOME/.opencode/skills"
UNIVERSAL_DIR="$HOME/.agents/skills"

# Parse CLI arguments
TARGET_AGENT="all"
TARGET_SKILL=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --agent|-a)
      TARGET_AGENT="$2"
      shift 2
      ;;
    --skill|-s)
      TARGET_SKILL="$2"
      shift 2
      ;;
    --all)
      TARGET_AGENT="all"
      shift
      ;;
    --help|-h)
      echo "Beeclue Skills — Universal AI Agent Installer"
      echo "Usage: ./install.sh [--agent agy|claude|codex|opencode|all] [--skill <skill-name>]"
      exit 0
      ;;
    *)
      echo "Unknown option: $1"
      echo "Usage: ./install.sh [--agent agy|claude|codex|opencode|all] [--skill <skill-name>]"
      exit 1
      ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"

# Detect if running from repo or remote
if [ ! -d "$SKILLS_DIR" ]; then
  TEMP_CLONE=$(mktemp -d)
  echo "Cloning Beeclue Skills repository..."
  git clone --depth 1 https://github.com/beeclue/beeclue-skills.git "$TEMP_CLONE"
  SKILLS_DIR="$TEMP_CLONE/skills"
  trap 'rm -rf "$TEMP_CLONE"' EXIT
fi

# Determine destination directories
DEST_DIRS=()
case "$TARGET_AGENT" in
  agy|antigravity|gemini)
    DEST_DIRS=("$AGY_DIR")
    ;;
  claude|claude-code)
    DEST_DIRS=("$CLAUDE_DIR")
    ;;
  codex)
    DEST_DIRS=("$CODEX_DIR")
    ;;
  opencode)
    DEST_DIRS=("$OPENCODE_DIR")
    ;;
  all)
    DEST_DIRS=("$AGY_DIR" "$CLAUDE_DIR" "$CODEX_DIR" "$OPENCODE_DIR" "$UNIVERSAL_DIR")
    ;;
  *)
    echo "Unsupported agent: $TARGET_AGENT"
    echo "Supported agents: agy, claude, codex, opencode, all"
    exit 1
    ;;
esac

# Find skills to install
SKILLS_TO_INSTALL=()
if [ -n "$TARGET_SKILL" ]; then
  if [ ! -d "$SKILLS_DIR/$TARGET_SKILL" ]; then
    echo "Skill not found: $TARGET_SKILL"
    exit 1
  fi
  SKILLS_TO_INSTALL=("$TARGET_SKILL")
else
  for s in "$SKILLS_DIR"/*; do
    [ -d "$s" ] && SKILLS_TO_INSTALL+=("$(basename "$s")")
  done
fi

echo "═══════════════════════════════════════════════════════════════"
echo "Beeclue Skills — Installing to: $TARGET_AGENT"
echo "Skills to install: ${SKILLS_TO_INSTALL[*]}"
echo "═══════════════════════════════════════════════════════════════"

for dir in "${DEST_DIRS[@]}"; do
  mkdir -p "$dir"
  for skill in "${SKILLS_TO_INSTALL[@]}"; do
    rm -rf "$dir/$skill"
    cp -r "$SKILLS_DIR/$skill" "$dir/$skill"
    echo "✓ Installed $skill → $dir/$skill"
  done
done

echo ""
echo "🎉 Installation complete!"
