"""A small, offline demonstration. Does not touch installed skills."""
from .build import LOCK, REFS, design_report, read, reference, transfer_report, trial_report
from .radar import assess, sample
from .synthesis import digest, synthesize


def main():
    print('Caba · carga por tarea (bytes UTF-8)')
    for name in REFS:
        entry, guide = reference(name)
        print(f'  {name:7} {len(entry.encode())} + {len(guide.encode())} = {len((entry+guide).encode())}')
    entry, ui = reference('ui')
    art = reference('arte')[1]
    direction = reference('direccion')[1]
    print('  Dirección inicial (entrada, dirección y arte)', len((entry + direction + art).encode()))
    shopping = reference('controles')[1] + reference('compra')[1]
    print('  Con compra y controles', len((entry + direction + art + shopping).encode()))
    print('  Perfil opcional hasta 1400 bytes JSON, sin incluir el salto de línea')
    print('  Transferencia · sin guía / v1 / revisión', transfer_report().split('** | ')[1].splitlines()[0])
    print('  Diseño · decisiones previstas v1.1 / v1.2', design_report().split('** | ')[1].splitlines()[0])
    print('  Revisión visual · decisiones v1.2 / v1.3', design_report(refinement=True).split('** | ')[1].splitlines()[0])
    field = read('evals/field.json')
    print('  Cotización · registro de recorridos web, sin medir ventas ni preferencia')
    for engine, run in field['browsers'].items():
        print(f"    {engine} {run['version']} · {run['standalone']} directos y {run['comparison']} en el comparador")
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
