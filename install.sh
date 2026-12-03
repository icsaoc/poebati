#!/usr/bin/env bash
# Instalarea stilului de ieșire «Poebati» pentru Claude Code dintr-o clonă:
#   bash ./install.sh
# Din URL:
#   curl -fsSL https://raw.githubusercontent.com/icsaoc/poebati/main/install.sh | bash
#
# Instalează:
#   ~/.claude/output-styles/poebati.md        — tonul permanent (output style)
#   ~/.claude/skills/poebati/                 — skill-ul cu vorbularul complet și scenele
#   ~/.claude/hooks/style-reminder.sh         — reamintirea stilului la fiecare tură
#   ~/.claude/settings.json → "outputStyle": "Poebati" + înregistrarea hook-ului
set -euo pipefail

CLAUDE_DIR="${CLAUDE_DIR:-$HOME/.claude}"
SOURCE_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]:-/dev/null}")" && pwd)"
stage="$(mktemp -d)"
trap 'rm -rf -- "$stage"' EXIT

fetch_file() {
  local relative_path="$1"
  local destination="$2"
  if [ -z "${RAW:-}" ] && [ -f "$SOURCE_DIR/.claude-plugin/plugin.json" ]; then
    cp "$SOURCE_DIR/$relative_path" "$destination"
  else
    curl -fsSL "${RAW:-https://raw.githubusercontent.com/icsaoc/poebati/main}/$relative_path" -o "$destination"
  fi
}

fetch_file output-styles/poebati.md "$stage/poebati.md"
fetch_file skills/poebati/SKILL.md "$stage/SKILL.md"
for f in vorbular.md scenariuri.md ontologie.md; do
  fetch_file "skills/poebati/references/$f" "$stage/$f"
done
fetch_file hooks/style-reminder.sh "$stage/style-reminder.sh"

SETTINGS="$CLAUDE_DIR/settings.json"
if command -v python3 >/dev/null 2>&1; then
  python3 - "$SETTINGS" "$CLAUDE_DIR/hooks/style-reminder.sh" "$stage/settings.json" <<'PY'
import json
from pathlib import Path
import shlex
import sys

settings = Path(sys.argv[1])
hook_path = str(Path(sys.argv[2]).absolute())
staged_settings = Path(sys.argv[3])
data = json.loads(settings.read_text(encoding="utf-8-sig")) if settings.exists() else {}
data["outputStyle"] = "Poebati"
groups = data.setdefault("hooks", {}).setdefault("UserPromptSubmit", [])
command = shlex.quote(hook_path)
matching_hooks = [
    hook for group in groups for hook in group.get("hooks", [])
    if hook.get("type") == "command" and hook.get("command") in {hook_path, command}
]
if matching_hooks:
    for hook in matching_hooks:
        hook["command"] = command
else:
    groups.append({"hooks": [{"type": "command", "command": command}]})
staged_settings.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
PY
fi

mkdir -p "$CLAUDE_DIR/output-styles" "$CLAUDE_DIR/skills/poebati/references" "$CLAUDE_DIR/hooks"

cp "$stage/poebati.md" "$CLAUDE_DIR/output-styles/poebati.md"
cp "$stage/SKILL.md" "$CLAUDE_DIR/skills/poebati/SKILL.md"
for f in vorbular.md scenariuri.md ontologie.md; do
  cp "$stage/$f" "$CLAUDE_DIR/skills/poebati/references/$f"
done
cp "$stage/style-reminder.sh" "$CLAUDE_DIR/hooks/style-reminder.sh"
chmod +x "$CLAUDE_DIR/hooks/style-reminder.sh"

if [ -f "$stage/settings.json" ]; then
  cp "$stage/settings.json" "$SETTINGS"
  echo "Stilul Poebati și hook-ul UserPromptSubmit au fost configurate în $SETTINGS."
else
  echo "python3 nu e găsit — activează stilul manual: /config -> Output style -> Poebati"
fi

echo "Gata. Repornește Claude Code."
