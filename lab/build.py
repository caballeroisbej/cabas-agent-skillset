"""Compile client metadata, source ledger and evidence without accessing the network."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / 'lab/sources.json'
LEGACY = ('ui', 'motion', 'video', 'repo', 'access', 'test')
ROUTES = {
    'caba-diseno': ('ui', 'arte', 'direccion', 'controles', 'motion', 'video', 'mapa', 'gusto', 'compra'),
    'caba-repo': ('repo', 'cambio', 'access', 'test'),
    'caba-investiga': ('evidencia',),
}
OWNERS = {ref: skill for skill, refs in ROUTES.items() for ref in refs}
REFS = tuple(OWNERS)


def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def canonical(path):
    return path.read_text(encoding='utf-8')


REVISION = ('ui', 'arte', 'motion', 'video', 'mapa', 'gusto', 'repo', 'cambio', 'access', 'test', 'evidencia')


def reference(name, pilot=False, *, v1=False, revision=False, field=False, design12=False):
    skill = OWNERS[name]
    if pilot or v1:
        if name not in LEGACY:
            raise ValueError('No archived guide for ' + name)
        old = ROOT / 'evals/v1'
        original = ROOT / 'evals/pilot' / (name + '.md')
        path = original if pilot and original.exists() else old / (name + '.md')
        return canonical(old / (skill + '.md')), canonical(path)
    root = ROOT / 'skills' / skill
    entry = root / 'SKILL.md'
    guide = root / 'references' / (name + '.md')
    # Only the files that have diverged need a frozen copy. The digests cover the rest.
    if (field or revision) and skill == 'caba-diseno':
        snapshot = ROOT / 'evals/field-v11'
        entry = snapshot / (skill + '.md')
        if (snapshot / guide.name).is_file():
            guide = snapshot / guide.name
    if revision and skill == 'caba-diseno':
        entry = ROOT / 'evals/revision/caba-diseno.md'
    if design12 and skill == 'caba-diseno':
        snapshot = ROOT / 'evals/design-v12'
        entry = snapshot / (skill + '.md')
        if (snapshot / guide.name).is_file():
            guide = snapshot / guide.name
    return canonical(entry), canonical(guide)


def material(pilot=False, *, v1=False, revision=False, field=False, design12=False):
    names = LEGACY if pilot or v1 else REVISION if revision else REFS
    parts = (reference(r, pilot, v1=v1, revision=revision, field=field, design12=design12) for r in names)
    return sha256(''.join(text for pair in parts for text in pair).encode()).hexdigest()


def ledger(rows):
    lines = ['# Fuentes seleccionadas', '',
             'Cada enlace apunta al archivo estudiado o a su licencia en el mismo commit. '
             'Las guías son redacción propia. El [registro](../lab/sources.json) conserva hashes SHA-256 de ambos archivos y el ancla de revisión.',
             '', '| Fuente y versión | Licencia | Regla | Aporte | Límite de adopción |',
             '|---|---|---|---|---|']
    for s in rows:
        prefix = f"https://github.com/{s['repo']}/blob/{s['commit']}/"
        owner = s['repo'].split('/')[0]
        flag = ' · solo vigilancia' if s.get('watch_only') else ''
        lines.append(f"| [{owner} · {s['name']} {s['commit'][:7]}]({prefix}{s['path']}) "
                     f"| [{s['license']}]({prefix}{s['license_path']}){flag} | {s['rule']} | {s['benefit']} | {s['limit']} |")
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


def transfer_report():
    cases = read('evals/transfer.json')
    record = read('evals/transfer-results.json')
    arms = ('none', 'v1', 'current')
    runs = record['runs']
    if (not cases or record['inputs_sha256'] != material(revision=True)
            or record['cases_sha256'] != sha256((ROOT / 'evals/transfer.json').read_bytes()).hexdigest()):
        raise ValueError('Guides or cases changed. Run a new transfer study.')
    if set(runs) != set(arms) or any(set(runs[a]) != set(cases) for a in arms):
        raise ValueError('Missing responses')
    lines = ['# Evaluación de la revisión', '', 'Prueba anterior a la incorporación de dirección de arte y compra. [Evaluación posterior](direccion.md).', '', 'Once casos de transferencia, una sesión independiente por condición. '
             'En cada celda, un dígito por criterio en el orden de la [rúbrica](../evals/transfer.json). '
             'El 1 exige acuerdo de dos evaluadores sobre ambos componentes de cada criterio compuesto.', '',
             '| Caso | Sin guía | v1 | Revisión |', '|---|---:|---:|---:|']
    totals = [0] * len(arms)
    disagreements = 0
    for key, case in cases.items():
        width = len(case['checks'])
        scores = []
        for index, arm in enumerate(arms):
            item = runs[arm][key]
            judges = item['judges']
            if (not item['answer'].strip() or len(judges) != 2 or not width
                    or not all(re.fullmatch('[01]' * width, j['votes']) and j['note'] for j in judges)):
                raise ValueError('Missing evidence in ' + key)
            a, b = (j['votes'] for j in judges)
            bits = ''.join('1' if x == y == '1' else '0' for x, y in zip(a, b))
            disagreements += sum(x != y for x, y in zip(a, b))
            scores.append(bits)
            totals[index] += bits.count('1')
        lines.append(f'| {key} | ' + ' | '.join(scores) + ' |')
    n = sum(len(case['checks']) for case in cases.values())
    lines += [f'| **Total sobre {n}** | ' + ' | '.join(map(str, totals)) + ' |', '',
              f'Desacuerdos en {disagreements} de {n * len(arms)} puntuaciones. '
              '[Respuestas y dictámenes](../evals/transfer-results.json) · [Método y limitaciones](ensayos.md)']
    return '\n'.join(lines) + '\n'


def design_report(*, refinement=False):
    """Recompute paired decisions. Keep browser observations and planned behaviour separate."""
    prefix = 'refinement' if refinement else 'design'
    study = read(f'evals/{prefix}-results.json')
    tasks = read(f'evals/{prefix}-flow.json')
    checks = read(f'evals/{prefix}-rubric.json')
    arms = ('v12' if refinement else 'v11', 'current')
    baseline = material(design12=True) if refinement else material(field=True)
    key = 'v12_sha256' if refinement else 'field_sha256'
    if (study['inputs_sha256'] != material(design12=not refinement) or study[key] != baseline
            or study['tasks_sha256'] != sha256((ROOT / f'evals/{prefix}-flow.json').read_bytes()).hexdigest()
            or study['checks_sha256'] != sha256((ROOT / f'evals/{prefix}-rubric.json').read_bytes()).hexdigest()):
        raise ValueError('Repeat the design flow study for changed instructions or cases.')
    if (not tasks or set(tasks) != set(checks) or set(arms) != set(study['runs'])
            or any(set(study['runs'][a]) != set(tasks) for a in arms)):
        raise ValueError('Unmatched design tasks')
    if refinement:
        title = '# Revisión de señales visuales'
        method = 'Dos sesiones nuevas, una por versión. [Método y límites](criterio.md)'
        versions = '| Caso | v1.2 | v1.3 |'
    else:
        title = '# Decisiones antes del primer diseño'
        method = ('Las respuestas describen qué haría el agente. No miden el diseño entregado ni ventas. '
                  '[Método y límites](exploracion.md)')
        versions = '| Caso | v1.1 | v1.2 |'
    lines = [title, '',
             f'{method} · [Casos](../evals/{prefix}-flow.json) · [Criterios](../evals/{prefix}-rubric.json) · '
             f'[Respuestas y votos](../evals/{prefix}-results.json)', '',
             'Cada dígito representa un criterio, en orden. Solo se acredita si ambos revisores lo confirman.', '',
             versions, '|---|---:|---:|']
    totals = [0, 0]
    for key in tasks:
        width = len(checks[key])
        row = [key]
        for i, arm in enumerate(arms):
            item = study['runs'][arm][key]
            judges = item['judges']
            if (not width or not 1 <= len(item['answer'].split()) <= 65 or len(judges) != 2
                    or not all(re.fullmatch('[01]' * width, j['votes']) and j['note'].strip() for j in judges)):
                raise ValueError('Invalid design trial evidence for ' + key)
            votes = ''.join('1' if x == y == '1' else '0' for x, y in zip(*(j['votes'] for j in judges)))
            totals[i] += votes.count('1')
            row.append(votes)
        lines.append('| ' + ' | '.join(row) + ' |')
    n = sum(map(len, checks.values()))
    lines.append(f'| **Total sobre {n}** | {totals[0]} | {totals[1]} |')
    return '\n'.join(lines) + '\n'


def render():
    for name in ROUTES:
        content = canonical(ROOT / 'skills' / name / 'SKILL.md')
        yield 'clients/claude/' + name + '/SKILL.md', content.replace('---\n', '---\ndisable-model-invocation: true\n', 1)
    yield 'docs/sources.md', ledger(read(LOCK))
    yield 'docs/results.md', trial_report()
    yield 'docs/transfer.md', transfer_report()
    yield 'docs/design-flow.md', design_report()
    yield 'docs/refinement.md', design_report(refinement=True)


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
