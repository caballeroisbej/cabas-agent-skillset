"""Compile client metadata, source ledger and evidence without accessing the network."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / 'lab/sources.json'
REFS = ('ui', 'motion', 'video', 'repo', 'access', 'test')


def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def canonical(path):
    return path.read_text(encoding='utf-8')


def reference(name, pilot=False):
    root = ROOT / 'skills' / ('caba-diseno' if name in REFS[:3] else 'caba-repo')
    original = ROOT / 'evals/pilot' / (name + '.md')
    path = original if pilot and original.exists() else root / 'references' / (name + '.md')
    return canonical(root / 'SKILL.md'), canonical(path)


def material(pilot=False):
    return sha256(''.join(''.join(reference(r, pilot)) for r in REFS).encode()).hexdigest()


def ledger(rows):
    lines = ['# Fuentes seleccionadas', '',
             'Cada enlace apunta al archivo estudiado o a su licencia en el mismo commit. '
             'Las guías son redacción propia. El [registro](../lab/sources.json) conserva hashes SHA-256 de ambos archivos y el ancla de revisión.',
             '', '| Fuente y versión | Licencia | Regla | Aporte | Límite de adopción |',
             '|---|---|---|---|---|']
    for s in rows:
        prefix = f"https://github.com/{s['repo']}/blob/{s['commit']}/"
        owner = s['repo'].split('/')[0]
        lines.append(f"| [{owner} · {s['name']} {s['commit'][:7]}]({prefix}{s['path']}) "
                     f"| [{s['license']}]({prefix}{s['license_path']}) | {s['rule']} | {s['benefit']} | {s['limit']} |")
    return '\n'.join(lines) + '\n\n[Normas, estudios y alternativas](research.md) · [Cómo revisar cambios](../CONTRIBUTING.md)\n'


def trial_report():
    cases, rubric, runs = (read(f'evals/{x}.json') for x in ('cases', 'rubric', 'trial'))
    arms = 'aebfcd'
    if material(True) != canonical(ROOT / 'evals/pilot.sha256').strip():
        raise ValueError('Pilot inputs changed. Archive the earlier input under evals/pilot.')
    lines = ['# Comparación del piloto', '',
             'Dos ejecuciones sin guía (A, E), dos con guía (B, F) y una por variante abreviada. '
             'C omite el primer párrafo de cada referencia y D omite el segundo. '
             'Se cuenta un criterio si ambos evaluadores lo dan por cumplido.', '',
             '| Criterio | A | E | B | F | C | D |', '|---|---|---|---|---|---|---|']
    totals = [0] * len(arms)
    disagreements = 0
    for key in cases:
        for i in range(len(rubric[key])):
            flags = []
            for pos, arm in enumerate(arms):
                result = runs[arm][key]
                votes = result['votes']
                if len(votes) != 2 or any(not re.fullmatch('[01]' * len(rubric[key]), vote) for vote in votes):
                    raise ValueError(f'Invalid votes for {arm}/{key}')
                disagreements += votes[0][i] != votes[1][i]
                passed = int(all(v[i] == '1' for v in votes))
                flags.append(str(passed))
                totals[pos] += passed
            lines.append(f"| {key}.{i+1} | " + ' | '.join(flags) + ' |')
    lines += ['| **Total** | ' + ' | '.join(map(str, totals)) + ' |', '',
              f'Desacuerdos entre evaluadores en {disagreements} de {sum(map(len, rubric.values())) * len(arms)} decisiones.',
              '', 'Cada fila corresponde a la pregunta numerada más abajo. En video, el primer criterio comprueba el segundo párrafo y el segundo combina ambos. Una diferencia al quitar un párrafo puede deberse al muestreo o al resto de la batería.',
              '', '[Método y segunda prueba](evaluation.md) · [Respuestas y justificaciones](../evals/trial.json)']
    for key, case in cases.items():
        lines.extend(['', '## ' + key, '', case, ''])
        lines.extend(f'{n}. {item}' for n, item in enumerate(rubric[key], 1))
    return '\n'.join(lines) + '\n'


def render():
    for name in ('caba-diseno', 'caba-repo'):
        content = canonical(ROOT / 'skills' / name / 'SKILL.md')
        yield 'clients/claude/' + name + '/SKILL.md', content.replace('---\n', '---\ndisable-model-invocation: true\n', 1)
    yield 'docs/sources.md', ledger(read(LOCK))
    yield 'docs/results.md', trial_report()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    for name, content in render():
        path = ROOT / name
        if args.check:
            if not path.is_file() or canonical(path) != content:
                raise SystemExit('Stale generated file: ' + name)
        else:
            path.write_text(content, encoding='utf-8')
    print(trial_report().split('**Total** | ')[1].splitlines()[0])


if __name__ == '__main__':
    main()
