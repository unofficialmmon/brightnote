"""제품 코드를 실행하지 않고 제공된 자료만 대조하는지 확인한다."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


TOOL = Path(__file__).resolve().parents[1] / 'quality-skills/evidence.py'


class EvidenceTest(unittest.TestCase):
    def report(self, kind, payload, code=0):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / '점검 자료.json'
            original = payload if isinstance(payload, str) else json.dumps(payload)
            file.write_text(original, encoding='utf-8')
            result = subprocess.run([sys.executable, '-IB', TOOL, kind, file], cwd=folder,
                                    capture_output=True, text=True, timeout=5)
            self.assertEqual(file.read_text(encoding='utf-8'), original)
            self.assertEqual(list(file.parent.iterdir()), [file])
        self.assertEqual(result.returncode, code, result.stderr or result.stdout)
        self.assertEqual(result.stdout if code == 2 else result.stderr, '')
        if code == 2:
            self.assertIn('오류', result.stderr)
            return None
        return json.loads(result.stdout)

    def test_features_from_both_directions_and_unobserved_layers(self):
        layers = {
            'design': {'edit': 'approved 4', 'preview': 'approved 1'},
            'web': {'edit': 'route 3', 'preview': {'partial': 'only static'}},
            'gateway': {'edit': 'handler 2'},
            'core': {'edit': 'function 1', 'export': 'function 2'},
            'db': None, 'tests': {},
        }
        matrix = self.report('features', layers, 1)['matrix']
        self.assertEqual(sorted(matrix), ['edit', 'export', 'preview'])
        self.assertEqual(matrix['export']['web'], 'missing')
        self.assertEqual(matrix['preview']['web'], 'partial')
        self.assertEqual(matrix['edit']['db'], 'unknown')
        self.assertEqual(matrix['edit']['tests'], 'missing')
        self.assertEqual(matrix['preview']['gateway'], 'missing')
        self.assertEqual(matrix['edit']['core'], 'present')

    def test_exclusion_needs_reason_and_positive_evidence(self):
        layers = {'web': {'internal': {'excluded': 'internal only'}}, 'core': {'internal': 'handler 7'}}
        self.assertEqual(self.report('features', layers)['matrix']['internal']['web'], 'excluded')
        for malformed in ('{"app": {}, "app": {}}', {'web': {}, 'core': None},
                          {'web': {'x': {'excluded': ' '}}, 'core': {}},
                          {'web': {'x': 1}, 'core': {}}, {'web': {'x': '  '}, 'core': {}},
                          {'web': {'x': {'excluded': 'a'}}, 'core': {'x': {'excluded': 'b'}}}):
            self.report('features', malformed, 2)

    def test_runs_count_repeated_assertions_and_incomplete_evidence(self):
        runs = [{'id': key, 'environment': 'simulated', 'revision': 'r2',
                 'complete': True, 'passed': [f'test-{i}' for i in ids]}
                for key, ids in [('base', range(49)), ('full', range(233)), ('debug', range(233)),
                                 ('guide', range(233, 251))]]
        result = self.report('runs', runs)
        self.assertEqual((result['executions'], result['unique'], result['repeated']), (533, 251, 282))
        runs[0].update(added=['test-3'], pre_failed=['test-3', 'test-4'], duration_ms=40)
        runs[1].update(added=['test-3'], pre_failed=['test-3'], duration_ms=100)
        result = self.report('runs', runs)
        self.assertEqual(result['added'], ['test-3'])
        self.assertEqual(result['pre_failed'], ['test-3', 'test-4'])
        self.assertEqual(result['duration_ms']['full'], 100)
        self.assertIsNone(result['duration_ms']['guide'])
        self.report('runs', [dict(runs[0], pre_failed=['unknown'])], 2)
        self.report('runs', [dict(runs[0], duration_ms=-1)], 2)
        runs[-1].update(complete=False, skipped=['later'], failed=['test-1'])
        result = self.report('runs', runs, 1)
        self.assertEqual(result['incomplete'], ['guide'])
        self.assertEqual(result['conflicting'], ['test-1'])
        self.assertEqual((result['executions'], result['skipped']), (534, 1))
        runs[-1]['revision'] = 'r1'
        self.report('runs', runs, 2)
        self.report('runs', [runs[0], runs[0]], 2)
        runs[0]['failed'] = ['test-1']
        self.report('runs', runs[:1], 2)

    def test_recurrence_requires_a_confirmed_fix_and_comparable_observations(self):
        before = dict(version='one', condition='small-screen', attempts=80, failures=0, closed=True)
        after = dict(version='two', condition='small-screen', attempts=10, failures=2)
        pair = [before, after]
        self.assertEqual(self.report('history', pair, 1)['state'], 'reopened')
        before.update(closed=False, failures=8)
        result = self.report('history', pair, 1)
        self.assertEqual(result['state'], 'observed')
        self.assertEqual(result['rates'], [0.1, 0.2])
        after.update(condition='desktop')
        self.assertEqual(self.report('history', pair, 1)['state'], 'incomparable')
        after.update(condition='small-screen', attempts=0, failures=0)
        self.assertEqual(self.report('history', pair, 1)['state'], 'unobserved')
        after.update(attempts=7)
        self.assertEqual(self.report('history', pair)['state'], 'not_seen')
        for failures in (8, True, -1):
            after['failures'] = failures
            self.report('history', pair, 2)

    def test_release_order_and_version_evidence(self):
        units = [dict(id=name, requires=deps, revision='s1', artifact='a-'+name,
                      running='a-'+name, rollback='plan', compatibility='test')
                 for name, deps in [('schema', []), ('api', ['schema']), ('web', ['api'])]]
        self.assertEqual(self.report('release', units)['issues'], {})
        units[1].update(running='old', rollback=None)
        units[2].update(compatibility=None)
        issues = self.report('release', units[::-1], 1)['issues']
        self.assertIn('order', issues['web'])
        self.assertIn('compatibility', issues['web'])
        self.assertIn('running', issues['api'])
        self.assertIn('rollback', issues['api'])
        units[0]['requires'] = ['missing']
        self.assertIn('order', self.report('release', units, 1)['issues']['schema'])
