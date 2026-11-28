#!/bin/bash
set -e
cd "$(dirname "$0")"
source venv/bin/activate

trap 'ollama stop qwen3.4b >/dev/null 2>&1 || true' EXIT

python3 make_fakes.py
python3 agent.py
echo "Done. The report is saved in report.txt"
