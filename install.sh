#!/usr/bin/env bash
# Instala el skillset explícito para Codex y Claude Code, sin hooks ni ruteo global.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "$DIR/scripts/install_explicit.py" "$@"
