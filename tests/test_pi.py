"""임시 홈에서 Pi의 실제 명령 등록과 모델 호출 직전의 입력만 검사한다."""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import threading
import unittest


ROOT = Path(__file__).resolve().parents[1]
PI = shutil.which('pi')
QUESTION = '바뀐 주문 화면에서 택배 주문을 직접 비교해 줘'
NATIVE_QUESTIONS = {
    'production-quality': '창고 목록에 이름 검색을 추가해 줘.',
    'architecture': '주문과 배송에서 말하는 완료가 같은 뜻인지 확인하고 모듈 경계를 제안해 줘.',
    'debugging': 'CI에서만 간헐적으로 실패해. 원인만 찾아 줘.',
    'performance': '검색 결과가 늦게 보여. 병목을 어떻게 확인할지 계획만 알려 줘.',
    'web-accessibility': '이 모달을 키보드로 조작할 수 있을지 코드만 검토해 줘.',
    'data-integrity': '재시도하면 포인트가 두 번 적립될 수 있어?',
    'regression-proof': '리팩토링 전후에 동작이 같은지 확인할 테스트만 설계해 줘.',
    'research': '기존 구현을 유지할지 새 라이브러리를 쓸지 비교만 해 줘.',
    'intake': '정식 브리프를 확정하기 전에 더 합의할 항목만 알려 줘.',
    'workflow': '승인한 브리프대로 구현하고 인수 근거를 정리해 줘.',
}

# Pi가 Skill과 템플릿을 확장한 다음, 공급자 요청 전에 중단한다. 답변을 흉내 내지 않는다.
OBSERVER = '''
export default function (pi) {
  pi.on('before_agent_start', (event, ctx) => {
    ctx.abort();
    ctx.ui.notify(JSON.stringify({prompt: event.prompt, system: event.systemPrompt}), 'info');
  });
}
'''


OPS_CUES = {
    'release-verification': ('반영', '복구', '읽기 전용'),
    'operations-review': ('운영 구성', '복구', '읽기 전용'),
}
DESIGN_CUES = {'mockup-rounds': ('시안', '회차', '제품 구현은 제외한다')}
OPT_IN_CUES = {**OPS_CUES, **DESIGN_CUES}


def opt_in_dir(name):
    return ROOT / ('ops-skills' if name in OPS_CUES else 'design-skills') / name


def ops_description(header):
    """운영 Skill의 한 줄 또는 >- 형식 설명만 읽고 다음 필드는 제외한다."""
    lines = iter(header.splitlines())
    for line in lines:
        if line.startswith('description:'):
            value = line.removeprefix('description:').strip()
            if value != '>-':
                return value.partition(' #')[0]
            parts = []
            for continuation in lines:
                if not continuation.startswith('  '):
                    break
                parts.append(continuation.strip())
            return ' '.join(parts)
    return ''


class OperationsSkillTest(unittest.TestCase):
    def assert_skill_content(self, name):
        # check --optional의 형식 검사에 더해 선택 단서를 확인한다.
        # 핵심 문구가 남았는지만 본다. 판단이 맞는지는 evals의 입력으로 확인한다.
        path = opt_in_dir(name) / 'SKILL.md'
        _, header, body = path.read_text().split('---', 2)
        self.assertIn(f'name: {name}', header.splitlines())
        description = ops_description(header)
        for cue in OPT_IN_CUES[name]:
            self.assertIn(cue, description)
        self.assertIn('- **경계**', body)

    def test_operations_description_excludes_metadata(self):
        for value in ('읽기 전용 문서 교정', '>-\n  읽기 전용\n  문서 교정'):
            header = f'description: {value}\nmetadata:\n  topic: 운영 구성 복구'
            self.assertEqual(ops_description(header), '읽기 전용 문서 교정')

    def test_release_verification_content_without_pi(self):
        self.assert_skill_content('release-verification')

    def test_operations_review_content_without_pi(self):
        self.assert_skill_content('operations-review')

    def test_mockup_rounds_content_without_pi(self):
        self.assert_skill_content('mockup-rounds')


@unittest.skipUnless(PI, 'Pi CLI가 필요합니다.')
class PiTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.home = Path(scratch.name)
        self.project = self.home / '주문 화면'
        shutil.copytree(ROOT / 'examples/orders/project', self.project)
        self.agent = self.home / '.pi/agent'
        self.agent.mkdir(parents=True)
        (self.home / 'observe.ts').write_text(OBSERVER)
        # 실수로 중단에 실패하더라도 실제 모델이나 인증 정보를 사용할 수 없다.
        (self.agent / 'models.json').write_text(json.dumps({'providers': {'fixture': {
            'baseUrl': 'http://127.0.0.1:1/v1', 'api': 'openai-completions',
            'apiKey': 'unused', 'models': [{'id': 'no-server'}],
        }}}))

    def personal(self):
        """설정에서 확장을 한 번만 불러오고 Pi 기본 탐색에 개인 묶음을 맡긴다."""
        self.project = self.home / '문서 팀'
        (self.project / '.git').mkdir(parents=True)
        bundle = self.home / '.agents/skills/brightnote'
        bundle.parent.mkdir(parents=True)
        subprocess.run([ROOT / 'brightnote', 'bundle', '--namespaced', '--out', bundle],
                       check=True, capture_output=True)
        (self.agent / 'settings.json').write_text(json.dumps({
            'extensions': [str(ROOT / 'pi/brightnote.ts')],
        }))
        shutil.copyfile(ROOT / 'instructions/global.md', self.agent / 'AGENTS.md')
        return bundle

    def _rpc_events(self, command, env, requests):
        # 요청 직후 EOF를 보내면 Pi가 agent_settled를 내보내기 전에 끝날 수 있다.
        with tempfile.TemporaryFile() as errors, subprocess.Popen(
            command, cwd=self.project, env=env, stdin=subprocess.PIPE,
            stdout=subprocess.PIPE, stderr=errors,
        ) as proc:
            deadline = threading.Timer(15, proc.kill)
            deadline.start()
            events = []
            try:
                proc.stdin.write(b''.join(json.dumps(req).encode() + b'\n' for req in requests))
                proc.stdin.flush()
                for line in proc.stdout:
                    if line == b'\n':
                        continue
                    event = json.loads(line)
                    events.append(event)
                    if event['type'] == 'agent_settled':
                        proc.stdin.close()  # 뒤따르는 출력도 검사한다.
                proc.wait()
            finally:
                deadline.cancel()
                if proc.poll() is None:
                    proc.kill()
            errors.seek(0)
            stderr = errors.read()
            self.assertEqual(proc.returncode, 0, stderr)
            return events, stderr

    def session(self, prompt, *options, personal=False, personal_root=None):
        activation = [] if personal else ['--no-extensions', '--no-skills', '-e', ROOT / 'pi/brightnote.ts']
        requests = [{'type': 'get_state'}, {'type': 'get_commands'}, {'type': 'prompt', 'message': prompt}]
        events, stderr = self._rpc_events([
            PI, '--mode', 'rpc', '--offline', '--no-session', '--no-mcp',
            '--no-themes', '--approve', '--provider', 'fixture', '--model', 'no-server',
            *options, *activation, '-e', self.home / 'observe.ts',
        ], {
            'HOME': str(self.home), 'PI_CODING_AGENT_DIR': str(self.agent),
            'PATH': os.environ['PATH'], 'LANG': 'C.UTF-8', 'PI_OFFLINE': '1',
            **({'BRIGHTNOTE_SKILLS_DIR': str(personal_root)} if personal_root is not None else {}),
        }, requests)
        self.assertFalse([e for e in events if e['type'] == 'extension_error' or e.get('success') is False])
        replies = {e['command']: e['data'] for e in events if e['type'] == 'response'}
        self.assertEqual(replies['get_state']['messageCount'], 0)
        commands = replies['get_commands']['commands']
        self.assertEqual(len(commands), len({cmd['name'] for cmd in commands}))
        self.assertFalse([e for e in events if e['type'] == 'tool_execution_start'])
        notifications = [e for e in events if e.get('method') == 'notify']
        warnings = [e['message'] for e in notifications if e['notifyType'] == 'warning']
        snapshots = [json.loads(e['message']) for e in notifications if e['notifyType'] == 'info']
        self.assertEqual(len(snapshots), 1, stderr)
        self.assertIn('agent_settled', [e['type'] for e in events])
        return {cmd['name']: cmd for cmd in commands}, snapshots[0], '\n'.join(warnings)

    def test_fresh_natural_input_and_explicit_qa(self):
        original = {p.name: p.read_bytes() for p in self.project.iterdir()}
        commands, natural, warnings = self.session(QUESTION)
        self.assertEqual(warnings, '')
        self.assertEqual({k for k in commands if not k.startswith('skill:')},
                         {'plan', 'design', 'review', 'qa', 'write', 'handoff'})
        self.assertEqual(len(commands), 23)
        for role in NATIVE_QUESTIONS:
            self.assertIn(str(ROOT / 'skills' / role / 'SKILL.md'), natural['system'])
        qa = ROOT / 'skills/user-qa/SKILL.md'
        self.assertEqual(commands['skill:user-qa']['sourceInfo']['path'], str(qa))
        self.assertEqual(natural['prompt'], QUESTION)
        self.assertIn(str(qa), natural['system'])
        self.assertIn('주문을 비교할 수 있는지 확인해 줘', natural['system'])
        self.assertIn('Brightnote', natural['system'])
        self.assertIn('이 예제의 프로젝트 결정', natural['system'])
        self.assertNotIn('송장 일괄 발행', natural['system'])
        _, direct, _ = self.session('/qa')
        self.assertIn(str(qa), direct['prompt'])
        self.assertIn(qa.read_text().split('---', 2)[2].strip(), direct['prompt'])
        self.assertEqual(original, {p.name: p.read_bytes() for p in self.project.iterdir()})

    def test_release_verification_is_opt_in(self):
        self.assert_opt_in('release-verification', '이 기록만 보고 새 버전이 운영에 반영됐는지 알려 줘.')

    def test_operations_review_is_opt_in(self):
        self.assert_opt_in('operations-review', '이 구성으로 장애가 나도 주문을 받을 수 있는지 검토해 줘.')

    def test_mockup_rounds_is_opt_in(self):
        self.assert_opt_in('mockup-rounds', '주문 화면 시안을 세 개씩 보면서 하나로 좁혀 가자.')

    def assert_ops_description(self, name, system):
        # 다른 역할의 설명이나 시스템 지침에 같은 단서가 있는 경우를 제외한다.
        match = re.search(rf'<name>{re.escape(name)}</name>\s*<description>([^<]*)</description>', system)
        self.assertIsNotNone(match, name)
        for cue in OPT_IN_CUES[name]:
            self.assertIn(cue, match.group(1))

    def assert_opt_in(self, name, question):
        command = f'skill:{name}'
        commands, _, _ = self.session(question)
        self.assertNotIn(command, commands)

        # README의 단독 확인 방법은 프로젝트의 동명 Skill이 있어도 지정한 본문을 불러와야 한다.
        other = self.project / '.pi/skills' / name / 'SKILL.md'
        other.parent.mkdir(parents=True)
        other.write_text(f'---\nname: {name}\ndescription: 프로젝트용\n---\n다른 구현\n')
        skill = self.home.resolve() / name
        shutil.copytree(opt_in_dir(name), skill)
        path = skill / 'SKILL.md'
        body = path.read_text().split('---', 2)[2].strip()
        self.assertTrue(body)
        args = ('--no-skills', '--skill', skill)
        commands, natural, warning = self.session(question, *args, personal=True)
        self.assertEqual(warning, '')
        self.assertEqual({k for k in commands if k.startswith('skill:')}, {command})
        self.assertEqual(Path(commands[command]['sourceInfo']['path']).resolve(), path)
        self.assertEqual(natural['prompt'], question)
        self.assertIn(str(path), natural['system'])
        self.assert_ops_description(name, natural['system'])
        self.assertNotIn(body, natural['system'])
        _, direct, _ = self.session(f'/{command} {question}', *args, personal=True)
        self.assertEqual(direct['prompt'].count(body), 1)
        self.assertNotIn('다른 구현', direct['prompt'])
        self.assertTrue(direct['prompt'].endswith(question))

    def test_operations_skills_coexist_with_default_roles(self):
        question = '운영 요구와 설정이 맞는지 검토해 줘.'
        defaults, _, _ = self.session(question)
        root = ROOT / 'ops-skills'
        commands, natural, warning = self.session(question, '--skill', root)
        names = OPS_CUES
        self.assertEqual(warning, '')
        self.assertEqual(set(commands), set(defaults) | {f'skill:{name}' for name in names})
        for name in names:
            path = root / name / 'SKILL.md'
            self.assertEqual(Path(commands[f'skill:{name}']['sourceInfo']['path']).resolve(), path.resolve())
            self.assertIn(str(path), natural['system'])
            self.assert_ops_description(name, natural['system'])
            self.assertNotIn(path.read_text().split('---', 2)[2].strip(), natural['system'])

    def test_quality_skills_are_opt_in_and_expand_only_the_chosen_body(self):
        root = ROOT / 'quality-skills'
        paths = {f.parent.name: f for f in root.glob('*/SKILL.md')}
        self.assertEqual(len(paths), 10)
        commands, natural, warning = self.session(QUESTION, '--skill', root)
        self.assertEqual(warning, '')
        for name, path in paths.items():
            self.assertEqual(Path(commands['skill:' + name]['sourceInfo']['path']).resolve(), path)
            self.assertNotIn(path.read_text().split('---', 2)[2].strip(), natural['system'])
        question = '승인한 시안과 현재 캡처를 비교해 줘.'
        _, direct, warning = self.session('/skill:visual-review ' + question, '--skill', root)
        self.assertEqual(warning, '')
        self.assertTrue(direct['prompt'].endswith(question))
        for name, path in paths.items():
            body = path.read_text().split('---', 2)[2].strip()
            self.assertEqual(direct['prompt'].count(body), int(name == 'visual-review'))

    def test_roles_without_aliases_use_native_skill_commands(self):
        for personal in (False, True):
            root = self.personal() if personal else ROOT / 'skills'
            for name, question in NATIVE_QUESTIONS.items():
                role = 'brightnote-' + name if personal else name
                with self.subTest(role=role):
                    path = root / role / 'SKILL.md'
                    commands, direct, warning = self.session(f'/skill:{role} {question}', personal=personal)
                    self.assertEqual(warning, '')
                    self.assertIn(f'skill:{role}', commands)
                    self.assertEqual(commands[f'skill:{role}']['sourceInfo']['path'], str(path))
                    self.assertIn(path.read_text().split('---', 2)[2].strip(), direct['prompt'])
                    self.assertTrue(direct['prompt'].endswith(question))

    def test_expansion_and_arguments(self):
        args = '"두 단어" $1 $@\n/qa를 인용한 문장'
        for name, role in [('plan', 'change-plan'), ('design', 'ui-benchmark'), ('review', 'lean-code'),
                           ('handoff', 'tech-docs'), ('qa', 'user-qa')]:
            with self.subTest(name=name):
                _, snapshot, _ = self.session(f'/{name} {args}')
                body = (ROOT / 'skills' / role / 'SKILL.md').read_text().split('---', 2)[2].strip()
                self.assertIn(body, snapshot['prompt'])
                self.assertTrue(snapshot['prompt'].endswith(args))
                if name == 'handoff':
                    self.assertIn('다음 세션 인계문', snapshot['prompt'].split('</skill>')[-1])
        _, write, _ = self.session('/write ' + args)
        self.assertIn('tech-docs', write['prompt'])
        self.assertIn('natural-writing', write['prompt'])
        self.assertTrue(write['prompt'].endswith(args))

    def test_personal_aliases_reuse_only_loaded_roles(self):
        bundle = self.personal()
        question = '이 문서 인계해 줘.'
        commands, natural, warning = self.session(question, personal=True)
        self.assertEqual(warning, '')
        expected = {f'skill:{p.name}' for p in bundle.iterdir() if p.is_dir()}
        self.assertEqual({k for k in commands if k.startswith('skill:')}, expected)
        self.assertEqual({name for name, cmd in commands.items() if cmd['source'] == 'prompt'},
                         {'plan', 'design', 'review', 'qa', 'write', 'handoff'})
        for role in NATIVE_QUESTIONS:
            self.assertIn(str(bundle / f'brightnote-{role}' / 'SKILL.md'), natural['system'])
        self.assertEqual(natural['prompt'], question)
        self.assertIn((self.agent / 'AGENTS.md').read_text().strip(), natural['system'])
        self.assertNotIn('요청이 Brightnote Skill 설명과 맞으면', natural['system'])
        doc = bundle / 'brightnote-tech-docs/SKILL.md'
        self.assertEqual(commands['skill:brightnote-tech-docs']['sourceInfo']['path'], str(doc))
        _, native, _ = self.session('/skill:brightnote-tech-docs ' + question, personal=True)
        _, short, _ = self.session('/handoff ' + question, personal=True)
        self.assertEqual(native['prompt'].split('</skill>')[0], short['prompt'].split('</skill>')[0])
        self.assertIn(doc.read_text().split('---', 2)[2].strip(), short['prompt'])
        self.assertIn('다음 세션 인계문', short['prompt'].split('</skill>')[-1])
        args = '"tech-docs" $@\nnatural-writing'
        _, write, _ = self.session('/write ' + args, personal=True)
        self.assertIn('brightnote-tech-docs', write['prompt'])
        self.assertIn('brightnote-natural-writing', write['prompt'])
        self.assertTrue(write['prompt'].endswith(args))

    def test_personal_alias_rejects_foreign_role_and_keeps_existing_prompt(self):
        bundle = self.personal()
        local = self.project / '.pi/skills/brightnote-lean-code'
        local.parent.mkdir(parents=True)
        (bundle / local.name).rename(local)
        prompt = self.project / '.pi/prompts/plan.md'
        prompt.parent.mkdir()
        prompt.write_text('팀의 계획: $@')
        commands, snapshot, warning = self.session('/plan 인계', personal=True)
        self.assertEqual(snapshot['prompt'], '팀의 계획: 인계')
        self.assertEqual(commands['skill:brightnote-lean-code']['sourceInfo']['path'], str(local / 'SKILL.md'))
        self.assertNotIn('review', commands)
        self.assertNotIn('skill:lean-code', commands)
        self.assertIn('handoff', commands)
        self.assertIn('/review', warning)
        self.assertIn('/plan', warning)

    def test_custom_root_requires_loaded_roles_and_an_exact_absolute_path(self):
        folder = self.personal().rename(self.home / '팀 묶음')
        args = ('--no-skills', '--skill', folder)
        commands, snapshot, _ = self.session('/qa 주문', *args, personal=True, personal_root=folder)
        self.assertIn('qa', commands)
        self.assertIn('brightnote-user-qa', snapshot['prompt'])
        alias = self.home / 'alias'
        alias.symlink_to(folder, target_is_directory=True)
        for root, options in ((folder, ('--no-skills',)), (alias, args), ('../팀 묶음', args), ('', args)):
            with self.subTest(root=root, options=options):
                commands, _, warning = self.session('점검', *options, personal=True, personal_root=root)
                self.assertNotIn('qa', commands)
                self.assertNotIn('skill:user-qa', commands)
                self.assertIn('/qa', warning)

    def test_personal_disabled_skills_are_not_reactivated(self):
        self.personal()
        commands, _, warning = self.session('어떤 문서가 있어?', '--no-skills', personal=True)
        self.assertFalse([k for k in commands if k.startswith('skill:')])
        self.assertFalse({'plan', 'design', 'review', 'qa', 'write', 'handoff'} & commands.keys())
        self.assertIn('/handoff', warning)

    def test_one_off_does_not_duplicate_a_namespaced_role_elsewhere(self):
        bundle = self.home / '다른 경로'
        subprocess.run([ROOT / 'brightnote', 'bundle', '--namespaced', '--out', bundle],
                       check=True, capture_output=True)
        commands, _, warning = self.session('등록 확인', '--skill', bundle)
        self.assertEqual({k for k in commands if k.startswith('skill:')},
                         {f'skill:{p.name}' for p in bundle.iterdir() if p.is_dir()})
        self.assertNotIn('review', commands)
        self.assertIn('/review', warning)

    def test_prompt_added_by_another_extension_keeps_priority(self):
        prompt = self.home / 'qa.md'
        prompt.write_text('기존 동적 명령: $@')
        peer = self.home / 'peer.ts'
        peer.write_text('export default pi => { pi.on("resources_discover", () => '
                        '({promptPaths: [' + json.dumps(str(prompt)) + ']})); }')
        commands, snapshot, warning = self.session('/qa 요청', '-e', peer)
        self.assertEqual(commands['qa']['sourceInfo']['path'], str(prompt))
        self.assertIn('/qa', warning)
        self.assertEqual(snapshot['prompt'], '기존 동적 명령: 요청')

    def test_conflicting_commands_keep_their_owners(self):
        original = self.project / '.pi/prompts/qa.md'
        original.parent.mkdir(parents=True)
        original.write_text('기존 QA: $@')
        extension = self.home / 'other.ts'
        extension.write_text('export default pi => { pi.registerCommand("plan", { handler() {} }); }')
        skill = self.home / 'lean-code/SKILL.md'
        skill.parent.mkdir()
        skill.write_text('---\nname: lean-code\ndescription: 기존 검토\n---\n기존 본문')
        commands, snapshot, warning = self.session('/qa 요청', '-e', extension, '--skill', skill)
        for name, path in [('qa', original), ('plan', extension), ('skill:lean-code', skill)]:
            self.assertEqual(commands[name]['sourceInfo']['path'], str(path))
            self.assertIn('/' + name, warning)
        self.assertEqual(snapshot['prompt'], '기존 QA: 요청')
        self.assertNotIn('review', commands)
        self.assertIn('/review', warning)
        self.assertIn('design', commands)
        self.assertEqual(original.read_text(), '기존 QA: $@')
