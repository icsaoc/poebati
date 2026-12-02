#!/usr/bin/env bash
# Instalarea stilului «Poebati» pentru OpenAI Codex CLI cu o singură comandă:
#   curl -fsSL https://raw.githubusercontent.com/icsaoc/poebati/main/install-codex.sh | bash
#
# Dezinstalare:
#   ... | bash -s -- --uninstall
#
# Instalează:
#   ~/.codex/AGENTS.md                — secțiunea Poebati între marcajele <!-- poebati:start/end -->
#                                       (restul conținutului fișierului nu se atinge)
#   ~/.codex/poebati/references/      — vorbularul complet și scenele-etalon
#   ~/.codex/hooks.json               — hook UserPromptSubmit: reamintirea stilului la fiecare tură,
#                                       același mecanism ca la stilurile Claude Code
set -euo pipefail

CODEX_DIR="${CODEX_DIR:-$HOME/.codex}"
RAW="${RAW:-https://raw.githubusercontent.com/icsaoc/poebati/main}"
MODE="${1:-install}"

command -v python3 >/dev/null 2>&1 || { echo "e nevoie de python3"; exit 1; }

REMINDER='echo "{\"hookSpecificOutput\":{\"hookEventName\":\"UserPromptSubmit\",\"additionalContext\":\"Poebati style is active. Remember to follow the specific guidelines of the Poebati Style section in AGENTS.md.\"}}"'

if [ "$MODE" = "--uninstall" ]; then
  python3 - "$CODEX_DIR" <<'PY'
import json, os, re, sys
codex = sys.argv[1]
agents = os.path.join(codex, "AGENTS.md")
if os.path.exists(agents):
    text = open(agents).read()
    new = re.sub(r"\n?<!-- poebati:start -->.*?<!-- poebati:end -->\n?", "\n", text, flags=re.S)
    open(agents, "w").write(new)
hooks_path = os.path.join(codex, "hooks.json")
if os.path.exists(hooks_path):
    data = json.load(open(hooks_path))
    ups = data.get("hooks", {}).get("UserPromptSubmit", [])
    data.get("hooks", {})["UserPromptSubmit"] = [
        g for g in ups
        if not any("Poebati style is active" in h.get("command", "") for h in g.get("hooks", []))
    ]
    json.dump(data, open(hooks_path, "w"), indent=2, ensure_ascii=False)
print("Poebati a fost scos din Codex. Repornește codex.")
PY
  exit 0
fi

mkdir -p "$CODEX_DIR/poebati/references"

TMP_SECTION=$(mktemp)
if [ -f "$(dirname "${BASH_SOURCE[0]:-/dev/null}")/codex/AGENTS-poebati.md" ]; then
  SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  cp "$SELF_DIR/codex/AGENTS-poebati.md" "$TMP_SECTION"
  for f in vorbular.md scenariuri.md ontologie.md; do
    cp "$SELF_DIR/skills/poebati/references/$f" "$CODEX_DIR/poebati/references/$f"
  done
else
  curl -fsSL "$RAW/codex/AGENTS-poebati.md" -o "$TMP_SECTION"
  for f in vorbular.md scenariuri.md ontologie.md; do
    curl -fsSL "$RAW/skills/poebati/references/$f" -o "$CODEX_DIR/poebati/references/$f"
  done
fi

python3 - "$CODEX_DIR" "$TMP_SECTION" "$REMINDER" <<'PY'
import json, os, re, sys
codex, section_path, reminder_cmd = sys.argv[1], sys.argv[2], sys.argv[3]
section = open(section_path).read().strip()

# AGENTS.md: înlocuiește secțiunea dintre marcaje sau adaugă la sfîrșit.
agents = os.path.join(codex, "AGENTS.md")
text = open(agents).read() if os.path.exists(agents) else ""
if "<!-- poebati:start -->" in text:
    text = re.sub(r"<!-- poebati:start -->.*?<!-- poebati:end -->", section, text, flags=re.S)
else:
    text = (text.rstrip() + "\n\n" if text.strip() else "") + section + "\n"
open(agents, "w").write(text)

# hooks.json: adaugă idempotent hook-ul UserPromptSubmit.
hooks_path = os.path.join(codex, "hooks.json")
data = {}
if os.path.exists(hooks_path):
    data = json.load(open(hooks_path))
ups = data.setdefault("hooks", {}).setdefault("UserPromptSubmit", [])
already = any("Poebati style is active" in h.get("command", "")
              for g in ups for h in g.get("hooks", []))
if not already:
    ups.append({"hooks": [{"type": "command", "command": reminder_cmd, "timeout": 5}]})
json.dump(data, open(hooks_path, "w"), indent=2, ensure_ascii=False)
with open(hooks_path, "a") as f:
    f.write("\n")
print("Secțiunea Poebati în", agents)
print("Hook-ul pe fiecare tură în", hooks_path)
PY

rm -f "$TMP_SECTION"
echo "Gata. Repornește codex — și o să vorbească pe limba noastră."
