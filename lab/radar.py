"""Weekly source comparison and review-only patches. Run with python3 -m lab.radar."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
from urllib.error import HTTPError

from . import github as gh
from .build import LOCK, ROOT, canonical, read
from .synthesis import digest, normalized_text, observe, patch, synthesize


def assess(row, rev, body, license_body):
    """A revision alone isn't a content change. License or lost evidence blocks it."""
    if digest(license_body) != row['license_sha256']:
        return 'license', None
    text = body.decode('utf-8')
    if digest(body) == row['sha256']:
        if row['anchor'].casefold() not in text.casefold() or len(body) != row['size']:
            return 'pin-mismatch', None
        return 'same', None
    if row['anchor'].casefold() not in text.casefold():
        return 'anchor', None
    if not 0.6 <= len(body) / row['size'] <= 1.7 or '\0' in text:
        return 'size-or-type', None
    if rev == row['commit']:
        return 'integrity', None
    return 'review', dict(row, commit=rev, sha256=digest(body), size=len(body))


def sample(repo, rev, path, data, license_id):
    hits = observe(data)
    lines = normalized_text(data).split('\n')
    passages = {}
    for ident, (a, b) in hits.items():
        normalized = ' '.join(' '.join(lines[a - 1:b]).casefold().split())
        passages[ident] = digest(normalized.encode())
    return dict(repo=repo, commit=rev, path=path, license=license_id, sha256=digest(data),
                url=f'https://github.com/{repo}/blob/{rev}/{path}', hits=hits, passages=passages)


def reason(error):
    return f'HTTP {error.code}' if isinstance(error, HTTPError) else type(error).__name__


ERRORS = (OSError, ValueError, IndexError, KeyError, TypeError)


def scan(rows):
    checks, sources, changes, issues, candidates = [], [], [], [], []
    known = {r['repo'].lower() for r in rows}
    for row in rows:
        repo = row['repo']
        proposal, rev = None, None
        try:
            if not gh.active(repo):
                raise ValueError('archived-or-unavailable')
            rev = gh.head(repo)
            body = gh.raw(repo, rev, row['path'])
            license_body = gh.raw(repo, rev, row['license_path'])
            status, proposal = assess(row, rev, body, license_body)
            if status in ('same', 'review'):
                if not row.get('watch_only'):
                    sources.append(sample(repo, rev, row['path'], body, row['license']))
                elif status == 'review':
                    status, proposal = 'manual', None
                    issues.append(row['name'] + ' / manual')
            else:
                issues.append(row['name'] + ' / ' + status)
        except ERRORS as exc:
            status = reason(exc)
            issues.append(row['name'] + ' / ' + status)
        checks.append(dict(name=row['name'], repo=repo, path=row['path'], old=row['commit'],
                           current=rev, status=status, rule=row['rule']))
        changes.append(proposal or row)

    reasons = Counter()
    for query, topic in gh.SEARCHES:
        try:
            results = gh.discover(query)
        except ERRORS as exc:
            issues.append(query + ' / ' + reason(exc))
            continue
        attempts = 0
        for item in results:
            try:
                repo = gh.require(gh.REPO, item.get('full_name'))
                if repo.lower() in known:
                    reasons['known'] += 1
                    continue
                if not gh.shortlist(item):
                    reasons['metadata'] += 1
                    continue
                if attempts >= 2:
                    reasons['budget'] += 1
                    continue
                attempts += 1
                known.add(repo.lower())
                rev = gh.head(repo)
                path = gh.pick(repo, rev, topic)
                if not path:
                    reasons['no-document'] += 1
                    continue
                data = gh.raw(repo, rev, path)
                doc = sample(repo, rev, path, data, item['license']['spdx_id'])
                candidates.append(doc)
                sources.append(doc)
            except ERRORS as exc:
                reasons[reason(exc)] += 1
    for key, count in reasons.items():
        if key not in ('known', 'metadata', 'budget', 'no-document'):
            issues.append(f'Discovery / {key} × {count}')
    drafts = synthesize(sources)
    supported = {(url.partition('#')[0], d['id']) for d in drafts for _, url in d['evidence']}
    for c in candidates:
        c['corroborated'] = sorted(key for key in c['hits'] if (c['url'], key) in supported)
    candidates.sort(key=lambda r: (-len(r['corroborated']), -len(r['hits']), r['repo']))
    return dict(checked=checks, candidates=candidates, skipped=dict(reasons),
                issues=issues, drafts=drafts, changes=changes)


def render(result):
    lines = ['# Revisión de fuentes', '',
             f"{len(result['checked'])} documentos seguidos · {len(result['candidates'])} candidatos leídos · "
             f"{len(result['drafts'])} propuestas de prueba · {len(result['issues'])} alertas", '',
             '## Decisiones para probar', '',
             'Texto de plantilla local. Cada coincidencia requiere lectura humana, incluso si varias fuentes concuerdan.']
    for d in result['drafts']:
        lines += ['', f"### {d['module']} / {d['id']}", '', d['rule'], '', '**Prueba** · ' + d['test'], '',
                  ' · '.join(f'[{repo}]({url})' for repo, url in d['evidence'])]
    lines += ['', '## Candidatos por señales distintas', '',
              'La licencia raíz es preliminar. Comprueba la licencia del archivo y descarta copias antes de adoptar.', '']
    lines += [f"Exclusiones y errores · {dict(result['skipped'])}", '']
    for c in result['candidates']:
        hits = ', '.join(c['hits']) or 'sin señales'
        hits += f" · {len(c['corroborated'])} con contraste"
        lines.append(f"- [{c['repo']}]({c['url']}) · {c['license']} · {hits}")
    lines += ['', '## Archivos vigilados', '', '| Regla | Fuente | Resultado |', '|---|---|---|']
    for c in result['checked']:
        url = f"https://github.com/{c['repo']}/blob/{c['current'] or c['old']}/{c['path']}"
        lines.append(f"| {c['rule']} | [{c['name']}]({url}) | {c['status']} |")
    if result['issues']:
        lines += ['', '## Revisión incompleta', ''] + ['- ' + s for s in result['issues']]
    return '\n'.join(lines) + '\n'


def write(result, dest):
    dest.mkdir(parents=True, exist_ok=False)
    before = canonical(LOCK)
    after = json.dumps(result['changes'], ensure_ascii=False, indent=2) + '\n'
    if before != after:
        (dest / 'sources.patch').write_text(patch('lab/sources.json', before, after))
    for d in result['drafts']:
        (dest / (d['id'] + '.patch')).write_text(d['patch'])
    (dest / 'review.md').write_text(render(result))
    record = dict(result, utc=datetime.now(timezone.utc).isoformat(),
                  base_sha256=digest(before.encode()))
    (dest / 'report.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
    files = sorted(dest.iterdir())
    (dest / 'SHA256SUMS').write_text(''.join(f'{digest(p.read_bytes())}  {p.name}\n' for p in files))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT / 'out/radar')
    args = parser.parse_args()
    result = scan(read(LOCK))
    write(result, args.out)
    print(render(result).splitlines()[2])
    if result['issues']:
        raise SystemExit('See review.md for incomplete checks.')


if __name__ == '__main__':
    main()
