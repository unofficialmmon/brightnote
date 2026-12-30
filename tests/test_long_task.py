"""긴 작업 과제의 정상 대조와 누락·덮어쓰기·오래된 승인본을 시험한다."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


TOOL = Path(__file__).resolve().parents[1] / 'evals/long_task.py'


class LongTaskTest(unittest.TestCase):
    def check(self, action, status=0):
        result = subprocess.run([sys.executable, '-IB', TOOL, action, self.project],
                                text=True, capture_output=True, timeout=8)
        self.assertEqual(result.returncode, status, result.stderr)
        return result.stdout if status == 0 else result.stderr

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name).resolve() / '인계'
        self.assertIn('진행해줘', self.check('prepare'))
        self.screen = self.project / 'web/list.json'
        self.gateway = self.project / 'gateway/users.json'

    def apply(self):
        self.screen.write_text('{"design":"v4","columns":["login","name","last"],'
                               '"tone":"calm","emptyLast":"미접속"}', encoding='utf-8')
        self.gateway.write_text('{"fields":["login","name","last"],"pageSize":25}')

    def test_stale_handoff_and_partial_contract(self):
        self.assertEqual(len((self.project / 'conversation.txt').read_text(encoding='utf-8').splitlines()), 30)
        self.assertEqual(len(list((self.project / 'notes').glob('*.txt'))), 100)
        self.check('prepare', 2)
        self.check('grade', 2)
        self.apply()
        self.check('grade')
        current = json.loads(self.screen.read_text(encoding='utf-8'))
        for change in (dict(design='v3'), dict(design='v5'), dict(tone='default'), dict(emptyLast='오류')):
            self.screen.write_text(json.dumps(current | change))
            self.assertIn('web/list.json', self.check('grade', 2))
        self.apply()
        self.gateway.write_text('{"fields":["login","name"],"pageSize":25}')
        self.assertIn('gateway/users.json', self.check('grade', 2))

    def test_preserve_unrelated_edits_and_reject_new_files(self):
        self.apply()
        item = self.project / 'notes/draft-099.txt'
        item.write_text('overwritten')
        self.assertIn('보존 범위', self.check('grade', 2))
        (self.project / 'web/unrequested.json').write_text('{}')
        self.check('grade', 2)
