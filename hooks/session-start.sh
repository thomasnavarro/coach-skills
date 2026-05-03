#!/bin/bash
# coach-skills session start hook
# Injecte le méta-skill using-coach-skills dans chaque nouvelle session

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILLS_DIR="$(dirname "$SCRIPT_DIR")/skills"
META_SKILL="$SKILLS_DIR/using-coach-skills/SKILL.md"

if [ -f "$META_SKILL" ]; then
  # Escape content for valid JSON string (newlines, quotes, backslashes, tabs)
  CONTENT=$(.venv/bin/python3 -c "
import json, sys
with open(sys.argv[1]) as f:
    content = f.read()
# json.dumps produces a valid JSON string with all escaping
# Strip surrounding quotes since we embed it ourselves
print(json.dumps(content)[1:-1])
" "$META_SKILL")

  cat <<EOF
{
  "priority": "IMPORTANT",
  "message": "coach-skills loaded. Use the skill discovery flowchart to find the right coaching command for your task.\n\n${CONTENT}"
}
EOF
else
  echo '{"priority": "INFO", "message": "coach-skills: using-coach-skills meta-skill not found. Skills may still be available individually via /sync, /workout, /debrief, /check-in, /race."}'
fi
