"""별도 작업 디렉터리에서 brightnote의 공개 명령과 실제 파일을 확인한다."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class BrightnoteTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.project = Path(scratch.name)
        self.cli = ROOT / 'brightnote'

    def invoke(self, *args, status=0):
        result = subprocess.run(
            [sys.executable, '-I', self.cli, *args], cwd=self.project,
            stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, status, result.stderr or result.stdout)
        self.assertEqual(result.stdout if status else result.stderr, '')
        return result.stderr if status else result.stdout

    def data(self, *args, status=0):
        result = json.loads(self.invoke(*args, '--json', status=status))
        if status:
            self.assertTrue(result['error'])
        return result

    def isolated_source(self):
        repo = self.project / 'repo'
        repo.mkdir()
        self.cli = Path(shutil.copy(ROOT / 'brightnote', repo))
        for folder in ('library', 'skills', 'pi'):
            shutil.copytree(ROOT / folder, repo / folder)
        return repo

    def test_empty_project_and_help(self):
        self.assertIn('brightnote find', self.invoke())
        self.assertEqual(self.data()['suggestions'], [])
        self.assertIn('bundle', self.invoke('--help'))
        self.assertIn('--out', self.invoke('bundle', '--help'))
        self.assertEqual(list(self.project.iterdir()), [])

    def test_only_local_evidence_and_no_package_script(self):
        manifest = {
            'dependencies': {'react': '19', 'reactive': '*'},
            'devDependencies': {'vitest': '^4'},
            'scripts': {'prepare': 'touch should-not-exist'},
            'description': 'vite spring-boot',
        }
        (self.project / 'package.json').write_text(json.dumps(manifest))
        (self.project / 'pnpm-lock.yaml').touch()
        sub = self.project / '다른 프로젝트'
        sub.mkdir()
        (sub / 'pom.xml').touch()
        suggestions = {x['id']: x['reason'] for x in self.data()['suggestions']}
        self.assertEqual(set(suggestions), {'vercel-react-best-practices', 'vitest', 'pnpm'})
        self.assertIn('package.json', suggestions['vitest'])
        self.assertIn('react', suggestions['vercel-react-best-practices'])
        self.assertIn('pnpm-lock.yaml', suggestions['pnpm'])
        self.assertEqual([x['id'] for x in self.data('suggest', sub)['suggestions']], ['maven-build'])
        self.assertFalse((self.project / 'should-not-exist').exists())

    def test_invalid_manifest_and_directory(self):
        self.data('suggest', 'missing', status=1)
        for raw in ('{', '[]', '{"dependencies": "react"}', '{"devDependencies":null}'):
            (self.project / 'package.json').write_text(raw)
            self.assertIn('package.json', self.data(status=1)['error'])

    def test_find_and_read(self):
        all_items = self.data('find')['items']
        self.assertEqual(len({x['id'] for x in all_items}), 77)
        self.assertEqual(self.data('find', 'nothing-here')['items'], [])
        self.assertIn('react-testing', self.invoke('find', 'ReAcT'))
        self.assertIn('change-plan', self.invoke('find', '계획'))
        show = json.loads(self.invoke('--json', 'show', 'mybatis'))['items'][0]
        self.assertEqual(show['body'], (ROOT / 'library/mybatis/SKILL.md').read_text())
        self.assertEqual(show['license'], 'MIT')
        self.assertTrue(show['repository'])
        self.assertIn('react-testing', self.invoke('show', 'react-testing'))

    def test_aliases_view_documents_only(self):
        for alias, expected in {
            '/plan': ['change-plan'], '/design': ['ui-benchmark'], '/review': ['lean-code'],
            '/qa': ['user-qa'], '/write': ['tech-docs', 'natural-writing'], '/handoff': ['tech-docs'],
        }.items():
            with self.subTest(alias=alias):
                self.assertEqual([x['id'] for x in self.data('show', alias)['items']], expected)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_invalid_usage_is_structured_and_never_writes(self):
        for args in (('show',), ('show', '../README.md'), ('show', '/etc/hosts'),
                     ('bundle', 'vite', 'vite', '--out', 'new'), ('bundle', 'bad-id', '--out', 'new'),
                     ('bundle', '--ou', 'new'), ('check', 'extra')):
            with self.subTest(args=args):
                self.data(*args, status=2)
        self.assertIn('vitest', self.data('show', 'vitset', status=2)['error'])
        self.assertIn('suggest', self.invoke('sugest', status=2))
        self.assertEqual(list(self.project.iterdir()), [])

    def test_end_of_options_does_not_break_error_output(self):
        error = self.invoke('--json', '--', '-test', status=2)
        self.assertTrue(json.loads(error)['error'])
        self.assertFalse(self.invoke('find', '--', '--json').startswith('{'))

    @unittest.skipIf(sys.platform == 'win32', 'POSIX pipes')
    def test_reader_can_stop_early(self):
        with subprocess.Popen([sys.executable, '-I', self.cli, 'show', 'rust-skills'],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE) as proc:
            proc.stdout.close()
            proc.wait(timeout=10)
            self.assertEqual(proc.stderr.read(), b'')

    def test_check_counts(self):
        report = self.data('check')
        self.assertEqual((report['roles'], report['technical'], report['files']), (11, 66, 873))

    def test_bundle_preview_export_and_no_overwrite(self):
        self.assertEqual(len(self.data('bundle')['skills']), 11)
        preview = self.data('bundle', 'vite', 'rust-skills')
        self.assertIsNone(preview['out'])
        self.assertEqual(len(preview['skills']), 13)
        self.assertEqual(list(self.project.iterdir()), [])
        out = self.project / '새 묶음'
        saved = self.data('bundle', 'vite', 'rust-skills', '--out', out)
        self.assertEqual(saved['skills'], preview['skills'])
        self.assertEqual(saved['files'], preview['files'])
        expected = {}
        for source in (ROOT / 'skills', ROOT / 'library/vite', ROOT / 'library/rust-skills'):
            base = source if source.name == 'skills' else source.parent
            expected.update({p.relative_to(base): p.read_bytes() for p in source.rglob('*') if p.is_file()})
        self.assertEqual(expected, {p.relative_to(out): p.read_bytes() for p in out.rglob('*') if p.is_file()})
        self.assertEqual(len(expected), saved['files'])
        marker = out / 'project-decisions.md'
        marker.write_text('local changes')
        self.data('bundle', '--out', out, status=1)
        self.assertEqual(marker.read_text(), 'local changes')

    def test_namespaced_bundle_keeps_roles_and_links_together(self):
        regular = self.data('bundle')['skills']
        out = self.project / '개인용'
        preview = self.data('bundle', '--namespaced')
        self.assertIsNone(preview['out'])
        self.assertEqual(list(self.project.iterdir()), [])
        saved = self.data('bundle', '--namespaced', '--out', out)
        self.assertEqual(preview['skills'], saved['skills'])
        self.assertEqual(saved['skills'], ['brightnote-' + name for name in regular])
        self.assertEqual({p.name for p in out.iterdir()}, {*saved['skills'], 'project-decisions.md'})
        guide = (ROOT / 'instructions/global.md').read_text()
        self.assertEqual(set(re.findall(r'`(brightnote-[a-z-]+)`', guide)), set(saved['skills']))
        for name in saved['skills']:
            body = (out / name / 'SKILL.md').read_text()
            self.assertIn(f'name: {name}', body.split('---', 2)[1].splitlines())
        for path in out.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                target = (path.parent / link).resolve(strict=True)
                self.assertTrue(target.is_relative_to(out.resolve()), (path, link))
        review = (out / 'brightnote-lean-code/SKILL.md').read_text()
        self.assertIn('](../brightnote-security-review/SKILL.md)', review)
        self.assertIn('](brightnote-regression-proof/SKILL.md)', (out / 'project-decisions.md').read_text())
        qa = (out / 'brightnote-user-qa/SKILL.md').read_text()
        self.assertIn('brightnote-ui-benchmark', qa.split('---', 2)[1])
        self.assertIn('`user-qa/SKILL.md`', qa)
        self.assertEqual(self.data('bundle')['skills'], regular)
        self.data('bundle', '--namespaced', 'vite', '--out', 'unexpected', status=2)
        self.assertFalse((self.project / 'unexpected').exists())

    def test_damaged_library_rejected_before_export(self):
        repo = self.isolated_source()
        source = repo / 'library/vite/SKILL.md'
        source.write_bytes(source.read_bytes() + b'\nchanged body\n')
        self.assertIn('vite', self.data('check', status=1)['error'])
        self.data('show', 'vite', status=1)
        self.data('bundle', 'vite', '--out', 'new', status=1)
        self.assertFalse((self.project / 'new').exists())

    def test_bad_core_link_and_missing_role(self):
        repo = self.isolated_source()
        source = repo / 'skills/lean-code/SKILL.md'
        source.write_text(source.read_text().replace('../project-decisions.md', 'wrong.md'))
        self.data('check', status=1)
        self.data('bundle', '--out', 'new', status=1)
        self.assertFalse((self.project / 'new').exists())
        source.parent.rename(repo / 'skills/lost')
        self.data('check', status=1)

    def test_catalog_name_collision_and_path_escape(self):
        repo = self.isolated_source()
        path = repo / 'library/catalog.json'
        for invalid in ('lean-code', '../outside'):
            data = json.loads((ROOT / 'library/catalog.json').read_text())
            data['entries'][invalid] = data['entries'].pop('vite')
            path.write_text(json.dumps(data))
            self.data('check', status=1)
            self.data('bundle', invalid, '--out', 'new', status=1)
        self.assertFalse((self.project / 'new').exists())

    def test_malformed_catalog_never_exports(self):
        repo = self.isolated_source()
        catalog = repo / 'library/catalog.json'
        for invalid in ('{"entries": {}, "entries": {}}', '[]', '{'):
            catalog.write_text(invalid)
            self.data('check', status=1)
        data = json.loads((ROOT / 'library/catalog.json').read_text())
        data['entries']['vite']['limitations'] = None
        catalog.write_text(json.dumps(data))
        self.data('show', 'vite', status=1)
        self.data('bundle', 'vite', '--out', 'new', status=1)
        self.assertFalse((self.project / 'new').exists())

    @unittest.skipIf(sys.platform == 'win32', 'POSIX symbolic links')
    def test_symlinks_are_not_followed(self):
        repo = self.isolated_source()
        target = self.project / 'other'
        target.mkdir()
        (target / 'private.json').write_text('{"dependencies":{"react":"*"}}')
        (self.project / 'package.json').symlink_to(target / 'private.json')
        self.data(status=1)
        (self.project / 'link').symlink_to(target, target_is_directory=True)
        self.data('bundle', '--out', 'link/new', status=1)
        self.assertFalse((target / 'new').exists())
        (repo / 'library/vite/link').symlink_to(target, target_is_directory=True)
        self.data('check', status=1)
        self.data('bundle', 'vite', '--out', 'new', status=1)
        self.assertFalse((self.project / 'new').exists())

    def test_output_never_enters_source_or_creates_missing_parents(self):
        repo = self.isolated_source()
        for out in (repo / 'skills/new', repo / 'library/vite/new', self.project / 'missing/new'):
            self.data('bundle', '--out', out, status=1)
            self.assertFalse(out.exists())
