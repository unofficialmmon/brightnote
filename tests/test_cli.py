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

    def test_discovery_by_task_and_nearby_queries(self):
        queries = json.loads((ROOT / 'evals/discovery.json').read_text())
        for query, expected in queries.items():
            with self.subTest(query=query):
                result = self.data('find', query)['items']
                self.assertEqual([r['id'] for r in result[:1]], [expected])
                self.assertTrue(result[0]['reason'])
        self.assertEqual(self.data('find', 'Pi')['items'], [])
        self.assertNotIn('maven-build', {r['id'] for r in self.data('find', 'UI')['items']})
        self.assertEqual(self.data('find', '권한', '없는기술')['items'], [])
        self.assertIn('vitest', self.data('find', 'vitset')['suggestions'])
        near = self.data('find', '계정전한')
        self.assertEqual(near['items'], [])
        self.assertIn('security-review', near['suggestions'])
        self.assertEqual([r['id'] for r in self.data('find', '계정을 교체 후 저장해줘')['items']],
                         ['security-review', 'data-integrity', 'user-qa'])
        self.assertEqual(self.data('find', '/qa')['items'][0]['id'], 'user-qa')
        self.assertEqual([r['id'] for r in self.data('find', '모바일 QA해줘')['items']], ['user-qa', 'mobile-qa'])
        self.assertIn('security-review', self.invoke('find', '계정', '전환'))
        self.assertEqual(self.data('find', 'user-qa')['items'][0]['kind'], 'role')
        self.assertEqual(self.data('find', 'vite')['items'][0]['kind'], 'technical')

    def test_installed_names_optional_roles_and_common_rules(self):
        for role in self.data('bundle')['skills']:
            with self.subTest(role=role):
                self.assertEqual(self.data('show', 'brightnote-' + role), self.data('show', role))
                self.assertEqual(self.data('find', 'brightnote-' + role)['items'][0]['id'], role)
        self.data('show', 'brightnote-vite', status=2)
        self.data('show', 'brightnote-brightnote-user-qa', status=2)
        common = self.data('show', 'project-decisions.md')['items']
        self.assertEqual(common[0]['body'], (ROOT / 'skills/project-decisions.md').read_text())
        self.assertEqual(common, self.data('show', 'project-decisions')['items'])
        both = self.data('show', '/write', '--with-dependencies')['items']
        self.assertEqual(both, common + self.data('show', '/write')['items'])
        optional = self.data('find', '--optional')['items']
        ids = {x['id'] for x in optional}
        available = {p.parent.name for p in ROOT.glob('*-skills/*/SKILL.md')}
        self.assertEqual(ids, available)
        self.assertTrue({'mockup-rounds', 'release-verification', 'docs-reorg'} <= ids)
        self.assertEqual(self.data('check', '--optional')['optional'], len(ids))
        self.assertFalse(ids.intersection(self.data('bundle')['skills']))
        for item in optional:
            self.assertEqual(item['kind'], 'optional')
            body = self.data('show', item['id'])['items'][0]
            self.assertEqual(body['body'], (ROOT / body['path']).read_text())
        self.data('bundle', 'release-verification', status=2)
        self.data('show', 'docs-reorg', '../docs-upkeep/SKILL.md', status=2)

    def test_discovery_handles_follow_up_wording_without_dropping_unknown_terms(self):
        for phrase, first in [
            ('계정 전환 뒤 저장', 'security-review'),
            ('계정이 바뀐 뒤 저장', 'security-review'),
            ('계정 전환 시 저장', 'security-review'),
            ('뒤로가기를 확인해 줘', 'user-qa'),
            ('승인 시안과 비교해 줄래요?', 'visual-review'),
            ('모바일 사용성', 'usability-review'),
            ('오프라인 저장', 'data-integrity'),
        ]:
            with self.subTest(phrase=phrase):
                rows = self.data('find', phrase)['items']
                self.assertEqual([r['id'] for r in rows[:1]], [first])
        self.assertEqual(self.data('find', '권한 없는기술 검토')['items'], [])

    def test_scoped_project_discovery_and_mobile_example(self):
        for d in ('apps/mobile', 'server', 'old', 'node_modules', '.git', 'deep/a/b'):
            child = self.project / d
            child.mkdir(parents=True)
            (child / 'Cargo.toml').touch()
        (self.project / 'server/main.py').touch()
        mobile = self.project / 'apps/mobile'
        (mobile / 'package.json').write_text(json.dumps({
            'dependencies': {'react': '19', 'react-native': '*', 'expo': '*'}}))
        if sys.platform != 'win32':
            (self.project / 'mirror').symlink_to(mobile, target_is_directory=True)
        self.assertEqual(self.data()['suggestions'], [])
        self.assertIn('main.py', self.invoke('suggest', 'server'))
        found = self.data('suggest', '--depth', '2', '--exclude', 'old')['suggestions']
        self.assertEqual({x['directory'] for x in found}, {'apps/mobile', 'server'})
        self.assertEqual({x['id'] for x in found if x['directory'] == 'server'}, {'rust-skills', 'python-code-style'})
        ids = {x['id'] for x in found if x['directory'] == 'apps/mobile'}
        self.assertTrue({'accessibility-react-native', 'expo-native-ui', 'expo-design-system'} <= ids)
        self.assertNotIn('vercel-react-best-practices', ids)
        self.assertIn('brightnote show expo', self.invoke('suggest', mobile))
        self.data('suggest', '--depth', '15', status=2)
        self.assertIn('vercel-react-best-practices', self.invoke('suggest', self.web_project()))

    def test_map_and_browser_clues_do_not_execute_project_files(self):
        (self.project / 'package.json').write_text('{"dependencies":{"react-kakao-maps-sdk":"*"}}')
        (self.project / 'playwright.config.ts').write_text('throw new Error("should not run")')
        found = {row['id']: row['reason'] for row in self.data('suggest')['suggestions']}
        self.assertIn('react-kakao-maps-sdk', found['kakao-maps'])
        self.assertIn('playwright.config.ts', found['playwright-cli'])
        self.assertIn('호스트 등록 주의', found['playwright-cli'])

    def web_project(self):
        folder = self.project / 'web'
        folder.mkdir()
        (folder / 'package.json').write_text('{"dependencies":{"react":"19","react-dom":"19","react-native":"*"}}')
        return folder

    def test_inspect_role_description_and_link_groups(self):
        found = self.data('find', '--details', '권한')['items'][0]
        self.assertTrue(found['description'].startswith('“접근 권한이 유지돼?”'))
        self.assertIn('접근 권한이 유지돼', self.invoke('find', '--details', '권한'))
        self.assertEqual(len(self.data('find', '--optional', '--details')['items']), 15)
        references = self.data('check', '--references')['references']
        self.assertIn('web-accessibility', references['links']['user-qa'])
        self.assertIn('regression-proof', references['links']['data-integrity'])
        self.assertTrue(any({'user-qa', 'web-accessibility', 'regression-proof', 'data-integrity'} <= set(row)
                            for row in references['cycles']))
        self.assertNotIn('references', self.data('check'))

    def test_task_and_explicit_source_only_reorder_or_add_observed_tools(self):
        (self.project / 'package.json').write_text('{"dependencies":{"expo":"52","react":"18"}}')
        source = self.project / 'src/map.tsx'
        source.parent.mkdir()
        source.write_text("import { Map } from 'react-kakao-maps-sdk';\nconst key = 'private';")
        self.assertNotIn('kakao-maps', self.invoke('suggest', '--task', 'ui'))
        args = ('suggest', '--task', 'ui', '--source', 'src/map.tsx')
        self.assertNotIn('private', self.invoke(*args))
        self.assertIn('본문·제약 보기: brightnote show expo-native-ui', self.invoke(*args))
        results = self.data(*args)['suggestions']
        self.assertEqual(results[0]['id'], 'expo-native-ui')
        self.assertIn('src/map.tsx', next(row['reason'] for row in results if row['id'] == 'kakao-maps'))
        self.assertNotIn('vercel-react-best-practices', [row['id'] for row in results])
        self.assertEqual(self.data('suggest', '--task', 'accessibility')['suggestions'][0]['id'],
                         'accessibility-react-native')
        for name in ('../map.tsx', '.env', str(source), 'src/fake.ts'):
            self.data('suggest', '--source', name, status=2)
        (self.project / 'copy').symlink_to(source.parent, target_is_directory=True)
        self.data('suggest', '--source', 'copy/map.tsx', status=2)

    def test_mixed_personal_export_and_doctor_use_the_same_inventory(self):
        args = ('--with-technical', 'vite', '--with-technical', 'api-contract')
        out = self.project / 'mixed'
        result = self.data('bundle', '--namespaced', *args, '--out', out)
        self.assertEqual(result['skills'][-2:], ['vite', 'api-contract'])
        self.assertIn('brightnote-user-qa', result['skills'])
        self.assertEqual((out / 'vite/SKILL.md').read_bytes(), (ROOT / 'library/vite/SKILL.md').read_bytes())
        self.assertEqual(self.data('doctor', out, *args)['matched'], result['files'])
        (out / 'api-contract/SKILL.md').write_text('changed')
        self.assertEqual(self.data('doctor', out, *args, status=1)['changed'], ['api-contract/SKILL.md'])
        self.data('doctor', out, *args, '--technical', 'vite', status=2)
        self.data('bundle', *args, status=2)
        self.data('bundle', '--namespaced', *args, '--with-technical', 'vite', status=2)
        for name in ('shadcn', 'playwright-cli'):
            error = self.data('bundle', '--namespaced', *args, '--with-technical', name, '--out', 'bad', status=2)
            self.assertIn(name, error['error'])
            self.assertFalse((self.project / 'bad').exists())

    def test_nearest_root_and_versions_do_not_search_siblings_or_follow_links(self):
        src = self.project / 'web/src/pages'
        src.mkdir(parents=True)
        package = self.project / 'web/package.json'
        package.write_text(json.dumps({'dependencies': {'vite': '^6.1.0', 'react': 'https://secret@invalid'}}))
        (self.project / 'Cargo.toml').touch()
        modules = package.parent / 'node_modules'
        (modules / 'vite').mkdir(parents=True)
        (modules / 'vite/package.json').write_text('{"name":"vite","version":"6.1.1"}')
        (modules / 'react').symlink_to(modules / 'vite', target_is_directory=True)
        self.assertFalse(self.data('suggest', src, '--parents', '1')['suggestions'])
        args = ('suggest', src, '--parents', '3', '--details')
        result = self.data(*args)
        self.assertNotIn('secret', self.invoke(*args))
        self.assertEqual({item['id'] for item in result['suggestions']}, {'vite', 'vercel-react-best-practices'})
        self.assertEqual({item['directory'] for item in result['suggestions']}, {'../..'})
        self.assertEqual(result['versions']['../..']['vite'], {'declared': '^6.1.0', 'installed': '6.1.1'})
        self.assertEqual(result['versions']['../..']['react'], {'declared': None, 'installed': None})
        self.assertNotIn('versions', self.data('suggest', package.parent))
        self.data(*args, '--depth', '2', status=2)
        (src.parent / '.git').mkdir()
        self.assertFalse(self.data(*args)['suggestions'])

    def test_desktop_clues_are_not_unrelated_skill_recommendations(self):
        folder = self.project / 'src-tauri'
        folder.mkdir()
        (folder / 'tauri.conf.json').touch()
        (folder / 'Cargo.toml').write_text(
            '[dependencies]\nlocal = { package="rusqlite", version="0.3" }\n'
            '[target.windows.dependencies]\nwebview2-com="0.2"\nwindows="0.1"\n')
        args = ('suggest', '--depth', '1', '--details')
        result = self.data(*args)
        self.assertEqual([row['id'] for row in result['suggestions']], ['rust-skills'])
        self.assertEqual(set(result['clues']['src-tauri']), {'Tauri', 'SQLite', 'WebView2', 'Windows API'})
        self.assertIn('WebView2', self.invoke(*args))
        (folder / 'Cargo.toml').write_text('[invalid')
        self.assertIn('Tauri', self.data(*args)['clues']['src-tauri'])
        self.assertNotIn('clues', self.data('suggest', folder))

    def test_doctor_identifies_drift_without_repair(self):
        out = self.project / 'personal'
        saved = self.data('bundle', '--namespaced', '--out', out)
        self.assertEqual(self.data('doctor', out)['matched'], saved['files'])
        changed = out / 'brightnote-lean-code/SKILL.md'
        changed.write_text('personal')
        (out / 'project-decisions.md').unlink()
        (out / 'user-qa').mkdir()
        if sys.platform != 'win32':
            (out / 'brightnote-tech-docs').rename(out / 'copy')
            (out / 'brightnote-tech-docs').symlink_to('copy', target_is_directory=True)
        result = self.data('doctor', out, status=1)
        self.assertIn('brightnote-lean-code/SKILL.md', result['changed'])
        self.assertIn('project-decisions.md', result['missing'])
        self.assertIn('user-qa', result['unexpected'])
        if sys.platform != 'win32':
            self.assertIn('brightnote-tech-docs/SKILL.md', result['unsafe'])
        self.assertEqual(changed.read_text(), 'personal')
        self.assertFalse((out / 'project-decisions.md').exists())

    def test_doctor_compares_selected_technical_copy(self):
        folder = self.project / 'vite'
        shutil.copytree(ROOT / 'library/vite', folder)
        self.assertTrue(self.data('doctor', '.', '--technical', 'vite')['source']['revision'])
        (folder / 'SKILL.md').write_text('personal version')
        (folder / 'extra').touch()
        result = self.data('doctor', '.', '--technical', 'vite', status=1)
        self.assertEqual(result['changed'], ['SKILL.md'])
        self.assertEqual(result['unexpected'], ['extra'])
        self.assertNotIn('personal version', str(result))
        self.data('doctor', '--technical', 'vite', status=2)

    def test_alias_must_point_to_a_default_role(self):
        repo = self.isolated_source()
        aliases = json.loads((repo / 'pi/aliases.json').read_text())
        for roles in (['missing'], ['user-qa', 'user-qa'], ['mockup-rounds'], [], 'user-qa'):
            (repo / 'pi/aliases.json').write_text(json.dumps({**aliases, '/qa': roles}))
            self.assertIn('aliases.json', self.data('check', status=1)['error'])
        (repo / 'pi/aliases.json').write_text(json.dumps({}))
        self.assertIn('aliases.json', self.data('check', status=1)['error'])

    def test_invalid_header_and_reference_links_are_rejected(self):
        repo = self.isolated_source()
        source = repo / 'skills/user-qa/SKILL.md'
        original = source.read_text()
        body = original.split('---\n', 2)[2]
        for invalid in ('description:', 'description: >-', 'description: ""', 'description: # comment',
                        'description: ok\nname: other', 'description: ok\ndescription: other'):
            with self.subTest(invalid=invalid):
                source.write_text(f'---\nname: user-qa\n{invalid}\n---\n{body}')
                self.data('check', status=1)
        for bad in ('[broken][ref]\n[ref]: ../missing/SKILL.md', '[broken][missing]', '[missing][]'):
            with self.subTest(bad=bad):
                source.write_text(original + '\n' + bad + '\n')
                self.data('check', status=1)
        source.write_text(original + '\n[QA][Other]\n[other]: ../data-integrity/SKILL.md "record"\n')
        self.data('check')
        self.data('bundle', '--namespaced', '--out', 'new')
        result = (self.project / 'new/brightnote-user-qa/SKILL.md').read_text()
        self.assertIn('[other]: ../brightnote-data-integrity/SKILL.md', result)

    @unittest.skipIf(sys.platform == 'win32', 'POSIX file size limit')
    def test_interrupted_export_leaves_no_partial_output(self):
        limit = (ROOT / 'skills/project-decisions.md').stat().st_size
        command = ('import resource,runpy,sys; resource.setrlimit(resource.RLIMIT_FSIZE,'
                   f'({limit},{limit})); sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name="__main__")')
        result = subprocess.run([sys.executable, '-IB', '-c', command, self.cli, 'bundle', '--out', 'out', '--json'],
                                cwd=self.project, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn('error', json.loads(result.stderr))
        self.assertEqual(list(self.project.iterdir()), [])
        self.data('bundle', '--out', 'out')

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

    def test_suggestions_flag_constraints_without_changing_the_evidence(self):
        (self.project / 'package.json').write_text(json.dumps({
            'dependencies': {'fastify': '*', '@testing-library/react': '*', 'react': '*'},
        }))
        (self.project / 'Package.swift').touch()
        rows = self.data()['suggestions']
        self.assertEqual(rows, self.data('suggest')['suggestions'])
        self.assertEqual({row['id']: (row['conditional'], row['has_limitations']) for row in rows}, {
            'fastify-best-practices': (False, False), 'react-testing': (True, True),
            'swift-testing-expert': (True, True), 'vercel-react-best-practices': (False, True),
        })
        output = self.invoke('suggest')
        self.assertRegex(output, r'swift-testing-expert +Package.swift \[조건부\]')
        self.assertIn('→ react [제약 있음]', output)
        self.assertIn('→ fastify\n', output)
        self.assertIn('brightnote show react-testing', output)

    def test_react_query_requires_direct_evidence_and_flags_the_web_scope(self):
        manifest = self.project / 'package.json'
        deps = {'@tanstack/query-core': '5', '@tanstack/vue-query': '5', 'react-query': '3'}
        manifest.write_text(json.dumps({'dependencies': deps}))
        self.assertEqual(self.data('suggest')['suggestions'], [])
        deps['@tanstack/react-query'] = '^5.104.0'
        manifest.write_text(json.dumps({'dependencies': deps}))
        self.assertEqual(self.data('suggest')['suggestions'], [{
            'id': 'tanstack-query', 'reason': 'package.json → dependencies → @tanstack/react-query',
            'conditional': True, 'has_limitations': True,
        }])
        self.assertIn('[조건부]', self.invoke('suggest'))

    def test_query_suggestions_follow_direct_app_and_web_evidence(self):
        manifest = self.project / 'package.json'
        for packages, expected in [
            (['expo'], set()),
            (['react-native', '@tanstack/react-query'], set()),
            (['expo-router', '@tanstack/react-query'], {'expo-data-fetching'}),
            (['expo', 'react-native', '@tanstack/react-query'], {'expo-data-fetching'}),
            (['expo', 'react-dom', '@tanstack/react-query'], {'expo-data-fetching', 'tanstack-query'}),
            (['react-native', 'react-native-web', '@tanstack/react-query'], {'tanstack-query'}),
        ]:
            with self.subTest(packages=packages):
                manifest.write_text(json.dumps({
                    'dependencies': {packages[0]: '*'},
                    'devDependencies': dict.fromkeys(packages[1:], '*'),
                }))
                rows = {row['id']: row for row in self.data('suggest')['suggestions']}
                self.assertEqual(rows.keys() & {'tanstack-query', 'expo-data-fetching'}, expected)
                if 'expo-data-fetching' in rows:
                    reason = rows['expo-data-fetching']['reason']
                    self.assertIn('dependencies → ' + packages[0], reason)
                    self.assertIn('devDependencies → @tanstack/react-query', reason)
                    self.assertIn('brightnote show expo-data-fetching', self.invoke('suggest'))

    def test_pom_suggests_only_what_the_project_declares(self):
        (self.project / 'pom.xml').write_text("""<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <parent><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-parent</artifactId></parent>
  <dependencyManagement><dependencies><dependency>
    <groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-batch</artifactId>
  </dependency></dependencies></dependencyManagement>
  <dependencies>
    <dependency><groupId>org.mybatis.spring.boot</groupId><artifactId>mybatis-spring-boot-starter</artifactId></dependency>
    <dependency><groupId> org.springframework.boot </groupId><artifactId>spring-boot-starter-security</artifactId></dependency>
    <dependency><groupId>org.testcontainers</groupId><artifactId>postgresql</artifactId></dependency>
    <!-- <dependency><groupId>com.tngtech.archunit</groupId><artifactId>archunit</artifactId></dependency> -->
  </dependencies>
  <profiles><profile><build><plugins><plugin>
    <groupId>org.mybatis.generator</groupId><artifactId>mybatis-generator-maven-plugin</artifactId>
  </plugin></plugins></build></profile></profiles>
</project>""")
        self.assertEqual({x['id']: x['reason'] for x in self.data()['suggestions']}, {
            'maven-build': 'pom.xml',
            'spring-boot': 'pom.xml → parent → spring-boot-starter-parent',
            'mybatis': 'pom.xml → dependencies → mybatis-spring-boot-starter',
            'spring-security': 'pom.xml → dependencies → spring-boot-starter-security',
            'mybatis-generator': 'pom.xml → profiles → mybatis-generator-maven-plugin',
        })

    def test_pom_without_known_dependencies_or_readable_xml_still_suggests_maven(self):
        for raw, reason in (
            (b'<project><dependencies><dependency><groupId>junit</groupId></dependency></dependencies></project>', 'pom.xml'),
            (b'<project><dependencies>', 'pom.xml (의존성을 읽지 못함)'),
            ('<?xml version="1.0" encoding="EUC-KR"?><project><name>주문</name></project>'.encode('euc-kr'),
             'pom.xml (의존성을 읽지 못함)'),
        ):
            with self.subTest(raw=raw):
                (self.project / 'pom.xml').write_bytes(raw)
                self.assertEqual([(x['id'], x['reason']) for x in self.data()['suggestions']], [('maven-build', reason)])

    def test_invalid_manifest_and_directory(self):
        self.data('suggest', 'missing', status=1)
        for raw in ('{', '[]', '{"dependencies": "react"}', '{"devDependencies":null}'):
            (self.project / 'package.json').write_text(raw)
            self.assertIn('package.json', self.data(status=1)['error'])

    def test_find_and_read(self):
        all_items = self.data('find')['items']
        self.assertEqual(len({x['id'] for x in all_items}), 84)
        self.assertEqual(self.data('find', 'nothing-here')['items'], [])
        self.assertIn('react-testing', self.invoke('find', 'ReAcT'))
        self.assertIn('change-plan', self.invoke('find', '계획'))
        show = json.loads(self.invoke('--json', 'show', 'mybatis'))['items'][0]
        self.assertEqual(show['body'], (ROOT / 'library/mybatis/SKILL.md').read_text())
        self.assertEqual(show['license'], 'MIT')
        self.assertTrue(show['repository'])
        self.assertIn('react-testing', self.invoke('show', 'react-testing'))

    def test_show_reaches_the_files_a_body_points_to(self):
        folder = ROOT / 'library/vitest'
        shown = self.data('show', 'vitest')['items'][0]
        self.assertEqual(set(shown['attachments']), {
            str(path.relative_to(folder)) for path in folder.rglob('*') if path.is_file()
        } - {'SKILL.md', shown['license_file']})
        page = 'references/core-config.md'
        self.assertIn(page, shown['body'])
        for spelling in (page, './' + page):
            with self.subTest(spelling=spelling):
                item = self.data('show', 'vitest', spelling)['items'][0]
                self.assertEqual((item['id'], item['file']), ('vitest', page))
                self.assertEqual(item['body'], (folder / page).read_text())
        output = self.invoke('show', 'vitest', page)
        self.assertIn((folder / page).read_text(), output)
        self.assertIn('brightnote show vitest\n', output)
        self.assertRegex(self.invoke('show', 'vitest'), r'brightnote show vitest references/\S+\.md')
        self.assertNotIn('딸린 파일', self.invoke('show', 'mybatis'))
        self.assertNotIn('딸린 파일', self.invoke('show', 'lean-code'))
        self.assertEqual(list(self.project.iterdir()), [])

    def test_show_rejects_files_outside_the_chosen_skill(self):
        (self.project / 'local.md').write_text('project file')
        for args in (('vitest', '../vite/SKILL.md'), ('vitest', '/etc/hosts'), ('vitest', 'local.md'),
                     ('vitest', 'references'), ('vitest', ''), ('lean-code', 'SKILL.md'), ('/write', 'SKILL.md')):
            with self.subTest(args=args):
                self.data('show', *args, status=2)
        self.assertIn('references/core-config.md',
                      self.data('show', 'vitest', 'references/core-confg.md', status=2)['error'])
        image = 'references/images/bundle-treemap-source-map-explorer.png'
        self.assertIn(image, self.data('show', 'react-native-best-practices', image, status=1)['error'])

    def test_find_drops_version_numbers_only_when_nothing_matches(self):
        for query in ('spring boot 4', 'Spring Boot v4.1.1', 'spring boot 4.x'):
            with self.subTest(query=query):
                result = self.data('find', query)
                self.assertEqual([row['id'] for row in result['items']], ['spring-boot'])
                self.assertEqual(result['ignored'], [query.split()[-1].casefold()])
        self.assertIn('4', self.invoke('find', 'spring boot 4').splitlines()[0])
        exact = self.data('find', 'navigation 3')
        self.assertEqual(([row['id'] for row in exact['items']], exact['ignored']), (['navigation-3'], []))
        for query in ('nothing-here 4', '99.9'):
            with self.subTest(query=query):
                self.assertEqual(self.data('find', query), {'items': [], 'ignored': []})

    def test_vitest_beta_source_is_flagged_before_use(self):
        (self.project / 'package.json').write_text('{"devDependencies":{"vitest":"^4.0.18"}}')
        self.assertIn('vitest [제약 있음]', self.invoke('suggest'))
        self.assertRegex(self.invoke('show', 'vitest').split('---')[0], r'5\.x.*4\.x')

    def test_implementation_role_connects_only_to_bundled_checks(self):
        name = 'production-quality'
        self.assertIn(f'`brightnote-{name}`', (ROOT / 'instructions/global.md').read_text())
        self.assertIn(f'](skills/{name}/SKILL.md)', (ROOT / 'AGENTS.md').read_text())
        for query in ('기능 구현', '프로덕션 품질', '프로덕션급 앱', '앱 기능 추가'):
            self.assertEqual([row['id'] for row in self.data('find', query)['items']], [name])
        body = self.data('show', name)['items'][0]['body']
        self.assertEqual(body, (ROOT / 'skills' / name / 'SKILL.md').read_text())
        out = self.project / 'personal'
        self.data('bundle', '--namespaced', '--out', out)
        personal = (out / f'brightnote-{name}/SKILL.md').read_text()
        for role in ('debugging', 'ui-benchmark', 'user-qa', 'web-accessibility', 'regression-proof',
                     'security-review', 'data-integrity', 'performance'):
            self.assertIn(f'](../{role}/SKILL.md)', body)
            self.assertIn(f'](../brightnote-{role}/SKILL.md)', personal)
        self.assertNotIn(name, {x['id'] for x in self.data('find', '코드 검토')['items']})
        self.assertNotIn(name, {x['id'] for x in self.data('show', '/qa')['items']})

    def test_core_roles_are_available_by_task_and_by_id(self):
        roles = self.data('bundle')['skills']
        for name, queries in {
            'change-plan': ('변경 계획', '제품 문제', '문제 정의', '사용자 요구', '요구사항 분석',
                            '마이그레이션 계획', 'migration', '스키마 변경', '데이터 이전', '백필',
                            '버전 업그레이드', '의존성 업데이트', '신구 버전', '배포 순서', '전환 계획', '롤백'),
            'ui-benchmark': ('UI 완성도', '화면 개선', '디자인 가이드라인', '디자인 검토',
                             '정보 위계', '정보 밀도', '반응형 디자인', '표 디자인', '카드 배치'),
            'user-qa': ('사용자 과업', '화면 QA', 'UI QA', '실사용 검증', '화면 깨짐', '긴 이름',
                        '좁은 화면', '빈 상태', '부분 응답', '다국어 QA'),
            'research': ('기술 조사', '기술 선정', '기술 선택', '대안 비교', '라이브러리 비교',
                         '도입 검토', '도입 비용', '버전 지원', '버전 호환', '라이선스', '유지보수'),
            'architecture': ('도메인 모델링', '업무 용어', '업무 규칙', '상태 전이', '모듈 경계',
                             '모듈 책임', '구조 검토', '아키텍처 설계', '설계 논의', '공통화', '공통 라이브러리',
                             '공유 스키마', '다른 서비스 영향', '소비자 영향', '모듈 리팩토링'),
            'performance': ('병목', '느려짐', '성능 측정', '성능 저하', '응답 시간', '속도 개선', 'API 지연',
                            '처리량', 'CPU', 'I/O', '메모리 사용량', '메모리 누수', '프로파일링',
                            '벤치마크', '쿼리 성능'),
            'web-accessibility': ('웹 접근성', '웹 접근성 검토', '웹 접근성 점검', '웹 접근성 검사', 'a11y',
                                  'WCAG 2.2', 'WAI-ARIA', '키보드 탐색', '키보드 조작', '탭 이동',
                                  '스크린 리더', '스크린리더', '색상 대비', '대체 텍스트',
                                  '웹 포커스', '모달 포커스', '모달 포커스 복귀', '리플로우'),
            'debugging': ('디버깅', '버그 재현', '원인 추적', '운영 장애', '운영 가시성', '관측성',
                          '관측 가능성', 'observability', '로그 분석', '운영 지표', '모니터링', '계측 설계',
                          '분산 추적', '트레이스', '트레이싱', '장애 알림'),
            'regression-proof': ('회귀 테스트', '회귀 검사', '회귀 증거', '테스트 설계', '통합 테스트',
                                 'Mock', '리팩토링 테스트', '동작 보존'),
            'data-integrity': ('데이터 정합성', '동시성', '동시 실행', '경쟁 상태',
                               '중복 요청', '중복 처리', '부분 실패'),
            'lean-code': ('리뷰 의견', '리뷰 피드백', '리뷰 코멘트', '리뷰 검증', '리뷰 대응',
                          '주석 점검', '저장소 감사', '코드 검토'),
            'security-review': ('보안 검토', '보안 리뷰'),
            'tech-docs': ('기술 문서', '문서 일관성', '용어 통일', 'README', '사용법', 'PR 설명', '인계문'),
            'natural-writing': ('한국어 교정', '문장 편집', '문장 다듬기', '맞춤법 검사', '띄어쓰기',
                                '번역투', '문체', 'AI 말투'),
            'intake': ('브리프 합의', '기획 검토', '완료 기준', '인수 기준'),
            'workflow': ('승인본 실행', '독립 검토', '인수 확인'),
        }.items():
            for query in queries:
                with self.subTest(query=query):
                    self.assertEqual([row['id'] for row in self.data('find', query)['items']], [name])
            with self.subTest(role=name):
                shown = self.data('show', name)['items'][0]
                self.assertEqual(shown['body'], (ROOT / 'skills' / name / 'SKILL.md').read_text())
                self.assertIn(name, roles)

    def test_find_by_task_filters_candidates_without_guessing_the_stack(self):
        for query, expected in {
            '코드 리뷰': {'lean-code', 'nestjs-best-practices'}, 'NestJS 리뷰': {'nestjs-best-practices'},
            '용어': {'architecture', 'tech-docs'}, '업무 용어': {'architecture'},
            '문서': {'tech-docs', 'storybook'}, 'UI 문서화': {'storybook'},
            '마이그레이션': {'change-plan', 'mariadb-features'},
            'DB 마이그레이션': {'change-plan', 'mariadb-features'},
            'Oracle 마이그레이션': {'mariadb-features'}, '배치 재시작': {'spring-batch'},
            '비교': {'research', 'ui-benchmark'}, '디자인 비교': {'ui-benchmark'},
            '반응형 레이아웃': {'ui-benchmark', 'expo-native-ui', 'flutter-build-responsive-layout'},
            'Flutter 반응형': {'flutter-build-responsive-layout'},
            '다국어': {'user-qa', 'i18next'}, '부분 실패': {'data-integrity'},
            '성능 분석': {'performance', 'jetpack-compose-performance'},
            'Compose 성능 분석': {'jetpack-compose-performance'},
            '성능 최적화': {'performance', 'vercel-react-best-practices'},
            '리액트 성능 최적화': {'vercel-react-best-practices'},
            '쿼리 최적화': {'performance', 'mariadb-query-optimization', 'supabase-postgres-best-practices'},
            '쿼리 튜닝': {'mariadb-query-optimization', 'supabase-postgres-best-practices'},
            '페이징': {'mariadb-query-optimization'},
            '동적 쿼리': {'mybatis', 'mybatis-dynamic-sql'},
            '리팩토링': {'architecture', 'regression-proof'},
            '모듈 설계': {'architecture', 'nestjs-best-practices'},
            'NestJS 모듈 설계': {'nestjs-best-practices'},
            '모듈 분리': {'architecture', 'android-clean-architecture'},
            '의존 방향': {'architecture', 'android-clean-architecture', 'archunit'},
            '순환 참조': {'architecture', 'archunit'}, 'Java 의존 방향': {'archunit'},
            '단위 테스트': {'regression-proof', 'swift-testing-expert', 'vitest'},
            'Vitest 단위 테스트': {'vitest'},
            'API 계약': {'api-contract'}, '하위 호환': {'api-contract'},
            '멱등성': {'data-integrity', 'api-contract'}, 'API 멱등성': {'api-contract'},
            '트랜잭션': {'data-integrity', 'jpa-patterns'}, 'JPA 트랜잭션': {'jpa-patterns'},
            '재시도': {'data-integrity', 'api-contract', 'expo-data-fetching'},
            'React Query': {'expo-data-fetching', 'tanstack-query'},
            'web React Query': {'tanstack-query'}, 'Expo 캐시': {'expo-data-fetching'},
            'TanStack Query': {'tanstack-query'}, 'cache': {'tanstack-query'},
            '리액트 쿼리': {'tanstack-query'}, '캐시 무효화': {'tanstack-query'},
            'useMutation': {'tanstack-query'}, 'invalidateQueries': {'tanstack-query'},
            'rerender': {'react-testing'}, 'ESLint': {'lean-code'},
            '생성 코드': {'generated-code'}, 'Security spring': {'spring-security'},
            'Mapper XML': {'mybatis'}, '동적 SQL': {'mybatis', 'mybatis-dynamic-sql'},
            'SQL DSL': {'mybatis-dynamic-sql'}, 'MBG': {'mybatis-generator'},
            '마리아DB 쿼리 최적화': {'mariadb-query-optimization'},
            'EXPLAIN': {'mariadb-query-optimization', 'supabase-postgres-best-practices'},
            'Redis 연결': {'redis-connections'},
            '접근성': {'web-accessibility', 'accessibility-react-native', 'react-testing'},
            'accessibility': {'web-accessibility', 'accessibility-react-native'},
            '접근성 native': {'accessibility-react-native'}, 'axe 접근성': {'react-testing'},
            'mybatis': {'mybatis', 'mybatis-dynamic-sql', 'mybatis-generator'},
        }.items():
            with self.subTest(query=query):
                self.assertEqual({row['id'] for row in self.data('find', query)['items']}, expected)
        self.assertEqual(self.data('find', 'Mapper', 'XML'), self.data('find', '  mapper  xml '))
        self.assertEqual(self.data('suggest')['suggestions'], [])
        self.assertEqual(list(self.project.iterdir()), [])

    def test_find_shows_task_and_flags_without_replacing_original_limitations(self):
        entries = json.loads((ROOT / 'library/catalog.json').read_text())['entries']
        rows = {row['id']: row for row in self.data('find')['items']}
        for name, entry in entries.items():
            with self.subTest(name=name):
                self.assertRegex(rows[name].get('summary', ''), '[가-힣]')
                self.assertEqual(rows[name]['conditional'], entry.get('conditional', False))
                self.assertEqual(rows[name]['has_limitations'], bool(entry.get('limitations')))
        self.assertIn('[조건부]', self.invoke('find', 'react-testing'))
        limited = self.invoke('find', 'python-type-safety')
        self.assertIn('[제약 있음]', limited)
        self.assertIn('brightnote show', limited)
        self.assertNotIn('brightnote show', self.invoke('find', 'Mapper XML'))
        self.assertIn('[조건부]', self.invoke('show', 'react-testing'))
        shown = self.data('show', 'react-testing')['items'][0]
        self.assertEqual(shown['limitations'], entries['react-testing']['limitations'])
        self.assertTrue(any(isinstance(note, dict) for note in shown['limitations']))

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
        self.assertEqual((report['roles'], report['technical'], report['files']), (17, 67, 881))

    def test_bundle_preview_export_and_no_overwrite(self):
        self.assertEqual(len(self.data('bundle')['skills']), 17)
        preview = self.data('bundle', 'vite', 'rust-skills')
        self.assertIsNone(preview['out'])
        self.assertEqual(len(preview['skills']), 19)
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

    def test_bundle_warns_about_host_directives_without_rewriting_sources(self):
        ids = ('shadcn', 'playwright-cli', 'rust-skills')
        expected = {'shadcn': ['allowed-tools', 'dynamic-shell'], 'playwright-cli': ['allowed-tools']}
        preview = json.loads(self.invoke('--json', 'bundle', *ids))
        self.assertEqual(preview['host_directives'], expected)
        self.assertEqual(preview['conditional'], [])
        self.assertEqual(self.data('bundle', '--namespaced')['host_directives'], {})
        self.assertNotIn('호스트 실행 주의', self.invoke('bundle', 'rust-skills'))
        self.assertIn('호스트 실행 주의', self.invoke('bundle', 'playwright-cli'))
        self.assertEqual(list(self.project.iterdir()), [])
        out = self.project / 'reference'
        saved = self.data('bundle', *ids, '--out', out)
        self.assertEqual(saved['host_directives'], expected)
        self.invoke('bundle', *ids, '--out', out, status=1)
        for name in ids:
            source = ROOT / 'library' / name / 'SKILL.md'
            self.assertEqual((out / name / 'SKILL.md').read_bytes(), source.read_bytes())
            self.assertEqual(self.data('show', name)['items'][0]['host_directives'], expected.get(name, []))
        self.assertIn('호스트 실행 주의', self.invoke('show', 'shadcn'))
        message = self.invoke('bundle', *ids, '--out', 'another')
        self.assertIn('shadcn (allowed-tools, dynamic-shell)', message)
        self.assertIn('playwright-cli (allowed-tools)', message)
        self.assertLess(message.index('호스트 실행 주의'), message.index('내보낸 위치'))

    def test_explicit_skill_path_keeps_body_warnings(self):
        for name, path in [('shadcn', 'SKILL.md'), ('playwright-cli', './SKILL.md'),
                           ('tanstack-query', 'SKILL.md')]:
            with self.subTest(name=name):
                standard = self.data('show', name)['items'][0]
                explicit = self.data('show', name, path)['items'][0]
                self.assertEqual(explicit.pop('file'), 'SKILL.md')
                self.assertEqual(explicit.get('host_directives'), standard['host_directives'])
                self.assertEqual(explicit, standard)
                header = self.invoke('show', name, path).split('---', 1)[0]
                self.assertEqual('호스트 실행 주의' in header, bool(standard['host_directives']))

    def test_query_reference_is_opt_in_and_exports_its_own_notice(self):
        name = 'tanstack-query'
        item = self.data('show', name)['items'][0]
        self.assertEqual((item['source'], item['group'], item['host_directives']), ('brightnote', 'web', []))
        self.assertEqual((item['path'], item['license'], item['license_file']),
                         ('library/tanstack-query', 'NOASSERTION', 'NOTICE'))
        self.assertIn('5.104.0', ' '.join(item['limitations']))
        self.assertNotIn(name, self.data('bundle')['skills'])
        out = self.project / 'reference'
        saved = self.data('bundle', name, '--out', out)
        self.assertEqual(saved['conditional'], [name])
        self.assertEqual((out / name / 'SKILL.md').read_text(), item['body'])
        notice = Path(name, item['license_file'])
        self.assertEqual((out / notice).read_bytes(), (ROOT / 'library' / notice).read_bytes())

    def test_react_testing_warns_before_the_unmodified_provider_example(self):
        warning = self.invoke('show', 'react-testing').split('---', 1)[0]
        for term in ('rerender', 'wrapper', 'staleTime'):
            self.assertIn(term, warning)

    def test_web_accessibility_does_not_replace_missing_ecc_skill(self):
        out = self.project / 'react'
        self.data('bundle', 'react-testing', '--out', out)
        source = out / 'react-testing/SKILL.md'
        self.assertEqual(source.read_bytes(), (ROOT / 'library/react-testing/SKILL.md').read_bytes())
        link = '../accessibility/SKILL.md'
        self.assertIn(f']({link})', source.read_text())
        self.assertFalse((source.parent / link).exists())
        self.assertTrue((out / 'web-accessibility/SKILL.md').is_file())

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
        for name in ('brightnote-architecture', 'brightnote-debugging', 'brightnote-data-integrity',
                     'brightnote-performance'):
            body = (out / name / 'SKILL.md').read_text()
            self.assertIn('brightnote-regression-proof', body.split('---', 2)[1])
            self.assertIn('](../brightnote-regression-proof/SKILL.md)', body)
        plan = (out / 'brightnote-change-plan/SKILL.md').read_text()
        self.assertIn('](../brightnote-research/SKILL.md)', plan)
        self.assertIn('](../brightnote-architecture/SKILL.md)', plan)
        self.assertIn('](../brightnote-performance/SKILL.md)', plan)
        self.assertIn('](../brightnote-debugging/SKILL.md)', plan)
        self.assertIn('`spring-batch`', plan)
        diagnosis = (out / 'brightnote-debugging/SKILL.md').read_text()
        self.assertIn('](../brightnote-data-integrity/SKILL.md)', diagnosis)
        performance = (out / 'brightnote-performance/SKILL.md').read_text()
        self.assertIn('](../brightnote-data-integrity/SKILL.md)', performance)
        self.assertIn('`jetpack-compose-performance`', performance)
        intake = (out / 'brightnote-intake/SKILL.md').read_text()
        self.assertIn('](../brightnote-architecture/SKILL.md)', intake)
        self.assertIn('](../brightnote-change-plan/SKILL.md)', intake)
        workflow = (out / 'brightnote-workflow/SKILL.md').read_text()
        self.assertIn('](../brightnote-lean-code/SKILL.md)', workflow)
        research = (out / 'brightnote-research/SKILL.md').read_text()
        self.assertIn('brightnote-change-plan', research.split('---', 2)[1])
        proof = (out / 'brightnote-regression-proof/SKILL.md').read_text()
        self.assertIn('](../brightnote-data-integrity/SKILL.md)', proof)
        self.assertIn('](../brightnote-user-qa/SKILL.md)', proof)
        self.assertIn('`tanstack-query`', proof)
        review = (out / 'brightnote-lean-code/SKILL.md').read_text()
        self.assertIn('](../brightnote-data-integrity/SKILL.md)', review)
        self.assertIn('](../brightnote-performance/SKILL.md)', review)
        self.assertIn('](../brightnote-security-review/SKILL.md)', review)
        self.assertIn('](brightnote-regression-proof/SKILL.md)', (out / 'project-decisions.md').read_text())
        qa = (out / 'brightnote-user-qa/SKILL.md').read_text()
        design = (out / 'brightnote-ui-benchmark/SKILL.md').read_text()
        self.assertIn('brightnote-user-qa', design.split('---', 2)[1])
        self.assertIn('](../brightnote-user-qa/SKILL.md)', design)
        self.assertIn('](../brightnote-natural-writing/SKILL.md)', design)
        for body in (design, qa, review):
            self.assertIn('](../brightnote-web-accessibility/SKILL.md)', body)
        web = (out / 'brightnote-web-accessibility/SKILL.md').read_text()
        self.assertIn('brightnote-user-qa', web.split('---', 2)[1])
        self.assertIn('](../brightnote-user-qa/SKILL.md)', web)
        self.assertIn('`accessibility-react-native`', web)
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

    def test_broken_role_links_stop_check_show_and_export(self):
        repo = self.isolated_source()
        for path, link in [('intake/SKILL.md', '../change-plan/SKILL.md'),
                           ('project-decisions.md', 'regression-proof/SKILL.md')]:
            with self.subTest(path=path):
                source = repo / 'skills' / path
                original = source.read_text()
                self.assertIn(f']({link})', original)
                source.write_text(original.replace(link, link.replace('SKILL.md', 'missing.md')))
                for args in [('check',), ('show', '/plan'), ('bundle', '--namespaced', '--out', 'new')]:
                    error = self.data(*args, status=1)['error']
                    self.assertIn(path, error)
                    self.assertIn('missing.md', error)
                self.assertFalse((self.project / 'new').exists())
                source.write_text(original)
        self.data('check')

    def test_catalog_name_collision_and_path_escape(self):
        repo = self.isolated_source()
        path = repo / 'library/catalog.json'
        for invalid in ('lean-code', 'brightnote-user-qa', 'mockup-rounds', 'project-decisions', '../outside'):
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
        data['entries']['vite']['summary'] = '   '
        catalog.write_text(json.dumps(data))
        self.assertIn('vite', self.data('check', status=1)['error'])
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
