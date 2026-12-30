"""세 호스트의 최초 요청만 격리된 루프백에서 대조한다. 수신기는 항상 실패로 중단한다."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import gzip
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from threading import Thread


ROOT = Path(__file__).resolve().parent.parent
HOME = Path('/tmp/fake')
SKILLS = HOME / '.agents/skills/brightnote'
HOSTS = ('codex', 'claude', 'pi')
GUIDES = {'codex': '.codex/AGENTS.md', 'claude': '.claude/rules/brightnote.md', 'pi': '.pi/agent/AGENTS.md'}


def inventory(host, request, guide, roles):
    """사용자 지침에 적힌 이름은 빼고 목록 항목·경로만 비교한다."""
    body = request.replace(guide, '')
    for key, path in re.findall(r'^- `(r\d+)` = `([^`\n]+)`$', body, re.M):
        body = body.replace(f'(file: {key}/', f'(file: {path}/')
    if host == 'claude':
        return {name for name in roles if f'\n- {name}: ' in '\n' + body}
    return {name for name in roles if str(SKILLS / name / 'SKILL.md') in body}


def write(relative, text):
    path = HOME / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')


def arguments(host, url, prompt):
    if host == 'codex':
        os.environ['LOCAL_TEST_KEY'] = 'unused'
        write('.codex/config.toml', f'''model_provider="fixture"
[model_providers.fixture]
name="fixture"
base_url="{url}/v1"
wire_api="responses"
env_key="LOCAL_TEST_KEY"
request_max_retries=0
stream_max_retries=0
''')
        return ['codex', 'exec', '--ephemeral', '--skip-git-repo-check', '--sandbox', 'read-only',
                '-m', 'fixture-only', prompt]
    if host == 'claude':
        os.environ.update(ANTHROPIC_API_KEY='unused', ANTHROPIC_BASE_URL=url, DISABLE_AUTOUPDATER='1',
                          CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC='1', DISABLE_TELEMETRY='1')
        return ['claude', '-p', '--no-session-persistence', prompt]
    os.environ['PI_OFFLINE'] = '1'
    write('.pi/agent/models.json', json.dumps({'providers': {'fixture': {
        'baseUrl': url + '/v1', 'api': 'openai-completions', 'apiKey': 'unused', 'models': [{'id': 'no-server'}],
    }}}))
    return ['node', '/pi/dist/bundle/cli.js', '-p', '--offline', '--no-session', '--no-mcp',
            '--provider', 'fixture', '--model', 'no-server', prompt]


def receive(prompt, observed):
    """수신한 본문과 헤더는 파일이나 표준 출력에 남기지 않는다."""
    class Receiver(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            data = self.rfile.read(int(self.headers.get('Content-Length', 0)))
            if self.headers.get('Content-Encoding') == 'gzip':
                data = gzip.decompress(data)
            body = json.dumps(json.loads(data), ensure_ascii=False).replace('\\n', '\n')
            if prompt in body:
                observed.append(body)
            self.send_response(400)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(b'{"error":{"type":"invalid_request_error","message":"offline test stop"}}')

    return Receiver


def observe():
    """외부망과 실제 홈을 제외한 별도 프로세스 안에서 한 조건만 시험한다."""
    host, mode = sys.argv[1:]
    project = Path('/tmp/project')
    HOME.mkdir()
    prompt = subprocess.check_output(['python3', '-IB', '/long_task.py', 'prepare', project], text=True).strip()
    (project / '.git').mkdir()
    guide = Path('/guide').read_text(encoding='utf-8').strip()
    roles = {p.name for p in Path('/bundle').iterdir() if p.is_dir()}
    if mode == 'on':
        shutil.copytree('/bundle', SKILLS)
        write(GUIDES[host], guide)
        if host == 'claude':
            links = HOME / '.claude/skills'
            links.mkdir()
            for item in SKILLS.iterdir():
                (links / item.name).symlink_to(item)

    observed = []
    with HTTPServer(('127.0.0.1', 0), receive(prompt, observed)) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            cmd = arguments(host, f'http://127.0.0.1:{server.server_port}', prompt)
            subprocess.run(cmd, cwd=project, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=20)
        finally:
            server.shutdown()
    if not observed:
        raise SystemExit(f'{host} {mode} · 주 대화 요청 미확인')
    request = max(observed, key=len)
    found = inventory(host, request, guide, roles)
    included = guide in request
    marker = '공유 상태·입력·영역·응답이 겹치는 곳에서'
    if marker not in Path('/bundle/brightnote-production-quality/SKILL.md').read_text(encoding='utf-8'):
        raise SystemExit('구현 본문 표식을 갱신하세요.')
    body = marker in request
    print(f'{host} {mode} · 개인 원칙 {included} · 기본 역할 {len(found)} · 구현 본문 표식 {body}')
    if included != (mode == 'on') or found != (roles if mode == 'on' else set()) or body:
        raise SystemExit(f'{host} {mode} · 기대한 최초 입력과 다릅니다.')


def main():
    """설치된 실행 파일만 읽기 전용으로 연결한다. 격리에 실패하면 다른 방식으로 실행하지 않는다."""
    paths = {}
    for name in ('bwrap', 'node', *HOSTS):
        binary = shutil.which(name)
        if not binary:
            raise SystemExit(f'{name} 실행 파일이 없습니다.')
        paths[name] = Path(binary).resolve(strict=True)
    if paths['pi'].parts[-4:] != ('pi-coding-agent', 'dist', 'bundle', 'cli.js'):
        raise SystemExit('확인한 Pi 배포 경로와 다릅니다.')
    with tempfile.TemporaryDirectory() as tmp:
        bundle = Path(tmp) / 'roles'
        subprocess.run([sys.executable, '-IB', ROOT / 'brightnote', 'bundle', '--namespaced', '--out', bundle],
                       stdout=subprocess.DEVNULL, check=True)
        base = [paths['bwrap'], '--unshare-all', '--clearenv', '--die-with-parent',
                '--ro-bind', '/usr', '/usr', '--symlink', 'usr/bin', '/bin', '--symlink', 'usr/lib', '/lib',
                '--symlink', 'usr/lib64', '/lib64', '--dev', '/dev', '--proc', '/proc', '--tmpfs', '/tmp',
                '--setenv', 'HOME', HOME, '--setenv', 'PATH', '/tools:/usr/bin:/bin', '--setenv', 'LANG', 'C.UTF-8',
                '--chdir', '/tmp', '--ro-bind', bundle, '/bundle', '--ro-bind', ROOT / 'instructions/global.md', '/guide',
                '--ro-bind', ROOT / 'evals/long_task.py', '/long_task.py', '--ro-bind', Path(__file__).resolve(), '/probe.py']
        for host in HOSTS:
            mounts = (['--ro-bind', paths['node'], '/tools/node', '--ro-bind', paths['pi'].parents[2], '/pi']
                      if host == 'pi' else ['--ro-bind', paths[host], '/tools/' + host])
            for mode in ('off', 'on'):
                subprocess.run([*base, *mounts, '/usr/bin/python3', '-IB', '-c',
                                'import runpy; runpy.run_path("/probe.py")["observe"]()', host, mode],
                               timeout=25, check=True)


if __name__ == '__main__':
    main()
