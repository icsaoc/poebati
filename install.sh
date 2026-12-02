#!/usr/bin/env bash
# Instalarea stilului de ieșire «Poebati» pentru Claude Code cu o singură comandă:
#   curl -fsSL https://raw.githubusercontent.com/icsaoc/poebati/main/install.sh | bash
#
# Instalează:
#   ~/.claude/output-styles/poebati.md        — tonul permanent (output style)
#   ~/.claude/skills/poebati/                 — skill-ul cu vorbularul complet și scenele
#   ~/.claude/hooks/style-reminder.sh         — reamintirea stilului la fiecare tură
#   ~/.claude/settings.json → "outputStyle": "Poebati" + înregistrarea hook-ului
set -euo pipefail

CLAUDE_DIR="${CLAUDE_DIR:-$HOME/.claude}"
RAW="${RAW:-https://raw.githubusercontent.com/icsaoc/poebati/main}"

mkdir -p "$CLAUDE_DIR/output-styles" "$CLAUDE_DIR/skills/poebati/references" "$CLAUDE_DIR/hooks"

curl -fsSL "$RAW/output-styles/poebati.md" -o "$CLAUDE_DIR/output-styles/poebati.md"
curl -fsSL "$RAW/skills/poebati/SKILL.md" -o "$CLAUDE_DIR/skills/poebati/SKILL.md"
for f in vorbular.md scenariuri.md ontologie.md; do
  curl -fsSL "$RAW/skills/poebati/references/$f" -o "$CLAUDE_DIR/skills/poebati/references/$f"
done
curl -fsSL "$RAW/hooks/style-reminder.sh" -o "$CLAUDE_DIR/hooks/style-reminder.sh"
chmod +x "$CLAUDE_DIR/hooks/style-reminder.sh"

SETTINGS="$CLAUDE_DIR/settings.json"
if command -v python3 >/dev/null 2>&1; then
  python3 - "$SETTINGS" "$CLAUDE_DIR/hooks/style-reminder.sh" <<'PY'
import json, os, sys
path, cmd = sys.argv[1], sys.argv[2]
data = {}
if os.path.exists(path):
    with open(path) as f:
        data = json.load(f)
data["outputStyle"] = "Poebati"
hooks = data.setdefault("hooks", {}).setdefault("UserPromptSubmit", [])
if not any(h.get("command") == cmd
           for group in hooks for h in group.get("hooks", [])):
    hooks.append({"hooks": [{"type": "command", "command": cmd}]})
with open(path, "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
PY
  echo "outputStyle: Poebati scris în $SETTINGS (plus hook-ul pe fiecare tură, ca tonul să țină toată sesiunea)"
else
  echo "python3 nu e găsit — activează stilul manual: /config -> Output style -> Poebati"
fi

echo "Gata. Repornește Claude Code."
