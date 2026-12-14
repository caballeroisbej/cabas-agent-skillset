"""A small, offline demonstration. Does not touch installed skills."""
from .build import LOCK, REFS, read, reference, trial_report
from .radar import assess, sample
from .synthesis import digest, synthesize


def main():
    print('Caba · carga por tarea (bytes UTF-8)')
    for name in REFS:
        entry, guide = reference(name)
        print(f'  {name:7} {len(entry.encode())} + {len(guide.encode())} = {len((entry+guide).encode())}')
    print('\nPiloto · A E sin guía / B F con guía / C D abreviadas')
    print(trial_report().split('**Total** | ')[1].splitlines()[0])
    print('\nEnsayo local con dos fuentes ficticias')
    old = b'Animations and reduced motion.'
    row = dict(read(LOCK)[0], license_sha256=digest(b'MIT'), sha256=digest(old),
               anchor='motion', size=len(old))
    new = b'Animations and reduced motion. Check both.'
    rev = '1' * 40
    for body, license_body in ((old, b'MIT'), (new, b'MIT'), (new, b'Changed')):
        print(' ', assess(row, rev, body, license_body)[0])
    draft = synthesize([sample(repo, rev, 'SKILL.md', body, 'MIT') for repo, body in
                        [('one/sample', new), ('two/sample', b'Reduced motion during transitions.')]])[0]
    print('\nCambio para revisar ·', draft['rule'])
    print('Prueba ·', draft['test'])
    print('Ningún cambio aplicado.')


if __name__ == '__main__':
    main()
