#!/usr/bin/env bash
# 1-command start: builds a search link, reads 3 sample pages and checks the saved datasets, all offline.
# Needs uv (https://docs.astral.sh/uv/), which fetches Python and the pinned packages itself.
set -euo pipefail
cd "$(dirname "$0")"
command -v uv >/dev/null || { echo "Install uv first: https://docs.astral.sh/uv/getting-started/installation/" >&2; exit 1; }
exec uv run --quiet --no-project --python 3.12 --with beautifulsoup4==4.15.0 --with requests==2.34.2 python demo.py
