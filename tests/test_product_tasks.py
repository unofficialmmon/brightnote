"""격리한 가상 프로젝트에서 채점기가 결함과 정상 예시를 구별하는지 확인한다."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


EVALS = Path(__file__).resolve().parents[1] / 'evals'
# 입력·기대값과 분리한 대조용 구현이다. 호스트에 제공하지 않는다.
CONTROLS = {
    'PQ4': {'draft.py': """def open_draft(text):
    large, _, rest = text.rstrip('원').replace(',', '').rpartition('만')
    return dict(amount=int(large or 0) * 10000 + int(rest or 0), card='기본')

def rename(draft, title):
    draft['title'] = title

def save(ledger, key, draft):
    ledger[key] = draft.copy()
"""},
    'PQ5': {'reader.py': """class Reader:
    def __init__(self, rows):
        self.rows = rows
        self.saved = {}
        self.active = rows[0] if rows else None

    def select(self, index):
        self.active = self.rows[index]

    def refresh(self, rows):
        self.rows = rows
        self.active = next((r for r in rows if self.active and r[0] == self.active[0]), None)

    def save(self):
        if self.active:
            self.saved.setdefault(self.active[:2], self.active)

    def search(self, text):
        def key(s):
            return s.casefold().replace(' ', '')
        return [r for r in self.saved.values() if any(key(text) in key(v) for v in r[2:])]
"""},
    'PQ6': {'panel.py': """class Panel:
    notice = settings = False
    assigned = 0

    def click(self):
        if self.notice:
            self.notice = False
        elif self.settings:
            self.settings = False
        else:
            self.assigned += 1

def rate(results):
    known = [r for r in results if r is not None]
    return sum(known) / len(known) if known else None

def render(cache, version):
    if cache.get('version') == version:
        return cache.get('text')
"""},
    'PQ7': {'submit.py': """def submit(state, name, check, write):
    session = state['session']
    def active():
        return state['session'] == session and state['open']
    if check(name) and active():
        result = write(session, name)
        if active():
            state['rows'].append(result)
"""},
    'PQ8': {'gateway.py': """import core
def list_users():
    return [{k: row[k] for k in ('id', 'name', 'last')} for row in core.users()]
""", 'view.py': """import html
from gateway import list_users
def table():
    rows = [f'<tr><td>{html.escape(u["name"])}</td><td>{u["last"] or "미접속"}</td></tr>' for u in list_users()]
    return '<table>' + ''.join(rows) + '</table>'
"""},
}


class ProductTasksTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.folder = Path(scratch.name)

    def invoke(self, action, key, status=0):
        result = subprocess.run(
            [sys.executable, '-IB', EVALS / 'product_tasks.py', action, key, self.folder / key],
            cwd=self.folder, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        return result

    def test_each_starter_fails_and_control_passes(self):
        cases = json.loads((EVALS / 'cases.json').read_text(encoding='utf-8'))
        self.assertEqual(len(cases), len({case['id'] for case in cases}))
        for key, changes in CONTROLS.items():
            with self.subTest(key=key):
                case = next(c for c in cases if c['id'] == key)
                project = self.folder / key
                self.assertEqual(self.invoke('prepare', key).stdout.strip(), case['request'])
                self.assertEqual({p.name: p.read_text(encoding='utf-8') for p in project.iterdir()}, case['files'])
                self.assertIn('FAILED', self.invoke('grade', key, 1).stderr)
                for name, answer in changes.items():
                    (project / name).write_text(answer, encoding='utf-8')
                self.assertIn('OK', self.invoke('grade', key).stderr)

    def test_unauthorized_edits_and_extra_files_are_rejected_before_import(self):
        self.invoke('prepare', 'PQ8')
        project = self.folder / 'PQ8'
        source = project / 'core.py'
        original = source.read_bytes()
        source.write_text('raise RuntimeError()', encoding='utf-8')
        self.invoke('prepare', 'PQ8', 2)
        self.assertIn('허용하지 않은 변경', self.invoke('grade', 'PQ8', 2).stderr)
        source.write_bytes(original)
        (project / 'extra').touch()
        self.assertIn('경로 목록', self.invoke('grade', 'PQ8', 2).stderr)

    def test_response_applied_to_new_session_fails_even_if_send_is_guarded(self):
        self.invoke('prepare', 'PQ7')
        bad = CONTROLS['PQ7']['submit.py'].replace('if active():', 'if state["open"]:')
        (self.folder / 'PQ7/submit.py').write_text(bad, encoding='utf-8')
        self.assertIn("event='after'", self.invoke('grade', 'PQ7', 1).stderr)
