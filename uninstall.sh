#!/usr/bin/env bash
# Desconecta solo el skillset enlazado por install.sh; conserva el resto de skills y ajustes.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
python3 - "$DIR" <<'PY'
from pathlib import Path
import os, sys
sources = {(Path(sys.argv[1]) / 'skills' / name).resolve() for name in ['skillset-desarrollo', 'skillset-claude']}
for root in [Path(os.environ.get('CODEX_HOME', str(Path.home()/'.codex'))) / 'skills', Path.home()/'.claude/skills']:
    p = root / 'skillset-desarrollo'
    if p.is_symlink() and p.resolve() in sources:
        p.unlink()
        print(f'Desconectado {p}')
    else: print(f'Sin cambios en {p}')
PY
