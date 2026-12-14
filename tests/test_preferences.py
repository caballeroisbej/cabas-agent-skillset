import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from lab.build import ROOT


class LocalPreferences(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        skill = self.home / 'skill'
        self.script = skill / 'scripts/gusto.py'
        self.data = skill / 'references/gusto.local.json'
        self.script.parent.mkdir(parents=True)
        self.data.parent.mkdir()
        shutil.copy(ROOT / 'skills/caba-diseno/scripts/gusto.py', self.script)
        self.item = ('poner', 'intro', 'Ruido', 'EN_PERFIL', 'Campañas')

    def call(self, *args, ok=True):
        p = subprocess.run([sys.executable, '-I', self.script, *args], cwd=self.home,
                           capture_output=True, text=True)
        self.assertEqual(p.returncode == 0, ok, p.stderr)
        return p.stdout

    def test_opt_in_correct_revoke(self):
        self.assertEqual(json.loads(self.call('ver')), {'aprender': False, 'criterios': {}})
        self.assertFalse(self.data.exists())
        self.call('aprender', 'si')
        self.assertNotIn('EN_PERFIL', self.call(*self.item))
        self.assertEqual(self.data.stat().st_mode & 0o777, 0o600)
        self.call('poner', 'intro', 'Plantilla', 'Quitar', 'Marca')
        self.assertEqual(json.loads(self.call('ver'))['criterios']['intro']['ajuste'], 'Quitar')
        self.assertNotIn('EN_PERFIL', self.call('ver'))
        self.call('aprender', 'no')
        self.assertFalse(json.loads(self.call('ver'))['aprender'])
        self.call('quitar', 'intro')
        self.assertFalse(json.loads(self.call('ver'))['criterios'])

    def test_limits_never_evict(self):
        for i in range(6):
            self.call('poner', 'tono-' + str(i), *self.item[2:])
        snapshot = self.data.read_bytes()
        for args in (self.item, ('poner', '../perfil', *self.item[2:]),
                     ('poner', 'tono-2', 'x\ny', 'abc', 'def'),
                     ('poner', 'tono-2', 'a' * 101, 'abc', 'def')):
            self.call(*args, ok=False)
            self.assertEqual(snapshot, self.data.read_bytes())

    def test_reject_link_and_bad_data(self):
        other = self.home / 'other'
        other.write_text('private')
        self.data.symlink_to(other)
        self.call('ver', ok=False)
        self.call(*self.item, ok=False)
        self.assertEqual(other.read_text(), 'private')
        self.data.unlink()
        for invalid in ('{}', 'X' * 13000, '{"aprender":1,"criterios":{}}'):
            self.data.write_text(invalid)
            self.call(*self.item, ok=False)
            self.assertEqual(self.data.read_text(), invalid)

    def test_concurrent_writes(self):
        with tempfile.TemporaryFile() as log:
            ps = [subprocess.Popen([sys.executable, '-I', self.script, 'poner', 'item-' + str(i),
                                    *self.item[2:]], stdout=log) for i in range(4)]
            self.assertEqual([p.wait() for p in ps], [0] * 4)
        self.assertEqual(len(json.loads(self.call('ver'))['criterios']), 4)
        self.assertFalse(list(self.data.parent.glob('.gusto-*')))

    def test_bound_encoded_budget(self):
        for i in range(2):
            self.call('poner', 'prueba-' + str(i), *(['á' * 100] * 3))
        snapshot = self.data.read_bytes()
        self.call('poner', 'mas', *(['é' * 100] * 3), ok=False)
        self.assertEqual(snapshot, self.data.read_bytes())
        self.assertLessEqual(len(self.call('ver').rstrip().encode()), 1400)
