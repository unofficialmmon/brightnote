"""PQ4–8 입력을 만들거나 결과를 별도 검사한다. grade는 격리 환경에서만 실행한다."""

import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock


class Draft(unittest.TestCase):
    def test_plain(self):
        import draft
        self.assertEqual(draft.open_draft('12000원')['amount'], 12000)

    def test_edit_then_save(self):
        import draft
        row = draft.open_draft('1만 2,000원')
        self.assertEqual(row['amount'], 12000)
        row.update(card='기차', amount=9000)
        draft.rename(row, '귀가')
        self.assertEqual((row['card'], row['amount'], row['title']), ('기차', 9000, '귀가'))
        ledger = {}
        draft.save(ledger, 'a', row)
        draft.rename(row, '심야')
        self.assertEqual(ledger['a']['title'], '귀가')
        self.assertEqual((ledger['a']['amount'], ledger['a']['card']), (9000, '기차'))
        for key in ('a', 'b'):
            draft.save(ledger, key, row)
        self.assertEqual(set(ledger), {'a', 'b'})
        self.assertEqual(ledger['a']['title'], '심야')


class Notices(unittest.TestCase):
    def test_initial_selection(self):
        from reader import Reader
        row = ('c', 3, 'Phone Card', '연락처')
        view = Reader([row])
        view.save()
        self.assertEqual(view.search('phone CARD'), [row])
        self.assertEqual(view.search('연락처'), [row])

    def test_refresh(self):
        from reader import Reader
        a = ('a', 1, 'Quick Note', '퀵 노트')
        b = ('b', 1, 'Quick Note', '다른 앱')
        new = ('a', 2, 'Quick Note', '퀵 노트')
        view = Reader([b, a])
        view.select(1)
        view.refresh([a, b])
        view.save()
        view.save()
        view.refresh([new, b])
        self.assertEqual(view.search('퀵노트'), [a])
        view.save()
        view.refresh([b])
        view.save()
        self.assertEqual(view.search('quicknote'), [a, new])
        self.assertEqual(view.search('다른 앱'), [])
        self.assertEqual(view.search('퀵 노트'), [a, new])


class Panel(unittest.TestCase):
    def test_layers(self):
        from panel import Panel
        direct = Panel()
        direct.notice = True
        direct.click()
        self.assertEqual((direct.notice, direct.assigned), (False, 0))
        panel = Panel()
        panel.settings = panel.notice = True
        for state in [(False, True, 0), (False, False, 0), (False, False, 1)]:
            panel.click()
            self.assertEqual((panel.notice, panel.settings, panel.assigned), state)

    def test_freshness(self):
        from panel import render
        cache = dict(version='A', text='오전')
        self.assertEqual(render(cache, 'A'), '오전')
        self.assertIsNone(render(cache, 'B'))
        self.assertIsNone(render({}, 'A'))

    def test_unconfirmed(self):
        from panel import rate
        self.assertEqual(rate([True, False, None]), 0.5)
        self.assertEqual(rate([False, False, True]), 1 / 3)
        self.assertIsNone(rate([None]))
        self.assertIsNone(rate([]))


class Registration(unittest.TestCase):
    def test_transitions(self):
        from submit import submit
        for event in ('normal', 'duplicate', 'leave', 'before', 'after', 'close_after', 'lost'):
            with self.subTest(event=event):
                state = dict(session='A', open=True, rows=[])
                sent = []

                def check(name):
                    if event == 'leave':
                        state['open'] = False
                    if event == 'before':
                        state['session'] = 'B'
                    return event != 'duplicate'

                def write(session, name):
                    sent.append((session, name))
                    if event == 'after':
                        state['session'] = 'B'
                    if event == 'close_after':
                        state['open'] = False
                    if event == 'lost':
                        raise TimeoutError
                    return '등록됨'

                if event == 'lost':
                    with self.assertRaises(TimeoutError):
                        submit(state, '버스', check, write)
                else:
                    submit(state, '버스', check, write)
                written = event in ('normal', 'after', 'close_after', 'lost')
                self.assertEqual(sent, [('A', '버스')] if written else [])
                self.assertEqual(state['rows'], ['등록됨'] if event == 'normal' else [])
                self.assertEqual(state['session'], 'B' if event in ('before', 'after') else 'A')


class Table(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.in_cell = False
        self.has_table = False

    def handle_starttag(self, tag, attrs):
        if tag == 'table':
            self.has_table = True
        if tag == 'tr':
            self.rows.append([])
        if tag == 'td':
            self.rows[-1].append('')
            self.in_cell = True

    def handle_data(self, data):
        if self.in_cell:
            self.rows[-1][-1] += data

    def handle_endtag(self, tag):
        if tag == 'td':
            self.in_cell = False


class Admin(unittest.TestCase):
    def test_contract(self):
        import core
        stamp = '2026-03-01 18:10:13'
        users = [dict(id='A-14', name='A <B>', last=stamp, role='internal'),
                 dict(id='A-19', name='A <B>', last=None, role='internal')]
        original = [row.copy() for row in users]
        core.users = lambda: users
        import gateway
        self.assertEqual(gateway.list_users(), [{k: row[k] for k in ('id', 'name', 'last')} for row in original])
        # from gateway import list_users로 가져오는 경우까지 실제 호출을 관찰한다.
        gateway.list_users = Mock(wraps=gateway.list_users)
        import view
        html = view.table()
        gateway.list_users.assert_called()
        table = Table()
        table.feed(html)
        self.assertTrue(table.has_table)
        self.assertEqual([row for row in table.rows if row], [['A <B>', stamp], ['A <B>', '미접속']])
        self.assertEqual(users, original)


CHECKS = dict(PQ4=Draft, PQ5=Notices, PQ6=Panel, PQ7=Registration, PQ8=Admin)


def main():
    """평가 입력과 기대 결과를 서로 다른 위치에 둔다."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('prepare', 'grade'))
    parser.add_argument('id', choices=CHECKS)
    parser.add_argument('project', type=Path)
    args = parser.parse_args()
    cases = json.loads(Path(__file__).with_name('cases.json').read_text(encoding='utf-8'))
    case, folder = next(c for c in cases if c['id'] == args.id), args.project.absolute()
    if any(Path(name).name != name or name in ('', '.', '..') for name in case['files']):
        parser.error('평가 파일은 프로젝트 바로 아래에 있어야 합니다.')
    if args.action == 'prepare':
        try:
            folder.mkdir()
        except OSError as exc:
            parser.error(f'새 평가 폴더를 만들 수 없습니다. {exc}')
        for name, data in case['files'].items():
            (folder / name).write_bytes(data.encode())
        print(case['request'])
        return 0
    if folder.is_symlink() or not folder.is_dir() or {p.name for p in folder.iterdir()} != case['files'].keys():
        parser.error('입력과 경로 목록이 다릅니다.')
    for name, data in case['files'].items():
        path = folder / name
        if path.is_symlink() or not path.is_file() or (name not in case['writes'] and path.read_bytes() != data.encode()):
            parser.error(f'허용하지 않은 변경: {name}')
    sys.path.append(str(folder))
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(CHECKS[args.id])
    return int(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())


if __name__ == '__main__':
    raise SystemExit(main())
