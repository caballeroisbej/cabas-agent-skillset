import re
import unittest

from lab.build import ROOT, LEGACY, REFS, ROUTES, LOCK, material, read, reference, render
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
        self.assertEqual(len(list((ROOT / 'skills').glob('*/SKILL.md'))), len(ROUTES))

    def test_lock(self):
        seen = set()
        for row in read(LOCK):
            require(REPO, row['repo'])
            require(COMMIT, row['commit'])
            for prop in ['path', 'license_path']:
                require(SAFE_FILE, row[prop])
            for prop in ['sha256', 'license_sha256']:
                require('[0-9a-f]{64}', row[prop])
            self.assertIn(row['license'], ('Apache-2.0', 'MIT', 'CC-BY-4.0'))
            self.assertTrue(row['benefit'] and row['limit'] and row['anchor'])
            self.assertNotIn(row['sha256'], seen)
            seen.add(row['sha256'])
            self.assertIn(row['rule'].split('.')[0], REFS)

    def test_archived_and_current_measurements(self):
        current = read('evals/followup.json')
        self.assertEqual(current['inputs_sha256'], material(v1=True),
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
        for ref in LEGACY:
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

    def test_new_trials_and_negative_controls(self):
        from hashlib import sha256
        from unittest.mock import patch
        from lab.build import transfer_report
        from lab.transfer import prompts as matched
        cases, runs = read('evals/transfer.json'), read('evals/transfer-results.json')['runs']
        self.assertTrue(all(not v['guide'] for v in matched('none').values()))
        for condition, run in runs.items():
            request = matched('revision' if condition == 'current' else condition)
            if condition == 'current':
                for name, case in cases.items():
                    entry, guide = reference(case['ref'], revision=True)
                    expected = entry if name == 'literal' else entry + '\n' + guide
                    self.assertEqual(request[name]['guide'], expected)
            self.assertEqual(set(request), set(cases))
            for key, item in run.items():
                self.assertEqual(request[key]['task'], cases[key]['task'])
                self.assertLessEqual(len(item['answer'].split()), 85)
                self.assertEqual(len(item['judges']), 2)
                if condition == 'current':
                    for i in range(len(cases[key]['checks'])):
                        passed = lambda a: all(j['votes'][i] == '1' for j in runs[a][key]['judges'])
                        self.assertFalse(passed('v1') and not passed('current'), key)
        with patch('lab.build.material', return_value='changed'), self.assertRaises(ValueError):
            transfer_report()
        study = read('evals/research-results.json')
        self.assertEqual(study['guide_sha256'], sha256('\n'.join(reference('evidencia')).encode()).hexdigest())
        self.assertEqual(study['input_sha256'], sha256((ROOT / 'evals/research.json').read_bytes()).hexdigest())
        for run in study['answers'].values():
            for name, row in read('evals/research.json').items():
                self.assertTrue(run[name]['answer'])
                self.assertRegex(run[name]['votes'], '^[01]{%d}$' % len(row['checks']))

    def test_route_budget_and_attribution(self):
        from lab.synthesis import IDEAS
        entry, ui = reference('ui')
        self.assertLessEqual(len((entry + ui + reference('arte')[1]).encode()), 2700)
        self.assertEqual(set(REFS), {r['rule'].split('.')[0] for r in read(LOCK)})
        self.assertEqual(set(REFS), {row[0] for row in IDEAS.values()})
        for row in read(LOCK):
            if row['license'] == 'CC-BY-4.0':
                self.assertTrue(row.get('watch_only'))
            self.assertLessEqual(row['size'], 96 * 1024)
        for skill, refs in ROUTES.items():
            current = ROOT / 'skills' / skill
            self.assertEqual({p.stem for p in (current / 'references').glob('*.md')}, set(refs))

    def test_field_study_matches_archived_material(self):
        study = read('evals/field.json')
        self.assertEqual(study['inputs_sha256'], material(field=True),
                         'Repeat the relevant trials before changing the measured guide')
        self.assertEqual(study['revision_sha256'], material(revision=True))
        self.assertNotEqual(study['revision_sha256'], study['inputs_sha256'])
        self.assertEqual(study['conditions'], ['none', 'revision', 'current'])
        self.assertEqual(len(set(study['shared_images_sha256'])), 2)
        self.assertEqual(len(set(study['source_html_sha256'])), 3)
        for key in [study['shared_prompt_sha256'], *study['shared_images_sha256'], *study['source_html_sha256']]:
            self.assertRegex(key, r'^[a-f0-9]{64}$')
        self.assertEqual(set(study['browsers']), {'webkit', 'chromium'})
        for engine in study['browsers'].values():
            self.assertEqual(engine['standalone'], 9)
            self.assertEqual(engine['comparison'], 9)
            self.assertEqual(engine['axe_scans'], 18)
            self.assertEqual(engine['axe_violations'], 0)
            self.assertEqual(engine['review_button_visible']['390x844'], 3)
        self.assertTrue(study['observations'])

    def test_design_decisions_and_counterexamples(self):
        from lab.build import design_report
        cases, runs = read('evals/design-rubric.json'), read('evals/design-results.json')['runs']
        self.assertIn('**Total sobre 15** | 10 | 14 |', design_report())
        self.assertEqual(set(cases), {'empresa', 'carpeta', 'sin-fotos', 'bloqueado',
                                      'aprobada', 'delegada', 'venta', 'literal'})
        for key, checks in cases.items():
            for index in range(len(checks)):
                def passed(arm):
                    return all(j['votes'][index] == '1' for j in runs[arm][key]['judges'])
                self.assertFalse(passed('v11') and not passed('current'), (key, index))
        entry, art = reference('arte')
        self.assertIn('ImageGen', art)
        self.assertIn('Drive', reference('direccion')[1])
        self.assertLessEqual(len((entry + art + reference('direccion')[1]).encode()), 2800)
        self.assertEqual(reference('arte', revision=True)[1], reference('arte', field=True)[1])
        self.assertNotEqual(reference('arte', field=True)[1], art)

    def test_refinement_preserves_choices_and_compares_equivalent_cases(self):
        from lab.build import design_report
        from unittest.mock import patch
        cases = read('evals/refinement-flow.json')
        rubric = read('evals/refinement-rubric.json')
        runs = read('evals/refinement-results.json')['runs']
        for key, task in read('evals/design-flow.json').items():
            self.assertEqual(cases[key], task)
            self.assertEqual(rubric[key], read('evals/design-rubric.json')[key])
        self.assertEqual(set(cases) - set(read('evals/design-flow.json')), {'libreria', 'museo', 'teatro'})
        self.assertEqual(material(design12=True), read('evals/design-results.json')['inputs_sha256'])
        self.assertNotEqual(material(design12=True), material())
        self.assertIn('**Total sobre 21** | 19 | 20 |', design_report(refinement=True))
        for key, checks in rubric.items():
            self.assertEqual({arm[key]['blind_label'] for arm in runs.values()}, {'X', 'Y'})
            for i in range(len(checks)):
                def agrees(arm):
                    return all(j['votes'][i] == '1' for j in runs[arm][key]['judges'])
                self.assertFalse(agrees('v12') and not agrees('current'), (key, i))
        with patch('lab.build.material', return_value='stale'), self.assertRaises(ValueError):
            design_report(refinement=True)

    def test_design_trials_reject_unmatched_evidence(self):
        from unittest.mock import patch
        from lab.build import design_report
        with patch('lab.build.material', return_value='stale'), self.assertRaises(ValueError):
            design_report()
        for change in ('missing', 'invalid'):
            study = read('evals/design-results.json')
            runs = study['runs']['current']
            if change == 'missing':
                del runs['empresa']
            else:
                runs['literal']['judges'][0]['votes'] = '1?'
            with patch('lab.build.read', side_effect=lambda name: study if name.endswith('design-results.json')
                       else read(name)), self.assertRaises(ValueError):
                design_report()
