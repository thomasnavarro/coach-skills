#!/usr/bin/env bash
# Start the coach-skills dashboard
# Usage: bash web/run.sh [--port 8000] [--host 0.0.0.0]
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_ROOT"

if [ ! -d ".venv" ]; then
  echo "Error: .venv not found. Run: python3 -m venv .venv && .venv/bin/pip install -r requirements.txt"
  exit 1
fi

PORT="${PORT:-8000}"
HOST="${HOST:-127.0.0.1}"

echo "Coach Skills Dashboard"
echo "  URL: http://${HOST}:${PORT}"
echo "  (use HOST=0.0.0.0 to expose on LAN for mobile access)"
echo ""

exec .venv/bin/uvicorn web.app:app \
  --host "$HOST" \
  --port "$PORT" \
  --reload \
  "$@"
