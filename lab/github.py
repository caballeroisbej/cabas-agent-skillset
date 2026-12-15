"""Read bounded public GitHub data. No checkouts, redirects or external executables."""
from functools import lru_cache
import json
import os
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import build_opener, HTTPRedirectHandler, Request

REPO = r'[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9_.-]{1,100}'
COMMIT = r'[0-9a-f]{40}'
SAFE_FILE = r'[a-zA-Z0-9_.-]+(?:/[a-zA-Z0-9_.-]+)*'
DOC_LIMIT = 96 * 1024
SEARCHES = (
    ('"design" "agent skills"', 'design|ui|frontend|layout|accessibility'),
    ('"unslop" "skill"', 'unslop|critique|design|frontend'),
    ('"conversion" "skills" "UX"', 'form|checkout|conversion|landing|usability|ux'),
    ('"motion" "skills"', 'motion|animation|video|timeline'),
    ('"research" "agent skills"', 'research|sources|evidence|compare'),
    ('"testing" "agent skills"', 'test|e2e|playwright'),
    ('"github actions" "skills"', 'action|workflow|harden|ci|review'),
)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def require(pattern, value):
    if not isinstance(value, str) or not re.fullmatch(pattern, value) or set(value.split('/')) & {'.', '..'}:
        raise ValueError('invalid GitHub field')
    return value


def fetch(host, path, limit):
    if host not in ('api.github.com', 'raw.githubusercontent.com') or not path.startswith('/'):
        raise ValueError('host or path')
    headers = {'User-Agent': 'cabas-agent-skillset-radar', 'Accept-Encoding': 'identity'}
    if host == 'api.github.com' and os.environ.get('GITHUB_TOKEN'):
        headers['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    req = Request(f'https://{host}{path}', headers=headers)
    for attempt in range(3):
        try:
            with build_opener(NoRedirect()).open(req, timeout=12) as response:
                data = response.read(limit + 1)
                if len(data) > limit:
                    raise ValueError('size limit')
                return data
        except HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise
        except (URLError, TimeoutError):
            if attempt == 2:
                raise
        time.sleep(2 ** attempt)


def api(path):
    return json.loads(fetch('api.github.com', path, 5_000_000))


@lru_cache(maxsize=128)
def raw(repo, rev, path):
    require(REPO, repo)
    require(COMMIT, rev)
    require(SAFE_FILE, path)
    return fetch('raw.githubusercontent.com', f'/{repo}/{rev}/{path}', DOC_LIMIT)


@lru_cache(maxsize=64)
def head(repo):
    require(REPO, repo)
    # Get only the latest revision, never an untrusted commit message in reports.
    items = api(f'/repos/{repo}/commits?per_page=1')
    return require(COMMIT, items[0]['sha'])


def discover(query):
    params = urlencode(dict(q=query + ' fork:false archived:false stars:>=10', sort='updated', per_page=8))
    result = api('/search/repositories?' + params)
    if result.get('incomplete_results'):
        raise ValueError('incomplete search')
    return result['items']


def shortlist(item):
    return (item.get('private') is False and item.get('fork') is False and
            item.get('archived') is False and not item.get('disabled') and
            (item.get('license') or {}).get('spdx_id') in ('MIT', 'Apache-2.0', 'BSD-3-Clause'))


def pick(repo, rev, topic):
    require(REPO, repo)
    require(COMMIT, rev)
    tree = api(f'/repos/{repo}/git/trees/{rev}?recursive=1')
    if tree['truncated']:
        return None
    paths = [e['path'] for e in tree['tree'] if e.get('type') == 'blob'
             and e.get('mode') == '100644' and 0 < e.get('size', 0) <= DOC_LIMIT
             and e['path'].split('/')[-1] == 'SKILL.md'
             and re.fullmatch(SAFE_FILE, e['path'])
             and not set(e['path'].lower().split('/')) &
             {'..', '.', 'vendor', 'node_modules', 'examples', 'fixtures', 'tests'}]
    relevant = [p for p in paths if re.search(topic, p, re.I)]
    return min(relevant or paths, key=lambda p: (p.count('/'), len(p), p), default=None)


@lru_cache(maxsize=32)
def active(repo):
    require(REPO, repo)
    metadata = api(f'/repos/{repo}')
    return (metadata['private'] is False and not metadata['archived'] and
            not metadata['disabled'] and metadata['full_name'].lower() == repo.lower())
