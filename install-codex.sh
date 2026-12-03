#!/usr/bin/env bash
# Instalează stilul global Poebati în Codex CLI:
#   bash ./install-codex.sh
#   bash ./install-codex.sh --uninstall
# Din URL:
#   curl -fsSL https://raw.githubusercontent.com/icsaoc/poebati/main/install-codex.sh | bash
set -euo pipefail

CODEX_DIR="${CODEX_DIR:-${CODEX_HOME:-$HOME/.codex}}"
RAW="${RAW:-https://raw.githubusercontent.com/icsaoc/poebati/main}"
MODE="${1:-install}"
REMINDER='echo "{\"hookSpecificOutput\":{\"hookEventName\":\"UserPromptSubmit\",\"additionalContext\":\"Poebati style is active. Remember to follow the specific guidelines of the Poebati Style section in AGENTS.md.\"}}"'

case "$MODE" in
  install|--uninstall) ;;
  *) echo "Utilizare: bash install-codex.sh [--uninstall]" >&2; exit 2 ;;
esac
command -v python3 >/dev/null 2>&1 || { echo "Este necesar Python 3." >&2; exit 1; }

stage="$(mktemp -d)"
trap 'rm -rf -- "$stage"' EXIT
if [ "$MODE" = install ]; then
  SOURCE_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]:-/dev/null}")" && pwd)"
  fetch_file() {
    local relative_path="$1"
    local destination="$2"
    if [ -f "$SOURCE_DIR/codex/AGENTS-poebati.md" ]; then
      cp "$SOURCE_DIR/$relative_path" "$destination"
    else
      curl -fsSL "$RAW/$relative_path" -o "$destination"
    fi
  }

  fetch_file codex/AGENTS-poebati.md "$stage/section.md"
  for f in vorbular.md scenariuri.md ontologie.md; do
    fetch_file "skills/poebati/references/$f" "$stage/$f"
  done
fi

python3 - "$CODEX_DIR" "$MODE" "$stage" "$REMINDER" <<'PY'
import json
from pathlib import Path
import re
import sys

profile = Path(sys.argv[1])
mode = sys.argv[2]
stage = Path(sys.argv[3])
reminder = sys.argv[4]

agents = profile / "AGENTS.md"
hooks_path = profile / "hooks.json"
text = agents.read_text(encoding="utf-8-sig") if agents.exists() else ""
data = json.loads(hooks_path.read_text(encoding="utf-8-sig")) if hooks_path.exists() else {}

start = "<!-- poebati:start -->"
end = "<!-- poebati:end -->"
section_pattern = re.compile(r"(?ms)^" + re.escape(start) + r"\n.*?^" + re.escape(end) + r"(?:\n|$)")
sections = list(section_pattern.finditer(text))
if text.count(start) != len(sections) or text.count(end) != len(sections) or len(sections) > 1:
    raise SystemExit("Marcaje Poebati incomplete sau duplicate în AGENTS.md.")

if mode == "install":
    section = (stage / "section.md").read_text(encoding="utf-8").strip() + "\n"
    separator = "\n" if text and not text.endswith("\n") else ""
    updated = section_pattern.sub(lambda _: section, text) if sections else text + separator + section
    groups = data.setdefault("hooks", {}).setdefault("UserPromptSubmit", [])
    if not any(hook.get("command") == reminder for group in groups for hook in group.get("hooks", [])):
        groups.append({"hooks": [{"type": "command", "command": reminder, "timeout": 5}]})
    (stage / "AGENTS.md").write_text(updated, encoding="utf-8")
    (stage / "hooks.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
else:
    groups = data.get("hooks", {}).get("UserPromptSubmit", [])
    kept_groups = []
    removed = False
    for group in groups:
        handlers = group.get("hooks", [])
        kept_handlers = [hook for hook in handlers if hook.get("command") != reminder]
        if len(kept_handlers) == len(handlers):
            kept_groups.append(group)
        else:
            removed = True
            if kept_handlers:
                kept_groups.append({**group, "hooks": kept_handlers})

    if sections:
        agents.write_text(section_pattern.sub("", text), encoding="utf-8")
    if removed:
        data["hooks"]["UserPromptSubmit"] = kept_groups
        hooks_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
PY

if [ "$MODE" = --uninstall ]; then
  echo "Stilul Poebati și hook-ul său au fost dezactivate. Repornește Codex."
  exit 0
fi

mkdir -p "$CODEX_DIR/poebati/references"
for f in vorbular.md scenariuri.md ontologie.md; do
  cp "$stage/$f" "$CODEX_DIR/poebati/references/$f"
done
cp "$stage/AGENTS.md" "$CODEX_DIR/AGENTS.md"
cp "$stage/hooks.json" "$CODEX_DIR/hooks.json"
echo "Stilul Poebati a fost instalat. Deschide o sesiune Codex nouă și verifică /hooks."
