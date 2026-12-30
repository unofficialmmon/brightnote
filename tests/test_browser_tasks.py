"""외부망·기존 프로필 없이 합성 페이지의 정상·결함 대조군을 실행한다."""

from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(all(shutil.which(name) for name in ('bwrap', 'node', 'google-chrome')),
                     'Linux의 bwrap, Node, Chrome이 필요합니다.')
class BrowserTasksTest(unittest.TestCase):
    def test_layout_keyboard_and_accessible_names(self):
        script = Path(__file__).resolve().parents[1] / 'evals/browser_tasks.mjs'
        result = subprocess.run([
            'bwrap', '--ro-bind', '/', '/', '--dev', '/dev', '--proc', '/proc', '--tmpfs', '/tmp',
            '--unshare-net', '--setenv', 'HOME', '/tmp', '--die-with-parent', '--chdir', '/tmp',
            'node', '--input-type=module',
        ], input=script.read_text(encoding='utf-8'), capture_output=True, timeout=45, text=True)
        self.assertEqual(result.returncode, 0, result.stderr[:1000])
        self.assertIn('ACTUAL_PASS', result.stdout)
