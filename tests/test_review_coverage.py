"""리뷰별 원문 위치의 누락·중복 및 판정 연결을 확인한다. 내용의 효과는 별도 검증한다."""

from collections import defaultdict
from pathlib import Path
import re
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]


def numbers(count, prefix=''):
    return [f'{prefix}{i:02}' for i in range(1, count + 1)]


class CoverageTest(unittest.TestCase):
    def test_offline_inventory_checks_declared_roots_and_ignores_guide_examples(self):
        inspect = runpy.run_path(str(ROOT / 'evals/host_probe.py'))['inventory']
        roles = {'brightnote-user-qa', 'brightnote-lean-code'}
        guide = '- brightnote-lean-code: 설명'
        path = 'brightnote/brightnote-user-qa/SKILL.md'
        alias = '- `r7` = `/tmp/fake/.agents/skills`'
        listed = f'- brightnote-user-qa: (file: r7/{path})'
        payload = '\n'.join([guide, alias, listed])
        self.assertEqual(inspect('codex', payload, guide, roles), {'brightnote-user-qa'})
        self.assertFalse(inspect('codex', payload.replace('/tmp/fake', '/else'), guide, roles))
        self.assertEqual(inspect('claude', payload, guide, roles), {'brightnote-user-qa'})
        self.assertFalse(inspect('claude', guide, guide, roles))

    def test_review_positions_and_judgments_are_accounted_for(self):
        lines = (ROOT / 'evals/review-coverage.md').read_text(encoding='utf-8').splitlines()
        positions, judgments, topics = defaultdict(list), {}, set()
        section = ''
        for line in lines:
            if line.startswith('## '):
                section = line.split()[1]
            if not line.startswith('| '):
                continue
            fields = [field.strip() for field in line.strip('|').split('|')]
            if section == '공통' and fields[0] != '구분':
                topic, status, evidence, limit = fields
                self.assertNotIn(topic, judgments)
                self.assertIn(status, ('검사', '지침', '부분', '미실시'))
                self.assertTrue(evidence and limit)
                judgments[topic] = status
            if re.fullmatch('[1-5]차', section) and fields[0] != '위치':
                position, title, topic = fields
                self.assertTrue(title)
                topics.add(topic)
                positions[section].append(position)
        original = [('A', 8), ('B', 9), ('예', 8), ('C', 17), ('D', 15), ('E', 13), ('F', 11), ('G', 10)]
        fourth = [f'{group}.{i}' for group, count in [(3, 5), (4, 6)] for i in range(1, count + 1)]
        self.assertEqual(positions, {
            '1차': [key for prefix, count in original for key in numbers(count, prefix)],
            '2차': numbers(40), '3차': numbers(32), '4차': fourth + numbers(60), '5차': numbers(70),
        })
        self.assertEqual(topics, judgments.keys())
        self.assertEqual(len(topics), 42)
        self.assertEqual(sum(map(len, positions.values())), 304)
