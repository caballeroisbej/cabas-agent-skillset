"""Local, opt-in, symlink-only install for POSIX systems."""
import argparse
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
NAMES = ('caba-diseno', 'caba-repo', 'caba-investiga')


def links(agent, skill):
    home = Path.home()
    locations = {
        'codex': (ROOT / 'skills', home / '.agents/skills'),
        'claude': (ROOT / 'clients/claude', Path(os.environ.get('CLAUDE_CONFIG_DIR') or home / '.claude').expanduser() / 'skills'),
    }
    for client, (src, dest) in locations.items():
        if agent in ('both', client):
            for name in NAMES:
                if skill in ('all', name) or (skill == 'both' and name != 'caba-investiga'):
                    yield src / name, dest / name


def validate(src):
    root = ROOT / 'skills' / src.name
    entry = src / 'SKILL.md'
    if not entry.is_file() or not (root / 'references').is_dir():
        raise SystemExit(f'Incomplete checkout: {src}')
    text = entry.read_text(encoding='utf-8')
    if src == root:
        config = src / 'agents/openai.yaml'
        if not config.is_file() or not re.search(
                r'(?m)^policy:\n  allow_implicit_invocation: false\n?\Z', config.read_text()):
            raise SystemExit(f'Missing explicit activation policy: {src}')
    else:
        canonical = (root / 'SKILL.md').read_text(encoding='utf-8')
        if text != canonical.replace('---\n', '---\ndisable-model-invocation: true\n', 1):
            raise SystemExit(f'Stale Claude entry: {src}')
    if not text.startswith('---\n') or f'\nname: {src.name}\n' not in text:
        raise SystemExit(f'Invalid entry: {src}')
    for target in re.findall(r'\]\((references/[^)]+)\)', text):
        if not (src / target).is_file() or (src / target).resolve() != root / target:
            raise SystemExit(f'Missing or unexpected reference: {target}')
    if src.name == 'caba-diseno':
        script = 'scripts/gusto.py'
        if not (src / script).is_file() or (src / script).resolve() != root / script:
            raise SystemExit(f'Missing or unexpected preference tool: {src}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--agent', choices=('both', 'codex', 'claude'), default='both')
    parser.add_argument('--skill', choices=('all', 'both', *NAMES), default='both',
                        help='all includes research, both keeps the original design/repo pair')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--list', action='store_true')
    mode.add_argument('--remove', action='store_true')
    args = parser.parse_args()
    pairs = list(links(args.agent, args.skill))
    pending = []
    for src, dest in pairs:
        if args.list:
            print(f'{dest} → {src}')
            continue
        owned = dest.is_symlink() and dest.resolve() == src
        if args.remove:
            if owned:
                dest.unlink()
                print(f'− {dest}')
            continue
        validate(src)
        if src.parent == ROOT / 'skills':
            legacy = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex').expanduser() / 'skills' / src.name
            if os.path.lexists(legacy) and legacy.parent.resolve() != dest.parent.resolve():
                raise SystemExit(f'Existing Codex entry: {legacy}')
        if not owned:
            if os.path.lexists(dest):
                raise SystemExit(f'Entry already exists: {dest}')
            pending.append((src, dest))
    if len({dest.parent.resolve() / dest.name for _, dest in pairs}) != len(pairs):
        raise SystemExit('Agent destinations overlap')
    created = []
    try:
        for src, dest in pending:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.symlink_to(src, target_is_directory=True)
            created.append((src, dest))
            print(f'+ {dest}')
    except OSError:
        for src, dest in reversed(created):
            if dest.is_symlink() and dest.resolve() == src:
                dest.unlink()
        raise


if __name__ == '__main__':
    main()
