"""Local, opt-in, symlink-only install for POSIX systems."""
import argparse
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAMES = ('caba-diseno', 'caba-repo')


def links(agent, skill):
    home = Path.home()
    locations = {
        'codex': (ROOT / 'skills', home / '.agents/skills'),
        'claude': (ROOT / 'clients/claude', Path(os.environ.get('CLAUDE_CONFIG_DIR') or home / '.claude').expanduser() / 'skills'),
    }
    for client, (src, dest) in locations.items():
        if agent in ('both', client):
            for name in NAMES:
                if skill in ('both', name):
                    yield src / name, dest / name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--agent', choices=('both', 'codex', 'claude'), default='both')
    parser.add_argument('--skill', choices=('both', *NAMES), default='both')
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
        if not (src / 'SKILL.md').is_file() or not (src / 'references').is_dir():
            raise SystemExit(f'Incomplete checkout: {src}')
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
