import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]

class InstallTest(unittest.TestCase):
    def test_codex_only_preserves_existing_skill_and_claude_settings(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            codex = home / 'custom-codex'
            old = codex / 'skills' / 'skillset-desarrollo'
            old.mkdir(parents=True)
            (old / 'SKILL.md').write_text('private version')
            settings = home / '.claude' / 'settings.json'
            settings.parent.mkdir()
            settings.write_text('{"theme":"light"}')
            env = dict(os.environ, HOME=str(home), CODEX_HOME=str(codex))
            for _ in range(2):
                subprocess.run(['bash', str(ROOT / 'install.sh'), '--agents', 'codex'],
                               env=env, check=True, capture_output=True)
            self.assertEqual((old / 'SKILL.md').read_text(),
                             (ROOT / 'skills/skillset-desarrollo/SKILL.md').read_text())
            saved = list((codex / 'skillset-backups').glob('*/SKILL.md'))
            self.assertEqual([p.read_text() for p in saved], ['private version'])
            self.assertEqual(settings.read_text(), '{"theme":"light"}')
            self.assertFalse((home / '.claude/skills').exists())

    def test_agent_entries_are_equivalent(self):
        codex = (ROOT/'skills'/'skillset-desarrollo'/'SKILL.md').read_text()
        claude = (ROOT/'skills'/'skillset-claude'/'SKILL.md').read_text()
        self.assertEqual(claude.replace('disable-model-invocation: true\n', ''), codex)
        self.assertIn('allow_implicit_invocation: false', (ROOT/'skills'/'skillset-desarrollo'/'agents'/'openai.yaml').read_text())

    def test_install_cleanup_idempotence_and_uninstall(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            (home/'.claude').mkdir()
            (home/'.codex').mkdir()
            (home/'.codex'/'AGENTS.md').write_text('Keep me\n<!-- agent-basic-skillset:start -->\nold routing\n<!-- agent-basic-skillset:end -->\nEnd\n')
            settings = {'theme':'dark','hooks':{'UserPromptSubmit':[{'hooks':[{'type':'command','command':'node /x/agent-basic-skillset/skill-gate.mjs'},{'type':'command','command':'echo keep'}]}]}}
            (home/'.claude'/'settings.json').write_text(json.dumps(settings))
            env = dict(os.environ, HOME=str(home), CODEX_HOME=str(home/'.codex'))
            def run(script):
                return subprocess.run(['bash', str(ROOT/script)], env=env, check=True, capture_output=True, text=True)
            run('install.sh')
            self.assertEqual((home/'.codex'/'skills'/'skillset-desarrollo').resolve(), ROOT/'skills'/'skillset-desarrollo')
            self.assertEqual((home/'.claude'/'skills'/'skillset-desarrollo').resolve(), ROOT/'skills'/'skillset-claude')
            self.assertEqual((home/'.codex'/'AGENTS.md').read_text(), 'Keep me\nEnd\n')
            actual = json.loads((home/'.claude'/'settings.json').read_text())
            self.assertEqual(actual['theme'], 'dark')
            self.assertEqual(actual['hooks']['UserPromptSubmit'][0]['hooks'][0]['command'], 'echo keep')
            self.assertTrue((home/'.claude'/'skills'/'skillset-desarrollo'/'references'/'criterio.md').is_file())
            run('install.sh')
            run('uninstall.sh')
            self.assertFalse((home/'.codex'/'skills'/'skillset-desarrollo').exists())
            self.assertFalse((home/'.claude'/'skills'/'skillset-desarrollo').exists())
            self.assertEqual(json.loads((home/'.claude'/'settings.json').read_text())['theme'], 'dark')

if __name__ == '__main__': unittest.main()
