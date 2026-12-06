"""Offline release contract tests; run with unittest discover."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def load_release():
    path = ROOT / 'tools' / 'release.py'
    if not path.exists():
        raise AssertionError('tools/release.py must implement the release contract')
    spec = importlib.util.spec_from_file_location('release_under_test', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def put(self, name, content='seed\n'):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
        return path

    def seed(self):
        for name in ('README.md', 'START-HERE.md', 'AGENTS.md', 'CLAUDE.md',
                     'GUIDE.md', 'MEMORY.md', 'UPGRADE.md', 'OWNERSHIP.md', 'LICENSE'):
            self.put(name)
        self.put('AGENTS.md', 'Read `.agents/defaults/AGENTS.md` and `resources/personal-rules.md`.\n')
        self.put('.agents/defaults/AGENTS.md')
        self.put('resources/personal-rules.md')
        self.put('_setup/plugin/.claude-plugin/plugin.json', '{}\n')
        self.put('_setup/plugin/commands/audit.md', 'Read `.agents/skills/session-audit/SKILL.md`.\n')
        for skill in ('draft-communication', 'meeting-notes-ingest', 'second-brain-onboarding',
                      'second-brain-scaffold', 'second-brain-workspace', 'session-audit', 'wiki-refresh'):
            self.put('_setup/plugin/skills/' + skill + '/SKILL.md',
                     'Read `.agents/skills/' + skill + '/SKILL.md`.\n')
            self.put('.agents/skills/' + skill + '/SKILL.md')
        self.put('wiki/index.md')
        self.put('.obsidian/app.json', '{}\n')

    def test_build_manifest_and_archives_are_deterministic_allowlists(self):
        release = load_release()
        self.seed()
        for name in ('.git/config', '.obsidian/plugins/private/main.js',
                     '.obsidian/workspace.json', 'private.md', '_setup/plugin/.DS_Store',
                     '_setup/plugin/skills/session-audit/__pycache__/x.pyc',
                     'wiki/.DS_Store', 'wiki/private.secret'):
            self.put(name, 'PRIVATE')
        self.put('tools/template.py', '# updater\n')
        self.put('tools/release.py', '# release\n')
        self.put('tests/test_release.py', '# tests\n')
        self.put('.github/workflows/validate.yml', 'name: test\n')
        self.put('CHANGELOG.md')
        result = release.build(self.root)
        manifest = json.loads((self.root / 'template-manifest.json').read_text())
        self.assertEqual((manifest['schema'], manifest['template'], manifest['version']),
                         (2, 'tustaruma', '0.1.0-beta.1'))
        self.assertEqual(set(manifest['ownership']), set(manifest['files']))
        self.assertEqual(manifest['ownership']['AGENTS.md'], 'integration')
        self.assertEqual(manifest['ownership']['wiki/index.md'], 'user')
        self.assertEqual(manifest['ownership']['.obsidian/app.json'], 'user')
        self.assertEqual(manifest['ownership']['.agents/skills/session-audit/SKILL.md'], 'template')
        self.assertIn('tools/template.py', manifest['files'])
        self.assertNotIn('tools/release.py', manifest['files'])
        self.assertNotIn('CHANGELOG.md', manifest['files'])
        self.assertIn('_setup/second-brain-plugin.zip', manifest['files'])
        self.assertNotIn('.obsidian/workspace.json', manifest['files'])
        before = (self.root / result).read_bytes()
        os.utime(self.root / 'README.md', (1700000000, 1700000000))
        release.build(self.root)
        self.assertEqual(before, (self.root / result).read_bytes())
        with zipfile.ZipFile(self.root / result) as archive:
            names = archive.namelist()
            self.assertIn('CHANGELOG.md', names)
            self.assertIn('tools/release.py', names)
            self.assertIn('template-manifest.json', names)
            self.assertFalse(any('PRIVATE' in archive.read(n).decode('utf-8', errors='ignore') for n in names if not n.endswith('.zip')))
            self.assertNotIn('wiki/private.secret', names)
        with zipfile.ZipFile(self.root / '_setup/second-brain-plugin.zip') as archive:
            self.assertEqual(archive.namelist(), [name.removeprefix('_setup/plugin/') for name in release.plugin_files(self.root)])

    def test_check_rejects_missing_skills_bad_adapters_json_and_private_docs(self):
        release = load_release()
        self.seed()
        release.build(self.root)
        self.assertEqual(release.check(self.root), [])
        cases = (
            ('README.md', 'Employer: CeLo' + 'NiS\n', 'employer'),
            ('GUIDE.md', 'Open /Users/developer/private-vault\n', 'absolute path'),
            ('GUIDE.md', 'Open C:\\Users\\developer\\vault\n', 'absolute path'),
            ('.obsidian/app.json', '{broken', 'json'),
            ('_setup/plugin/commands/audit.md', '.agents/skills/nonexistent/SKILL.md', 'adapter'),
            ('_setup/plugin/skills/session-audit/SKILL.md', 'no canonical reference', 'adapter'),
        )
        for name, content, message in cases:
            with self.subTest(name=name, content=content):
                path = self.root / name
                old = path.read_bytes()
                self.put(name, content)
                release.build(self.root)
                self.assertTrue(any(message in e.lower() for e in release.check(self.root)), release.check(self.root))
                path.write_bytes(old)
        (self.root / '.agents/skills/session-audit/SKILL.md').unlink()
        release.build(self.root)
        self.assertTrue(any('skill' in e.lower() for e in release.check(self.root)))

    def test_cli_build_and_read_only_check(self):
        self.seed()
        command = [sys.executable, str(ROOT / 'tools/release.py')]
        built = subprocess.run(command + ['build', '--root', str(self.root)], capture_output=True, text=True)
        self.assertEqual(built.returncode, 0, built.stderr)
        self.assertIn('Built dist/second-brain-template-0.1.0-beta.1.zip', built.stdout)
        manifest = self.root / 'template-manifest.json'
        before = manifest.read_bytes()
        checked = subprocess.run(command + ['check', '--root', str(self.root)], capture_output=True, text=True)
        self.assertEqual(checked.returncode, 0, checked.stderr)
        self.assertIn('Release check passed', checked.stdout)
        self.assertEqual(manifest.read_bytes(), before)
        self.put('README.md', 'changed\n')
        checked = subprocess.run(command + ['check', '--root', str(self.root)], capture_output=True, text=True)
        self.assertNotEqual(checked.returncode, 0)
        self.assertIn('hash mismatch', checked.stderr)
        self.assertEqual(manifest.read_bytes(), before)

    def test_explicit_ownership_and_distribution_boundaries(self):
        release = load_release()
        self.seed()
        for name in ('OWNERSHIP.md', '.agents/defaults/AGENTS.md', 'resources/personal-rules.md',
                     'wiki/SCHEMA.md', 'wiki/projects/_template.md', 'wiki/role/priorities.md',
                     'workstations/communications/AGENTS.md', 'workstations/communications/MEMORY.md',
                     'workstations/communications/resources/styles.md',
                     'openspec/config.yaml', 'openspec/changes/foundation/tasks.md',
                     'MAINTAINERS.md', '_setup/ROUTINES.md'):
            self.put(name)
        result = release.build(self.root)
        manifest_path = self.root / 'template-manifest.json'
        manifest = json.loads(manifest_path.read_text())
        expected = {
            '.agents/defaults/AGENTS.md': 'template', 'resources/personal-rules.md': 'user',
            'wiki/SCHEMA.md': 'template', 'wiki/projects/_template.md': 'template',
            'wiki/role/priorities.md': 'user', 'MEMORY.md': 'user',
            'workstations/communications/AGENTS.md': 'integration',
            'workstations/communications/MEMORY.md': 'user',
            'workstations/communications/resources/styles.md': 'user',
        }
        for name, owner in expected.items():
            self.assertEqual(manifest['ownership'][name], owner)
        self.assertIn('OWNERSHIP.md', manifest['files'])
        self.assertNotIn('openspec/config.yaml', manifest['files'])
        self.assertNotIn('MAINTAINERS.md', manifest['files'])
        self.assertIn('_setup/ROUTINES.md', manifest['files'])
        with zipfile.ZipFile(self.root / result) as archive:
            self.assertIn('openspec/config.yaml', archive.namelist())
            self.assertIn('MAINTAINERS.md', archive.namelist())
        manifest['ownership']['resources/personal-rules.md'] = 'template'
        manifest_path.write_text(json.dumps(manifest))
        self.assertTrue(any('ownership' in error.lower() for error in release.check(self.root)))

    def test_check_reports_missing_required_docs_and_malformed_manifest(self):
        release = load_release()
        self.seed()
        (self.root / 'README.md').unlink()
        release.build(self.root)
        self.assertTrue(any('required' in e.lower() for e in release.check(self.root)))
        self.put('template-manifest.json', '[]')
        self.assertTrue(release.check(self.root))
        self.put('template-manifest.json', '{broken')
        self.assertTrue(release.check(self.root))

    def test_workspace_seed_excludes_repository_only_agent_adapters(self):
        release = load_release()
        self.seed()
        self.put('.agents/skills/openspec-explore/SKILL.md', 'DEVELOPER ONLY')
        result = release.build(self.root)
        manifest = json.loads((self.root / 'template-manifest.json').read_text())
        self.assertNotIn('.agents/skills/openspec-explore/SKILL.md', manifest['files'])
        with zipfile.ZipFile(self.root / result) as archive:
            self.assertNotIn('.agents/skills/openspec-explore/SKILL.md', archive.namelist())
        self.assertEqual(release.check(self.root), [])

    def test_check_requires_default_rules_and_personal_rule_routing(self):
        release = load_release()
        self.seed()
        (self.root / '.agents/defaults/AGENTS.md').unlink()
        release.build(self.root)
        self.assertTrue(any('defaults' in error for error in release.check(self.root)))
        self.put('.agents/defaults/AGENTS.md')
        self.put('AGENTS.md', 'Missing routing')
        release.build(self.root)
        self.assertTrue(any('routing' in error.lower() for error in release.check(self.root)))

    def test_build_rejects_symlink_source(self):
        release = load_release()
        self.seed()
        target = self.root / 'wiki/link.md'
        try:
            target.symlink_to(self.root / 'README.md')
        except OSError:
            self.skipTest('Creating symlinks requires permission on this host')
        with self.assertRaisesRegex(ValueError, 'Symlink'):
            release.build(self.root)

    def inventory(self, root):
        """Record real directory entries and bytes without following symlinks."""
        entries = {}
        for directory, dirs, files in os.walk(root, followlinks=False):
            for name in dirs + files:
                path = Path(directory) / name
                relative = path.relative_to(root).as_posix()
                if path.is_symlink():
                    entries[relative] = ('symlink', os.readlink(path))
                elif path.is_dir():
                    entries[relative] = ('directory',)
                else:
                    entries[relative] = ('file', path.read_bytes())
        return entries

    def test_build_rejects_output_hazards_without_any_mutation(self):
        release = load_release()
        snapshot = 'dist/second-brain-template-' + release.VERSION + '.zip'
        cases = (
            ('_setup/second-brain-plugin.zip', 'symlink'),
            ('template-manifest.json', 'symlink'),
            (snapshot, 'symlink'),
            ('dist', 'symlink'),
            ('_setup', 'symlink'),
            ('root', 'symlink'),
            ('ancestor', 'symlink'),
            ('_setup/second-brain-plugin.zip', 'directory'),
            ('template-manifest.json', 'directory'),
            (snapshot, 'directory'),
            ('dist', 'file'),
            ('_setup', 'file'),
            ('template-manifest.json', 'dangling'),
        )
        base = self.root
        for name, kind in cases:
            with self.subTest(name=name, kind=kind), tempfile.TemporaryDirectory() as temp:
                container = Path(temp)
                self.root = container / 'source-parent/source'
                self.seed()
                release.build(self.root)
                self.put('_setup/plugin/commands/audit.md', 'changed plugin source\n')
                external = container / 'external'
                external.mkdir()
                (external / 'sentinel').write_bytes(b'EXTERNAL SENTINEL')
                build_root = self.root
                if name in ('root', 'ancestor'):
                    original = self.root if name == 'root' else self.root.parent
                    moved = external / 'moved'
                    original.rename(moved)
                    original.symlink_to(moved, target_is_directory=True)
                else:
                    path = self.root / name
                    if path.is_dir():
                        moved = external / 'moved'
                        path.rename(moved)
                    else:
                        path.unlink()
                        moved = external / 'sentinel'
                    if kind == 'symlink':
                        path.symlink_to(moved, target_is_directory=moved.is_dir())
                    elif kind == 'dangling':
                        path.symlink_to(external / 'missing')
                    elif kind == 'directory':
                        path.mkdir()
                    else:
                        path.write_bytes(b'NOT A DIRECTORY')
                before = self.inventory(container)
                error = None
                try:
                    release.build(build_root)
                except (OSError, ValueError) as exc:
                    error = exc
                self.assertEqual(self.inventory(container), before,
                                 'Rejected builds must preserve all source/output and external entries')
                self.assertIsInstance(error, ValueError, 'Output hazards must fail preflight')
        self.root = base

    def test_build_validates_all_sources_before_writing_outputs(self):
        release = load_release()
        for name in ('wiki/index.md', 'CHANGELOG.md', 'tools/release.py',
                     'wiki', '_setup/plugin/commands'):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as temp:
                self.root = Path(temp) / 'source'
                self.seed()
                self.put('CHANGELOG.md')
                self.put('tools/release.py')
                release.build(self.root)
                self.put('_setup/plugin/commands/audit.md', 'changed plugin source\n')
                external = Path(temp) / 'external'
                external.mkdir()
                (external / 'sentinel').write_bytes(b'EXTERNAL SENTINEL')
                path = self.root / name
                destination = external / 'moved'
                path.rename(destination)
                path.symlink_to(destination, target_is_directory=destination.is_dir())
                before = self.inventory(Path(temp))
                with self.assertRaisesRegex(ValueError, 'Symlink'):
                    release.build(self.root)
                self.assertEqual(self.inventory(Path(temp)), before)

    def test_check_validates_existing_snapshot_inventory_and_bytes(self):
        release = load_release()
        self.seed()
        self.put('CHANGELOG.md', 'original\n')
        snapshot = self.root / release.build(self.root)
        original = snapshot.read_bytes()
        with zipfile.ZipFile(snapshot) as archive:
            members = [(name, archive.read(name)) for name in archive.namelist()]
        variants = (
            [('unexpected.txt', b'EXTRA')] + members,
            members[1:],
            [(name, b'CORRUPTED' if name == 'README.md' else content)
             for name, content in members],
            members,  # Identical member bytes but not deterministic ZIP metadata.
        )
        for variant in variants:
            with self.subTest(names=[name for name, _ in variant]):
                with zipfile.ZipFile(snapshot, 'w') as archive:
                    for name, content in variant:
                        archive.writestr(name, content)
                before = self.inventory(self.root)
                errors = release.check(self.root)
                self.assertTrue(any('snapshot' in error.lower() for error in errors), errors)
                self.assertEqual(self.inventory(self.root), before)
        snapshot.write_bytes(b'NOT A ZIP')
        self.assertTrue(any('snapshot' in error.lower() for error in release.check(self.root)))
        snapshot.write_bytes(original)
        self.assertEqual(release.check(self.root), [])

    def test_check_detects_snapshot_public_only_source_drift(self):
        release = load_release()
        self.seed()
        self.put('CHANGELOG.md', 'original\n')
        release.build(self.root)
        self.put('CHANGELOG.md', 'public-only source drift\n')
        before = self.inventory(self.root)
        errors = release.check(self.root)
        self.assertTrue(any('snapshot' in error.lower() for error in errors), errors)
        self.assertEqual(self.inventory(self.root), before)

    def test_artifact_check_requires_snapshot_but_source_copy_check_does_not(self):
        release = load_release()
        self.seed()
        snapshot = self.root / release.build(self.root)
        self.assertEqual(release.check(self.root, artifact=True), [])
        source_copy = self.root / 'extracted'
        with zipfile.ZipFile(snapshot) as archive:
            archive.extractall(source_copy)
        self.assertFalse((source_copy / 'dist').exists())
        self.assertEqual(release.check(source_copy), [])
        before = self.inventory(self.root)
        errors = release.check(source_copy, artifact=True)
        self.assertTrue(any('snapshot' in error.lower() for error in errors), errors)
        command = [sys.executable, str(ROOT / 'tools/release.py'), 'check', '--artifact', '--root']
        checked = subprocess.run(command + [str(self.root)], capture_output=True, text=True)
        self.assertEqual(checked.returncode, 0, checked.stderr)
        self.assertEqual(checked.stdout, 'Release check passed\n')
        checked = subprocess.run(command + [str(source_copy)], capture_output=True, text=True)
        self.assertEqual(checked.returncode, 2, checked.stderr)
        self.assertIn('Missing required snapshot zip', checked.stderr)
        self.assertEqual(self.inventory(self.root), before)

    def test_check_detects_hash_seed_set_and_plugin_drift(self):
        release = load_release()
        self.seed()
        release.build(self.root)
        self.assertEqual(release.check(self.root), [])
        self.put('wiki/index.md', 'edited\n')
        self.assertTrue(any('hash' in e.lower() for e in release.check(self.root)))
        release.build(self.root)
        self.put('wiki/new.md')
        self.assertTrue(any('file set' in e.lower() for e in release.check(self.root)))
        release.build(self.root)
        self.put('_setup/plugin/commands/audit.md', 'different\n')
        self.assertTrue(any('plugin zip' in e.lower() for e in release.check(self.root)))
        manifest_path = self.root / 'template-manifest.json'
        self.assertTrue(any('hash' in e.lower() for e in release.check(self.root)))
        manifest = json.loads(manifest_path.read_text())
        manifest['files']['../../outside.md'] = '0' * 64
        manifest['schema'] = 999
        manifest_path.write_text(json.dumps(manifest))
        errors = release.check(self.root)
        self.assertTrue(any('metadata' in e.lower() for e in errors))
        self.assertTrue(any('file set' in e.lower() for e in errors))


if __name__ == '__main__':
    unittest.main()
