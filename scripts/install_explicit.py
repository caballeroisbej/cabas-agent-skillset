#!/usr/bin/env python3
"""Install one explicit skill, preserving unrelated global settings."""
from pathlib import Path
import argparse
import datetime
import json
import os
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'skills' / 'skillset-desarrollo'
CLAUDE_SOURCE = ROOT / 'skills' / 'skillset-claude'
USER_HOME = Path.home()
CODEX = Path(os.environ.get('CODEX_HOME', str(USER_HOME / '.codex'))).expanduser()
CLAUDE = USER_HOME / '.claude'
START = '<!-- agent-basic-skillset:start -->'
END = '<!-- agent-basic-skillset:end -->'


def remove_legacy_block(path):
    if not path.is_file(): return
    s = path.read_text()
    if START not in s: return
    if s.count(START) != 1 or s.count(END) != 1 or s.index(START) > s.index(END):
        raise SystemExit(f'Marcadores ambiguos en {path}; no se modificó.')
    a = s.index(START); b = s.index(END, a) + len(END)
    path.write_text(s[:a] + s[b:].lstrip('\n'))


def clean_claude():
    path = CLAUDE / 'settings.json'
    if not path.is_file(): return
    data = json.loads(path.read_text()); changed = False
    hooks = data.get('hooks', {})
    if isinstance(hooks.get('UserPromptSubmit'), list):
        groups = []
        for group in hooks['UserPromptSubmit']:
            if not isinstance(group, dict) or not isinstance(group.get('hooks'), list):
                groups.append(group); continue
            kept = [h for h in group['hooks'] if not (isinstance(h, dict) and 'agent-basic-skillset' in str(h.get('command', '')))]
            if len(kept) != len(group['hooks']): changed = True
            if kept: groups.append({**group, 'hooks': kept})
        if groups: hooks['UserPromptSubmit'] = groups
        else: hooks.pop('UserPromptSubmit', None)
        if not hooks: data.pop('hooks', None)
    if changed: path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def install(dest, backups, source):
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / 'skillset-desarrollo'
    if target.is_symlink() and target.resolve() == source.resolve():
        print(f'Ya conectado: {target}'); return
    if target.exists() or target.is_symlink():
        backups.mkdir(parents=True, exist_ok=True)
        stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
        backup = backups / ('skillset-desarrollo-' + stamp)
        shutil.move(str(target), str(backup))
        print(f'Versión anterior preservada en {backup}')
    target.symlink_to(source, target_is_directory=True)
    print(f'Conectado: {target} → {source}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--agents', choices=['codex', 'claude-code', 'both'], default='both')
    parser.add_argument('--list', action='store_true')
    args = parser.parse_args()
    if args.list:
        print('Skill explícita: skillset-desarrollo; referencias locales: frontend-design, GSAP y motion-design.')
        return
    if args.agents in ('both', 'codex'):
        remove_legacy_block(CODEX / 'AGENTS.md')
        install(CODEX / 'skills', CODEX / 'skillset-backups', SOURCE)
    if args.agents in ('both', 'claude-code'):
        remove_legacy_block(CLAUDE / 'CLAUDE.md')
        clean_claude()
        install(CLAUDE / 'skills', CLAUDE / 'skillset-backups', CLAUDE_SOURCE)
    print('Sin router ni hook del pack. Reinicia el agente para actualizar el catálogo.')

if __name__ == '__main__': main()
