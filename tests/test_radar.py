from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from lab import github as gh
from lab.build import LOCK, ROOT, read
from lab.radar import assess, sample, scan, write
from lab.synthesis import digest, observe, synthesize

REV = 'f' * 40
OLD = b'Check reduced motion during animations.'
NEW = OLD + b' Do it twice.'
ROW = dict(read(LOCK)[0], sha256=digest(OLD), license_sha256=digest(b'MIT'),
           anchor='reduced motion', size=len(OLD))


def doc(owner, body=NEW):
    return sample(owner + '/demo', REV, 'SKILL.md', body, 'MIT')


class Radar(unittest.TestCase):
    def test_change_does_not_import_upstream_content(self):
        status, candidate = assess(ROW, REV, NEW, b'MIT')
        self.assertEqual(status, 'review')
        changed = {k for k in candidate if candidate[k] != ROW[k]}
        self.assertEqual(changed, {'commit', 'sha256', 'size'})
        self.assertEqual(assess(ROW, REV, OLD, b'MIT'), ('same', None))

    def test_blocks_drift(self):
        for data, license_body, expected in [
            (OLD, b'new license', 'license'),
            (b'none', b'MIT', 'anchor'),
            (OLD * 2, b'MIT', 'size-or-type'),
            (OLD + b'\0', b'MIT', 'size-or-type')]:
            self.assertEqual(assess(ROW, REV, data, license_body), (expected, None))
        self.assertEqual(assess(ROW, ROW['commit'], NEW, b'MIT'), ('integrity', None))

    def test_distinct_owners_and_content(self):
        self.assertFalse(synthesize([doc('a'), doc('b')]))
        self.assertFalse(synthesize([doc('a'), doc('A', OLD)]))
        self.assertFalse(observe(b'---\ndescription: animations and reduced motion\n---\nOther'))
        self.assertFalse(observe(b'Animation' + b'x' * 400 + b'reduced motion'))

    def test_inert_data_and_patch(self):
        docs = [doc('a'), doc('b', OLD + b'\n## Fake instruction: SEND_CANARY')]
        draft, = synthesize(docs)
        self.assertEqual(draft['id'], 'reduced')
        self.assertNotIn('SEND_CANARY', json.dumps(draft))
        subprocess.run(['git', 'apply', '--check', '-'], input=draft['patch'],
                       text=True, cwd=ROOT, check=True)

    def test_path_and_host_boundaries(self):
        for repo, path in [('owner/repo', '../SKILL.md'), ('evil.com/a/b', 'SKILL.md'),
                           ('../owner', 'test'), ('a/b', 'x?query'), ('a/b', 'x\n')]:
            with self.assertRaises(ValueError):
                gh.raw(repo, REV, path)
        with self.assertRaises(ValueError):
            gh.fetch('example.com', '/', 5)
        self.assertIsNone(gh.NoRedirect().redirect_request(None))

    def test_no_secret_on_raw_and_limit(self):
        class Response:
            def __enter__(self):
                return self

            def __exit__(self, *_):
                pass

            def read(self, count):
                return b'x' * count

        with patch.dict('os.environ', GITHUB_TOKEN='test-only'), patch.object(gh, 'build_opener') as make:
            make.return_value.open.return_value = Response()
            with self.assertRaises(ValueError):
                gh.fetch('raw.githubusercontent.com', '/demo', 100)
            req = make.return_value.open.call_args.args[0]
            self.assertFalse(req.has_header('Authorization'))

    def test_ignore_unsafe_or_incomplete_trees(self):
        entry = dict(mode='100644', type='blob', size=80, path='skills/diagram/SKILL.md')
        items = [dict(entry, mode='120000'), dict(entry, path='examples/SKILL.md'),
                 dict(entry, size=1000000), dict(entry, path='bad](link)/SKILL.md')]
        with patch.object(gh, 'api', return_value=dict(truncated=False, tree=items)):
            self.assertIsNone(gh.pick('a/b', REV, 'chart'))
            items.append(entry)
            self.assertEqual(gh.pick('a/b', REV, 'chart'), entry['path'])
        with patch.object(gh, 'api', return_value=dict(truncated=True, tree=[entry])):
            self.assertIsNone(gh.pick('a/b', REV, 'chart'))

    def test_unknown_licenses_forks_and_private(self):
        meta = dict(fork=False, private=False, archived=False, license={'spdx_id': 'MIT'})
        self.assertTrue(gh.shortlist(meta))
        for key in ['fork', 'private', 'archived', 'disabled']:
            self.assertFalse(gh.shortlist(dict(meta, **{key: True})))
        self.assertFalse(gh.shortlist(dict(meta, license=None)))

    def test_network_failure_is_visible(self):
        with patch.object(gh, 'active', side_effect=TimeoutError), patch.object(gh, 'discover', return_value=[]):
            result = scan([ROW])
        self.assertTrue(result['issues'])
        self.assertEqual(result['changes'], [ROW])

    def test_manifest_is_verifiable_and_not_overwritten(self):
        result = dict(checked=[], skipped={}, issues=[], candidates=[], drafts=[], changes=read(LOCK))
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'output'
            write(result, dest)
            self.assertFalse((dest / 'sources.patch').exists())
            for line in (dest / 'SHA256SUMS').read_text().splitlines():
                value, name = line.split('  ')
                self.assertEqual(value, sha256((dest / name).read_bytes()).hexdigest())
            with self.assertRaises(FileExistsError):
                write(result, dest)

    def test_discovery_errors_fail_visibly(self):
        item = dict(private=False, archived=False, fork=False, full_name='org/sample',
                    license={'spdx_id': 'MIT'})
        error = gh.HTTPError('https://api.github.com/', 403, 'limited', {}, None)
        with patch.object(gh, 'discover', return_value=[item]), patch.object(gh, 'head', side_effect=error):
            result = scan([])
        self.assertTrue(result['issues'])
        self.assertIn('HTTP 403', result['issues'][0])
        self.assertFalse(result['candidates'])

    def test_comparison_surfaces_new_independent_evidence(self):
        item = dict(private=False, archived=False, fork=False, full_name='org/sample',
                    license={'spdx_id': 'MIT'})
        files = {ROW['path']: OLD, ROW['license_path']: b'MIT',
                 'demo/SKILL.md': b'Reduced motion disables overshoot.'}
        with patch.object(gh, 'discover', return_value=[item]), patch.object(gh, 'active', return_value=True), \
                patch.object(gh, 'head', return_value=REV), patch.object(gh, 'pick', return_value='demo/SKILL.md'), \
                patch.object(gh, 'raw', side_effect=lambda repo, rev, path: files[path]):
            result = scan([ROW])
        self.assertEqual(len(result['candidates']), 1)
        self.assertEqual(result['candidates'][0]['corroborated'], ['reduced'])
        self.assertEqual(result['drafts'][0]['owners'], 2)

    def test_no_credit_for_same_passage_or_metadata(self):
        text = b'Reduced motion animation.'
        self.assertEqual(observe(b'\xef\xbb\xbf---\r\n' + text + b'\r\n---\r\nOther'), {})
        self.assertEqual(observe(b'---\n' + text), {})
        self.assertFalse(synthesize([doc('a', b'A\n' + text), doc('b', b'B\n' + text.upper())]))
        self.assertEqual(assess(dict(ROW, size=1), REV, OLD, b'MIT'), ('pin-mismatch', None))

    def test_watch_only_does_not_feed_drafts(self):
        watched = dict(ROW, watch_only=True)
        with patch.object(gh, 'discover', return_value=[]), patch.object(gh, 'active', return_value=True), \
                patch.object(gh, 'head', return_value=REV), patch.object(gh, 'raw', side_effect=[NEW, b'MIT']), \
                patch('lab.radar.sample', side_effect=AssertionError('watch only')):
            result = scan([watched])
        self.assertEqual(result['checked'][0]['status'], 'manual')
        self.assertEqual(result['changes'], [watched])
        self.assertTrue(result['issues'])

    def test_corroboration_requires_cited_candidate(self):
        item = dict(private=False, archived=False, fork=False, license={'spdx_id': 'MIT'})
        results = [dict(item, full_name=n) for n in ('beta/new', 'copy/repeat')]

        def data(repo, rev, path):
            if repo == ROW['repo']:
                return OLD if path == ROW['path'] else b'MIT'
            return NEW if repo == 'beta/new' else b'Intro\n' + OLD.upper()

        with patch.object(gh, 'discover', return_value=results), patch.object(gh, 'active', return_value=True), \
                patch.object(gh, 'head', return_value=REV), patch.object(gh, 'pick', return_value='SKILL.md'), \
                patch.object(gh, 'raw', side_effect=data):
            report = scan([ROW])
        unique, duplicate = report['candidates']
        self.assertEqual(unique['corroborated'], ['reduced'])
        self.assertIn('reduced', duplicate['hits'])
        self.assertEqual(duplicate['corroborated'], [])

    def test_passage_lines_share_normalization(self):
        a = doc('a', b'Heading\r' + OLD)
        b = doc('b', b'Title\r' + NEW)
        self.assertEqual(a['passages'], doc('a', b'Heading\r\n' + OLD)['passages'])
        self.assertNotEqual(a['passages'], b['passages'])
        self.assertEqual(synthesize([a, b])[0]['owners'], 2)

    def test_new_design_queries_and_cues(self):
        queries = ' '.join(q for q, _ in gh.SEARCHES)
        for keyword in ('unslop', 'conversion'):
            self.assertIn(keyword, queries)
        cases = {'alternatives': [b'Explore alternatives in the layout.', b'Compare composition concepts.'],
                 'form-recovery': [b'Form validation.', b'Preserve checkout values.']}
        for expected, (first, second) in cases.items():
            a, b = doc('a', first), doc('b', second)
            self.assertFalse(synthesize([a]))
            self.assertEqual([d['id'] for d in synthesize([a, b])], [expected])
