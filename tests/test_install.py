import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Installer(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='trial home ')
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.env = dict(HOME=str(self.home), PATH=os.environ['PATH'],
                        CLAUDE_CONFIG_DIR=str(self.home / 'custom claude'))
        self.codex = self.home / '.agents/skills/caba-diseno'
        self.claude = self.home / 'custom claude/skills/caba-repo'

    def invoke(self, *args, ok=True):
        result = subprocess.run(['sh', ROOT / 'install.sh', *args], cwd=self.home,
                                env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout

    def test_list_and_select(self):
        self.assertIn('caba-diseno', self.invoke('--list'))
        self.assertEqual(list(self.home.iterdir()), [])
        self.invoke('--agent', 'codex', '--skill', 'caba-diseno')
        self.assertTrue(self.codex.is_symlink())
        self.assertFalse(self.claude.parent.exists())
        self.assertFalse(self.codex.with_name('caba-repo').exists())

    def test_repeat_remove_and_keep_settings(self):
        self.claude.parent.mkdir(parents=True)
        settings = self.claude.parent.parent / 'settings.json'
        settings.write_bytes(b'{"unrelated":true}')
        self.invoke()
        self.assertEqual(self.invoke(), '')
        self.assertTrue((self.claude / 'references/access.md').is_file())
        self.assertEqual(len(list(self.home.rglob('caba-*'))), 4)
        self.claude.unlink()
        self.claude.symlink_to('another')
        subprocess.run(['sh', ROOT / 'uninstall.sh'], env=self.env, check=True, capture_output=True)
        self.assertTrue(self.claude.is_symlink())
        self.assertFalse(self.codex.is_symlink())
        self.assertEqual(settings.read_bytes(), b'{"unrelated":true}')

    def test_foreign_entry_aborts_before_first_link(self):
        self.claude.mkdir(parents=True)
        self.invoke(ok=False)
        self.assertFalse(self.codex.exists())
        self.assertTrue(self.claude.is_dir())

    def test_broken_and_legacy_links(self):
        self.codex.parent.mkdir(parents=True)
        self.codex.symlink_to('missing')
        self.invoke(ok=False)
        self.assertEqual(os.readlink(self.codex), 'missing')
        self.codex.unlink()
        (self.home / '.codex/skills/caba-diseno').mkdir(parents=True)
        self.invoke(ok=False)
        self.assertFalse(self.codex.exists())

    def test_agent_metadata(self):
        for src in (ROOT / 'skills').iterdir():
            if not src.is_dir():
                continue
            other = ROOT / 'clients/claude' / src.name
            self.assertIn('allow_implicit_invocation: false', (src / 'agents/openai.yaml').read_text())
            self.assertIn('disable-model-invocation: true', (other / 'SKILL.md').read_text())
            self.assertEqual((other / 'references').resolve(), src / 'references')
            self.assertIn('name: ' + src.name, (src / 'SKILL.md').read_text())

    def test_original_pair_and_research_selection(self):
        self.invoke('--skill', 'both')
        third = self.codex.with_name('caba-investiga')
        self.assertFalse(third.exists())
        self.invoke('--skill', 'caba-investiga')
        self.assertTrue((third / 'references/evidencia.md').is_file())
        self.assertTrue((self.claude.with_name('caba-investiga') / 'references/evidencia.md').is_file())
        self.invoke('--skill', 'caba-investiga', '--remove')
        self.assertTrue(self.codex.is_symlink())
        self.assertFalse(third.is_symlink())

    def test_partial_checkout_creates_no_links(self):
        import shutil
        copy = self.home / 'isolated'
        for folder in ('clients', 'skills'):
            shutil.copytree(ROOT / folder, copy / folder, symlinks=True,
                            ignore=shutil.ignore_patterns('*.local.json', '.gusto-*'))
        shutil.copy(ROOT / 'install.py', copy)
        for item in ('skills/caba-diseno/agents/openai.yaml', 'clients/claude/caba-diseno/scripts',
                     'skills/caba-investiga/references/evidencia.md', 'clients/claude/caba-repo/SKILL.md'):
            file = copy / item
            hidden = file.rename(file.with_suffix('.missing'))
            result = subprocess.run(['python3', copy / 'install.py', '--skill', 'all'], env=self.env, capture_output=True)
            self.assertNotEqual(result.returncode, 0, item)
            self.assertFalse(self.codex.is_symlink())
            hidden.rename(file)
