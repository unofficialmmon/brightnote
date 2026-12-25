"""docs-upkeep and docs-reorg: the shared files stay identical, and check_docs.py finds layout violations
and passes a layout that follows the rules."""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
UPKEEP = REPO / 'docs-skills/docs-upkeep'
REORG = REPO / 'docs-skills/docs-reorg'
SHARED = ('references/layout.md', 'references/templates.md', 'LICENSE')
SCRIPT = UPKEEP / 'scripts/check_docs.py'

GOOD = {
    'README.md': '# Demo\n\nSee [documents](docs/README.md).\n',
    'GLOSSARY.md': '# Demo\n\n## Language\n\n**Order**:\nA request to buy.\n_Avoid_: purchase\n',
    'docs/README.md': (
        '# Documents\n\n## How this folder is organized\n\nDefault layout.\n\n'
        '- [Errors](reference/errors.md)\n- [Retry codes](reference/errors.md#retry-codes)\n'
        '- [Setup](guides/local-setup.md)\n- [0001 Use tokens](adr/0001-use-tokens.md)\n'
        '- [0002 Rotate tokens](adr/0002-rotate-tokens.md)\n- [Audit](reports/2026-12-01-audit.md)\n'
        '- Tool-owned: [plans](superpowers/plans/)\n\nGlossary: [terms](../GLOSSARY.md#language)\n'),
    'docs/reference/errors.md': '---\nstatus: current\n---\n\n# Errors\n\n## Retry codes\n\nText.\n',
    'docs/guides/local-setup.md': (
        '---\nstatus: draft\n---\n\n# Local setup\n\nSee [`Retry codes`](../reference/errors.md#retry-codes).\n'
        '\n```sh\n[not a link](missing.md)\n```\n'),
    'docs/adr/0001-use-tokens.md': (
        '---\nstatus: superseded\nsuperseded_by: 0002-rotate-tokens.md\n---\n\n# 0001. Use tokens\n'),
    'docs/adr/0002-rotate-tokens.md': (
        '---\nstatus: accepted\nsupersedes: 0001-use-tokens.md\n---\n\n# 0002. Rotate tokens\n'),
    'docs/reports/2026-12-01-audit.md': '---\nstatus: final\n---\n\n# Audit\n',
    'docs/superpowers/plans/2026-12-02-whatever.md': '# Tool output without frontmatter\n',
}


def run(root: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, '-I', str(SCRIPT), str(root), *extra],
                          capture_output=True, text=True, check=False, timeout=10)


class SharedFilesTests(unittest.TestCase):
    def test_checker_has_one_source_and_a_relative_link(self):
        link = REORG / 'scripts/check_docs.py'
        target = '../../docs-upkeep/scripts/check_docs.py'
        self.assertFalse(SCRIPT.is_symlink())
        if link.is_symlink():
            self.assertEqual(link.readlink().as_posix(), target)
            self.assertTrue(link.samefile(SCRIPT))
        else:
            # Git can check out symlinks as plain text with core.symlinks=false.
            self.assertEqual(link.read_bytes(), target.encode())

    def test_shared_files_are_identical(self):
        for rel in SHARED:
            with self.subTest(rel=rel):
                self.assertEqual((UPKEEP / rel).read_bytes(), (REORG / rel).read_bytes())


class CheckDocsTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        for rel, text in GOOD.items():
            path = self.root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding='utf-8')

    def tearDown(self):
        self.tempdir.cleanup()

    def write(self, rel: str, text: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')

    def assert_error(self, message: str, *extra: str) -> None:
        result = run(self.root, *extra)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn(message, result.stdout)

    def test_layout_that_follows_the_rules_passes(self):
        result = run(self.root, '--skip', 'superpowers')
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('checked 6 documents: 0 errors', result.stdout)

    def test_standalone_docs_reorg_checks_valid_and_broken_links(self):
        with tempfile.TemporaryDirectory() as folder:
            standalone = Path(folder) / 'docs-reorg'
            shutil.copytree(REORG, standalone)
            checker = standalone / 'scripts/check_docs.py'
            if not (REORG / 'scripts/check_docs.py').is_symlink():
                shutil.copyfile(SCRIPT, checker)
            self.assertFalse(checker.is_symlink())
            self.assertEqual(checker.read_bytes(), SCRIPT.read_bytes())
            for broken in (False, True):
                if broken:
                    self.write('README.md', '[broken](docs/missing.md)\n')
                expected = run(self.root, '--skip', 'superpowers')
                actual = subprocess.run(
                    [sys.executable, '-I', 'scripts/check_docs.py', str(self.root), '--skip', 'superpowers'],
                    cwd=standalone, capture_output=True, text=True,
                )
                self.assertEqual(actual.returncode, int(broken))
                self.assertEqual((actual.stdout, actual.stderr), (expected.stdout, expected.stderr))

    def test_tool_owned_folder_needs_skip(self):
        self.assert_error('docs/superpowers/plans/2026-12-02-whatever.md: no frontmatter (status)')

    def test_missing_index(self):
        (self.root / 'docs/README.md').unlink()
        self.assert_error('docs/README.md: missing entry point', '--layout', '--skip', 'superpowers')

    def test_broken_link_and_missing_anchor(self):
        self.write('docs/reference/errors.md',
                   '---\nstatus: current\n---\n\n# Errors\n\n[gone](gone.md) [x](../guides/local-setup.md#nope)\n')
        result = run(self.root, '--skip', 'superpowers')
        self.assertEqual(result.returncode, 1)
        self.assertIn('docs/reference/errors.md: broken link gone.md', result.stdout)
        self.assertIn('names no heading in docs/guides/local-setup.md', result.stdout)
        self.assertIn('docs/README.md: link reference/errors.md#retry-codes names no heading', result.stdout)

    def test_orphan_document(self):
        self.write('docs/reference/limits.md', '---\nstatus: current\n---\n\n# Limits\n')
        self.assert_error('docs/reference/limits.md: not reachable from docs/README.md', '--skip', 'superpowers')

    def test_status_rules(self):
        self.write('docs/guides/local-setup.md', '---\nstatus: accepted\n---\n\n# Setup\n')
        self.write('docs/adr/0002-rotate-tokens.md', '---\nstatus: superseded\n---\n\n# 0002\n')
        result = run(self.root, '--skip', 'superpowers')
        self.assertEqual(result.returncode, 1)
        self.assertIn("docs/guides/local-setup.md: status 'accepted' not allowed here", result.stdout)
        self.assertIn('docs/adr/0002-rotate-tokens.md: superseded without superseded_by', result.stdout)

    def test_supersedes_must_exist(self):
        self.write('docs/adr/0002-rotate-tokens.md',
                   '---\nstatus: accepted\nsupersedes: 0009-nothing.md\n---\n\n# 0002\n')
        self.assert_error('supersedes 0009-nothing.md does not exist', '--skip', 'superpowers')

    def test_team_requires_owner_and_updated(self):
        self.assert_error("docs/reference/errors.md: frontmatter is missing 'owner'", '--team', '--skip', 'superpowers')
        self.write('docs/reference/errors.md',
                   '---\nstatus: current\nowner: core\nupdated: 14-12-2026\n---\n\n# Errors\n\n## Retry codes\n')
        self.assert_error("'updated' must be YYYY-MM-DD", '--team', '--skip', 'superpowers')

    def test_adr_dir_file_moves_the_adr_folder(self):
        self.write('.adr-dir', 'docs/decisions\n')
        self.write('docs/decisions/0003-cache.md', '---\nstatus: done\n---\n\n# 0003\n')
        self.write('docs/README.md', GOOD['docs/README.md'] + '- [0003](decisions/0003-cache.md)\n')
        self.assert_error("docs/decisions/0003-cache.md: status 'done' not allowed here", '--skip', 'superpowers')

    def test_warnings_do_not_fail(self):
        self.write('docs/reference/RateLimits.md', '---\nstatus: current\n---\n\n# Limits\n')
        self.write('docs/README.md', GOOD['docs/README.md'] + '- [Limits](reference/RateLimits.md)\n')
        (self.root / 'docs/runbooks').mkdir()
        result = run(self.root, '--skip', 'superpowers')
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('WARN docs/reference/RateLimits.md: file name should be lowercase kebab-case', result.stdout)
        self.assertIn('WARN docs/runbooks/: empty folder', result.stdout)

    def test_project_folders_and_naming_style_are_not_warned(self):
        self.write('docs/research/notes.md', '---\nstatus: current\n---\n\n# Notes\n')
        listed = GOOD['docs/README.md'] + '- [Notes](research/notes.md)\n'
        self.write('docs/README.md', listed)
        result = run(self.root, '--skip', 'superpowers')
        self.assertIn("folder 'research/' is not in the default layout", result.stdout)
        for recorded in ('`research/` for notes.', 'and `docs/research/`.'):
            self.write('docs/README.md', listed.replace('Default layout.', f'Default layout, {recorded}'))
            result = run(self.root, '--skip', 'superpowers')
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertNotIn('research/', result.stdout)
        setext = listed.replace('## How this folder is organized\n', 'How this folder is organized\n---\n')
        self.write('docs/README.md', setext.replace('Default layout.', 'Default layout, plus `research/`.'))
        self.assertNotIn('research/', run(self.root, '--skip', 'superpowers').stdout)

        upper = ('QUICK_START.md', 'RATE_LIMITS.md', 'TOKEN_ROTATION.md', 'API_KEYS.md')
        for name in upper + ('Mixed Name.md',):
            self.write(f'docs/reference/{name}', '---\nstatus: current\n---\n\n# Upper\n')
        links = ''.join(f'- [{n}](<reference/{n}>)\n' for n in upper + ('Mixed Name.md',))
        self.write('docs/README.md', listed + links)
        result = run(self.root, '--skip', 'superpowers')
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertNotIn('QUICK_START.md: file name', result.stdout)
        self.assertIn('docs/reference/Mixed Name.md: file name should be UPPER_SNAKE_CASE', result.stdout)
        self.assertIn('docs/reference/errors.md: file name should be UPPER_SNAKE_CASE', result.stdout)

    def test_folder_record_forms_and_subsections(self):
        self.write('docs/research/notes.md', '---\nstatus: current\n---\n\n# Notes\n')
        listed = GOOD['docs/README.md'] + '- [Notes](research/notes.md)\n'
        for recorded in ('\n### Folders\n\n- [research/](research/): notes.', '\n- (research/) notes.',
                         '\n- research/는 날짜 붙은 기록.'):
            self.write('docs/README.md', listed.replace('Default layout.', 'Default layout.' + recorded))
            result = run(self.root, '--skip', 'superpowers')
            self.assertNotIn("folder 'research/'", result.stdout, recorded)
        setext = listed.replace('## How this folder is organized\n', 'How this folder is organized\n===\n')
        self.write('docs/README.md', setext.replace('Default layout.', 'Default layout.\n\nFolders\n---\n\n`research/`'))
        self.assertNotIn("folder 'research/'", run(self.root, '--skip', 'superpowers').stdout)

    def test_naming_vote_ignores_dated_records_and_counts_one_word_names(self):
        snake = ('rate_limits.md', 'token_rotation.md', 'api_keys.md')
        dated = tuple(f'2026-12-0{i}-pilot-run.md' for i in range(1, 6))
        for name in snake:
            self.write(f'docs/reference/{name}', '---\nstatus: current\n---\n\n# Snake\n')
        for name in dated:
            self.write(f'docs/research/{name}', '---\nstatus: final\n---\n\n# Run\n')
        links = ''.join(f'- [{n}](reference/{n})\n' for n in snake) + ''.join(
            f'- [{n}](research/{n})\n' for n in dated)
        self.write('docs/README.md', GOOD['docs/README.md'].replace(
            'Default layout.', 'Default layout, plus `research/`.') + links)
        result = run(self.root, '--skip', 'superpowers')
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertNotIn('rate_limits.md: file name', result.stdout)
        self.assertNotIn('pilot-run.md: file name', result.stdout)
        self.assertNotIn('errors.md: file name', result.stdout)
        self.assertIn('docs/guides/local-setup.md: file name should be lowercase snake_case', result.stdout)

    def test_quoted_values_and_bom_pass(self):
        self.write('docs/reference/errors.md',
                   '\ufeff---\nstatus: "current"\nowner: \'core\'\nupdated: "2026-12-14"\n---\n\n# Errors\n\n## Retry codes\n')
        result = run(self.root, '--team', '--skip', 'superpowers')
        self.assertIn('checked 6 documents', result.stdout)
        self.assertNotIn('docs/reference/errors.md', result.stdout)

    def test_docs_site_index_files(self):
        site = {
            'docs/index.md': '# Site\n\n- [Reference](reference/)\n',
            'docs/reference/index.md': '# Reference\n\n- [Errors](errors.md)\n',
            'docs/reference/errors.md': '---\nstatus: current\n---\n\n# Errors\n',
        }
        shutil.rmtree(self.root / 'docs')
        (self.root / 'README.md').unlink()
        for rel, text in site.items():
            self.write(rel, text)
        result = run(self.root, '--index', 'index.md', '--layout')
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('checked 3 documents: 0 errors', result.stdout)

    def test_anchor_forms(self):
        self.write('docs/reference/errors.md', (
            '---\nstatus: current\n---\n\nErrors\n======\n\n## Retry codes\n\n## Retry codes\n\n'
            '<a id="Legacy-Codes"></a>\n\n## 재시도 코드\n'))
        self.write('docs/README.md', GOOD['docs/README.md'] + (
            '- [a](reference/errors.md#errors) [b](reference/errors.md#retry-codes-1)'
            ' [c](reference/errors.md#legacy-codes) [d](reference/errors.md#%EC%9E%AC%EC%8B%9C%EB%8F%84-%EC%BD%94%EB%93%9C)\n'))
        result = run(self.root, '--skip', 'superpowers')
        self.assertEqual(result.returncode, 0, result.stdout)
        self.write('docs/README.md', GOOD['docs/README.md'] + '- [e](reference/errors.md#retry-codes-2)\n')
        self.assert_error('names no heading', '--skip', 'superpowers')

    def test_long_heading_keeps_internal_spaces_and_drops_closing_hashes(self):
        gap = ' ' * 5000
        self.write('docs/reference/errors.md', GOOD['docs/reference/errors.md'] + f'   ###  Error{gap}types  ###\t\n')
        self.write('docs/README.md', GOOD['docs/README.md'] +
                   f'[Types](reference/errors.md#error{"-" * len(gap)}types)\n')
        result = run(self.root, '--skip', 'superpowers')
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_root_relative_link(self):
        self.write('docs/README.md', GOOD['docs/README.md'] + '- [Home](/README.md)\n')
        self.assert_error('link /README.md starts at the repository root; use a relative link', '--skip', 'superpowers')

    def test_adr_dir_outside_docs_or_empty_warns(self):
        for value in ('doc/adr\n', '\n'):
            with self.subTest(value=value):
                self.write('.adr-dir', value)
                result = run(self.root, '--skip', 'superpowers')
                self.assertEqual(result.returncode, 0, result.stdout)
                self.assertIn('WARN .adr-dir:', result.stdout)

    def test_unknown_skip_folder(self):
        self.assert_error('--skip nothing: no such folder under docs/', '--skip', 'nothing', '--skip', 'superpowers')

    def test_generated_links_warn_only(self):
        self.write('docs/generated/schema.md', '<!-- generated by: make schema -->\n[gone](gone.md)\n')
        result = run(self.root, '--skip', 'superpowers')
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('WARN docs/generated/schema.md: broken link gone.md', result.stdout)

    def test_reference_links_angle_paths_and_indented_headings(self):
        self.write('docs/reference/my errors.md', '---\nstatus: current\n---\n\n   ## Retry\n')
        self.write('docs/README.md', GOOD['docs/README.md'] + (
            '- [Limits][lim]\n- [Mine](<reference/my errors.md#retry>)\n\n[lim]: reference/limits.md\n'))
        self.write('docs/reference/limits.md', '---\nstatus: current\n---\n\n# Limits\n')
        result = run(self.root, '--skip', 'superpowers')
        self.assertEqual(result.returncode, 0, result.stdout)
        self.write('docs/README.md', GOOD['docs/README.md'] + '\n[gone]: reference/gone.md\n')
        self.assert_error('docs/README.md: broken link reference/gone.md', '--skip', 'superpowers')

    def test_footnotes_and_empty_reference_lines_are_not_links(self):
        self.write('docs/reference/errors.md', (
            '---\nstatus: current\n---\n\n# Errors\n\n## Retry codes\n\nSee the manual.[^1]\n\n'
            '[^1]: See the vendor manual.\n\n[Note]:\nRetries stop after five tries.\n'))
        result = run(self.root, '--skip', 'superpowers')
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_frontmatter_is_not_a_heading(self):
        self.write('docs/README.md', GOOD['docs/README.md'] + '- [s](reference/errors.md#status-current)\n')
        self.assert_error('names no heading', '--skip', 'superpowers')

    def test_decisions_folder_is_the_adr_folder(self):
        shutil.move(self.root / 'docs/adr', self.root / 'docs/decisions')
        self.write('docs/decisions/0003-cache.md', '---\nstatus: current\n---\n\n# 0003\n')
        self.write('docs/README.md', GOOD['docs/README.md'].replace('adr/', 'decisions/') + '- [3](decisions/0003-cache.md)\n')
        result = run(self.root, '--skip', 'superpowers')
        self.assertIn("docs/decisions/0003-cache.md: status 'current' not allowed here", result.stdout)
        self.assertNotIn('not in the default layout', result.stdout)

    def test_script_writes_nothing(self):
        before = sorted((p.relative_to(self.root).as_posix(), p.stat().st_mtime_ns)
                        for p in self.root.rglob('*'))
        run(self.root)
        after = sorted((p.relative_to(self.root).as_posix(), p.stat().st_mtime_ns)
                       for p in self.root.rglob('*'))
        self.assertEqual(before, after)


class RepoCase(unittest.TestCase):
    """A repository built from GOOD in a temporary folder, with a sibling folder outside it."""

    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name) / 'repo'
        self.outside = Path(self.tempdir.name) / 'outside'
        self.outside.mkdir()
        for rel, text in GOOD.items():
            self.write(rel, text)

    def tearDown(self):
        self.tempdir.cleanup()

    def write(self, rel: str, text: str, base: Path | None = None) -> Path:
        path = (base or self.root) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        return path

    def check(self, *extra: str) -> subprocess.CompletedProcess:
        return run(self.root, '--skip', 'superpowers', *extra)

    def link(self, path: Path, target: Path) -> None:
        try:
            path.symlink_to(target, target_is_directory=target.is_dir())
        except OSError:
            self.skipTest('symlinks are not available')


class ReviewCounterexampleTests(RepoCase):
    """Counterexamples from the PR review: scope, adoption, clickable links and ADR pairs."""

    def test_outside_file_link_is_reported_and_not_read(self):
        secret = self.write('secret.md', '# Secret\n\n[gone](nowhere.md)\n', self.outside)
        try:
            (self.root / 'docs/reference/linked.md').symlink_to(secret)
        except OSError:
            self.skipTest('symlinks are not available')
        first = self.check()
        secret.write_text('no heading, no frontmatter\n', encoding='utf-8')
        second = self.check()
        self.assertEqual(first.stdout, second.stdout)
        self.assertEqual(first.returncode, 0, first.stdout)
        self.assertIn('docs/reference/linked.md: resolves outside the repository; not checked', first.stdout)
        self.assertNotIn('nowhere.md', first.stdout)

    def test_outside_folder_link_is_not_walked(self):
        self.write('notes.md', '# Notes\n', self.outside / 'more')
        try:
            (self.root / 'docs/reference/more').symlink_to(self.outside / 'more', target_is_directory=True)
        except OSError:
            self.skipTest('symlinks are not available')
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('docs/reference/more: resolves outside the repository; not checked', result.stdout)

    def test_relative_link_outside_does_not_change_the_result(self):
        self.write('docs/guides/local-setup.md', (
            '---\nstatus: draft\n---\n\n# Local setup\n\nSee [rules](../../../outside/rules.md#limits).\n'))
        missing = self.check()
        self.write('rules.md', '# Rules\n\n## Limits\n', self.outside)
        present = self.check()
        self.assertEqual(missing.stdout, present.stdout)
        self.assertEqual(missing.returncode, 0, missing.stdout)
        self.assertIn('link ../../../outside/rules.md#limits resolves outside the repository', missing.stdout)

    def test_glossary_link_inside_the_repository_is_still_checked(self):
        self.write('GLOSSARY.md', '# Demo\n\n## Terms\n')
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn('link ../GLOSSARY.md#language names no heading in GLOSSARY.md', result.stdout)

    def test_docs_and_skip_outside_are_refused(self):
        result = run(self.root, '--docs', '../outside')
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn('--docs ../outside: resolves outside the repository', result.stdout)
        result = self.check('--skip', '../../outside')
        self.assertIn('--skip ../../outside: no such folder under docs/', result.stdout)

    def test_project_without_the_layout_gets_links_only(self):
        shutil.rmtree(self.root / 'docs')
        self.write('README.md', '# Demo\n\nSee [CLI](docs/cli.md).\n')
        self.write('docs/cli.md', '# CLI\n\nSee [setup](setup.md).\n')
        self.write('docs/setup.md', '# Setup\n\nPlain Markdown like its neighbour.\n')
        result = run(self.root)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertNotIn('frontmatter', result.stdout)
        self.assertNotIn('missing entry point', result.stdout)
        self.assertIn('layout rules not checked', result.stdout)
        self.write('docs/setup.md', '# Setup\n\nSee [gone](gone.md).\n')
        result = run(self.root)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn('docs/setup.md: broken link gone.md', result.stdout)

    def test_adopted_layout_still_requires_fields(self):
        self.write('docs/reference/errors.md', '---\nowner: me\n---\n\n# Errors\n\n## Retry codes\n')
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("docs/reference/errors.md: frontmatter is missing 'status'", result.stdout)

    def test_unused_reference_definition_is_not_a_path(self):
        self.write('docs/README.md', (
            '# Guide\n\n## How this folder is organized\n\nDefault layout.\n\n[install]: guides/local-setup.md\n'))
        for rel in ('docs/reference/errors.md', 'docs/adr/0001-use-tokens.md', 'docs/adr/0002-rotate-tokens.md',
                    'docs/reports/2026-12-01-audit.md', 'GLOSSARY.md'):
            (self.root / rel).unlink()
        self.write('docs/guides/local-setup.md', '---\nstatus: draft\n---\n\n# Local setup\n')
        result = self.check()
        self.assertIn('docs/guides/local-setup.md: not reachable from docs/README.md', result.stdout)
        self.write('docs/README.md', (
            '# Guide\n\n## How this folder is organized\n\nDefault layout.\n\n[설치][install]\n\n'
            '[install]: guides/local-setup.md\n'))
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout)
        for use in ('[install][]', '[install]', '[Install]'):
            with self.subTest(use=use):
                self.write('docs/README.md', (
                    f'# Guide\n\n## How this folder is organized\n\nDefault layout.\n\n{use}\n\n'
                    '[install]: guides/local-setup.md\n'))
                self.assertEqual(self.check().returncode, 0)

    def test_bad_reference_definition_is_still_broken(self):
        with (self.root / 'docs/README.md').open('a', encoding='utf-8') as handle:
            handle.write('\n[unused]: guides/missing.md\n')
        result = self.check()
        self.assertIn('docs/README.md: broken link guides/missing.md', result.stdout)

    def test_adr_supersede_pairs(self):
        old = 'docs/adr/0001-use-tokens.md'
        cases = {
            'names this ADR itself': '---\nstatus: superseded\nsuperseded_by: 0001-use-tokens.md\n---\n\n# 0001\n',
            'is not an ADR in docs/adr/': '---\nstatus: superseded\nsuperseded_by: ../README.md\n---\n\n# 0001\n',
        }
        for message, text in cases.items():
            with self.subTest(message=message):
                self.write(old, text)
                result = self.check()
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn(f'{old}: superseded_by', result.stdout)
                self.assertIn(message, result.stdout)
        self.write(old, '---\nstatus: superseded\nsuperseded_by: 0002-rotate-tokens.md\n---\n\n# 0001\n')
        self.write('docs/adr/0002-rotate-tokens.md', '---\nstatus: accepted\n---\n\n# 0002. Rotate tokens\n')
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn('docs/adr/0002-rotate-tokens.md does not name this ADR in supersedes', result.stdout)

    def test_good_adr_pair_passes(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout)


class SecondReviewTests(RepoCase):
    """Counterexamples from the second PR review: folder index files, adoption markers and reference uses."""

    INDEX = ('# Guide\n\n## How this folder is organized\n\nDefault layout.\n\n{use}\n\n'
             '[install]: guides/local-setup.md\n')

    def only_setup(self) -> None:
        for rel in ('docs/reference/errors.md', 'docs/adr/0001-use-tokens.md', 'docs/adr/0002-rotate-tokens.md',
                    'docs/reports/2026-12-01-audit.md', 'GLOSSARY.md'):
            (self.root / rel).unlink()
        self.write('docs/guides/local-setup.md', '---\nstatus: draft\n---\n\n# Local setup\n')

    def test_folder_index_outside_is_reported_and_not_read(self):
        outside = self.write('guide.md', '# Limits\n', self.outside)
        (self.root / 'docs/guides/extra').mkdir()
        self.link(self.root / 'docs/guides/extra/README.md', outside)
        self.write('docs/guides/local-setup.md', '---\nstatus: draft\n---\n\n# Local setup\n\n[x](extra/#limits)\n')
        first = self.check()
        outside.write_text('# Something else\n', encoding='utf-8')
        second = self.check()
        self.assertEqual(first.stdout, second.stdout)
        self.assertEqual(first.returncode, second.returncode)
        self.assertEqual(first.returncode, 0, first.stdout)
        self.assertIn('link extra/#limits resolves outside the repository; not checked', first.stdout)

    def test_index_outside_is_diagnosed_without_traceback(self):
        index = self.write('index.md', '# Documents\n\n## How this folder is organized\n', self.outside)
        (self.root / 'docs/README.md').unlink()
        self.link(self.root / 'docs/README.md', index)
        for extra in ((), ('--layout',)):
            with self.subTest(extra=extra):
                result = self.check(*extra)
                self.assertNotIn('Traceback', result.stderr)
                self.assertIn('docs/README.md: resolves outside the repository; not checked', result.stdout)
        self.assertIn('docs/README.md: missing entry point', self.check('--layout').stdout)
        result = self.check('--index', '../../outside/index.md')
        self.assertNotIn('Traceback', result.stderr)
        self.assertIn('resolves outside the repository; not checked', result.stdout)

    def test_folder_index_inside_still_checks_anchors(self):
        self.write('docs/reference/README.md', '# Reference\n')
        self.write('docs/guides/local-setup.md', '---\nstatus: draft\n---\n\n# Local setup\n\n[r](../reference/#nope)\n')
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn('link ../reference/#nope names no heading in docs/reference/README.md', result.stdout)
        self.write('docs/guides/local-setup.md', '---\nstatus: draft\n---\n\n# Local setup\n\n[r](../reference/#reference)\n')
        self.assertEqual(self.check().returncode, 0)

    def test_only_the_marker_heading_adopts_the_layout(self):
        shutil.rmtree(self.root / 'docs')
        self.write('README.md', '# Demo\n\nSee [documents](docs/README.md).\n')
        self.write('docs/setup.md', '# Setup\n\nPlain Markdown.\n')
        for title in ('Overview', 'How releases are organized', 'Unorganized notes'):
            with self.subTest(title=title):
                self.write('docs/README.md', f'# Documents\n\n## {title}\n\n- [Setup](setup.md)\n')
                for extra in ((), ('--team',)):
                    result = run(self.root, *extra)
                    self.assertEqual(result.returncode, 0, result.stdout)
                    self.assertIn('layout rules not checked', result.stdout)
                    self.assertNotIn('frontmatter', result.stdout)
                self.assertIn('--team applies only with them', run(self.root, '--team').stdout)
                result = run(self.root, '--layout')
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("docs/setup.md: no frontmatter (status)", result.stdout)
        for title in ('How this folder is organized', 'How this folder is organised:'):
            with self.subTest(title=title):
                self.write('docs/README.md', f'# Documents\n\n## {title}\n\n- [Setup](setup.md)\n')
                self.assertIn("docs/setup.md: no frontmatter (status)", run(self.root).stdout)
                self.assertIn("docs/setup.md: no frontmatter (status, owner, updated)",
                              run(self.root, '--team').stdout)

    def test_reference_uses_follow_what_a_reader_can_click(self):
        self.only_setup()
        cases = {
            '- [설치][install]: CLI 설치 방법': True,
            '<!-- [설치][install] -->': False,
            '<!--\n[설치][install]\n-->': False,
            '![시작][install]': False,
            '![시작](guides/local-setup.md)': False,
            '<!-- [설치](guides/local-setup.md) -->': False,
        }
        for use, reachable in cases.items():
            with self.subTest(use=use):
                self.write('docs/README.md', self.INDEX.format(use=use))
                result = self.check()
                missing = 'docs/guides/local-setup.md: not reachable from docs/README.md'
                (self.assertNotIn if reachable else self.assertIn)(missing, result.stdout)
                self.assertEqual(result.returncode, 0 if reachable else 1, result.stdout)

    def test_reference_titles_are_neither_targets_nor_uses(self):
        self.only_setup()
        self.write('docs/README.md', self.INDEX.format(use='[Home][home]') +
                   '[home]: README.md "[install]"\n[other]: <guides/missing file.md> "More"\n'
                   '<!-- [old]: <guides/old file.md> "Old" -->\n')
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn('guides/local-setup.md: not reachable', result.stdout)
        self.assertIn('broken link guides/missing file.md', result.stdout)
        self.assertIn('broken link guides/old file.md', result.stdout)
        self.assertIn('checked 2 documents: 3 errors,', result.stdout)

    def test_commented_headings_and_ids_are_not_anchors(self):
        self.only_setup()
        self.write('docs/README.md', '# Guide\n\n[Setup](guides/local-setup.md#install)\n'
                   '[Old](guides/local-setup.md#old)\n[Current](guides/local-setup.md#current)\n')
        self.write('docs/guides/local-setup.md', '# Setup\n\n<!--\n## Install\n<a id="old"></a>\n-->\n\n## Current\n')
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout)
        for anchor in ('install', 'old'):
            self.assertIn(f'link guides/local-setup.md#{anchor} names no heading', result.stdout)
        self.assertNotIn('#current', result.stdout)

    def test_commented_layout_marker_does_not_enable_layout(self):
        self.only_setup()
        self.write('docs/README.md', '# Guide\n\n<!--\n## How this folder is organized\n-->\n\n'
                   '[Setup](guides/local-setup.md)\n')
        self.write('docs/guides/local-setup.md', '# Plain guide\n')
        result = self.check('--team')
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('layout rules not checked', result.stdout)
        self.assertIn('no frontmatter', self.check('--layout').stdout)

    def test_only_first_reference_definition_is_reachable(self):
        self.only_setup()
        self.write('docs/guides/other.md', '---\nstatus: draft\n---\n\n# Other\n')
        self.write('docs/README.md', self.INDEX.format(use='[Setup][INSTALL]') +
                   '[Install]: guides/other.md\n[install]: guides/missing.md\n')
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertNotIn('local-setup.md: not reachable', result.stdout)
        self.assertIn('guides/other.md: not reachable', result.stdout)
        self.assertIn('broken link guides/missing.md', result.stdout)

    def test_links_in_comments_are_still_checked(self):
        self.only_setup()
        self.write('docs/README.md', self.INDEX.format(use='[설치][install]\n\n<!-- [old](guides/gone.md) -->'))
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn('docs/README.md: broken link guides/gone.md', result.stdout)


if __name__ == '__main__':
    unittest.main()
