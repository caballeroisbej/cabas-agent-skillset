import re
import unittest

from lab.build import ROOT, REFS, LOCK, material, read, reference, render
from lab.github import COMMIT, REPO, SAFE_FILE, require
from lab.trial import prompts


class Quality(unittest.TestCase):
    def test_context_and_routes(self):
        for name in REFS:
            entry, guide = reference(name)
            self.assertLessEqual(len(entry.encode()), 750)
            self.assertLessEqual(len(guide.encode()), 1100)
            self.assertIn(f'(references/{name}.md)', entry)
            self.assertEqual(len(guide.strip().split('\n\n')), 3)
            self.assertNotRegex(entry + guide, r'https?://|\b(?:npx|curl|wget)\b')
        self.assertEqual(len(list((ROOT / 'skills').glob('*/SKILL.md'))), 2)

    def test_lock(self):
        seen = set()
        for row in read(LOCK):
            require(REPO, row['repo'])
            require(COMMIT, row['commit'])
            for prop in ['path', 'license_path']:
                require(SAFE_FILE, row[prop])
            for prop in ['sha256', 'license_sha256']:
                require('[0-9a-f]{64}', row[prop])
            self.assertIn(row['license'], ('Apache-2.0', 'MIT'))
            self.assertTrue(row['benefit'] and row['limit'] and row['anchor'])
            self.assertNotIn(row['sha256'], seen)
            seen.add(row['sha256'])
            self.assertIn(row['rule'].split('.')[0], REFS)

    def test_archived_and_current_measurements(self):
        current = read('evals/followup.json')
        self.assertEqual(current['inputs_sha256'], material(),
                         'Re-evaluate changed instructions before updating the evidence')
        for run in current['runs'].values():
            self.assertEqual(set(run), set(current['cases']))
            for case, observation in run.items():
                self.assertRegex(observation['votes'], r'^[01]{2}$')
                self.assertTrue(observation['answer'] and observation['note'])
        for case in current['cases']:
            prior = current['runs']['pilot'][case]['votes']
            revision = current['runs']['revision'][case]['votes']
            for old, new in zip(prior, revision):
                self.assertGreaterEqual(new, old, f'Review observed regression in {case}')
        self.assertNotEqual(material(True), material())
        self.assertTrue(all(not i['guide'] for i in prompts('none').values()))
        for ref in REFS:
            paragraphs = reference(ref, True)[1].strip().split('\n\n')
            for n in [1, 2]:
                body = prompts(f'omit-{n}')[ref]['guide']
                self.assertNotIn(paragraphs[n], body)
                self.assertIn(paragraphs[3-n], body)

    def test_documentation_and_regeneration(self):
        for name, expected in render():
            self.assertEqual((ROOT / name).read_text(), expected)
        for path in [*ROOT.glob('*.md'), *ROOT.glob('docs/*.md'), *ROOT.glob('skills/*/SKILL.md')]:
            for url in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                target = url.split('#')[0]
                if target and not target.startswith('https://'):
                    self.assertTrue((path.parent / target).exists(), (path.name, target))
