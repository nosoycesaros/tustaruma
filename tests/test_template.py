import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / 'tools/template.py'


class UpgradeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / 'release'
        self.source.mkdir()
        self.vault = self.root / 'private'
        self.release('0.1.0-beta.1', {'AGENTS.md': 'rules v1', 'resources/me.md': 'placeholder'})

    def release(self, version, files, ownership=None):
        hashes = {}
        for name, content in files.items():
            path = self.source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
            hashes[name] = hashlib.sha256(path.read_bytes()).hexdigest()
        ownership = ownership if ownership is not None else {name: ('integration' if name == 'AGENTS.md' else 'user' if name == 'resources/me.md' else 'template') for name in files}
        (self.source / 'template-manifest.json').write_text(json.dumps({'schema': 2, 'template': 'tustaruma', 'version': version, 'files': hashes, 'ownership': ownership}))

    def run_tool(self, command, expected=0):
        result = subprocess.run([sys.executable, str(TOOL), command, '--source', str(self.source), '--vault', str(self.vault)], capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_rejects_unsupported_or_incomplete_ownership_without_migration(self):
        path = self.source / 'template-manifest.json'
        valid = json.loads(path.read_text())
        variants = [dict(valid, schema=1), dict(valid, schema=3),
                    {k: v for k, v in valid.items() if k != 'ownership'},
                    dict(valid, ownership={}), dict(valid, ownership=[]),
                    dict(valid, ownership={'AGENTS.md': 'integration'}),
                    dict(valid, ownership=dict(valid['ownership'], extra='user'))]
        for label in ['User', 'managed', '', None, [], 1]:
            variants.append(dict(valid, ownership=dict(valid['ownership'], **{'AGENTS.md': label})))
        for manifest in variants:
            with self.subTest(manifest=manifest):
                path.write_text(json.dumps(manifest))
                message = self.failure('init')
                self.assertIn('No baseline migration', message)
                self.assertIn('init', message)
                self.assertFalse(self.vault.exists())
        path.write_text(json.dumps(valid))
        self.run_tool('init')
        state = self.vault / '.template/state.json'
        state.write_text(json.dumps(dict(valid, schema=1)))
        self.assertIn('No baseline migration', self.failure('apply'))

    def test_user_owned_seeds_are_never_upgraded_or_recreated(self):
        self.run_tool('init')
        (self.vault / 'new-personal.md').write_text('existing personal file')
        for version, local in [('0.1.0-beta.2', 'placeholder'), ('0.1.0-beta.3', None), ('0.1.0-beta.4', 'custom')]:
            target = self.vault / 'resources/me.md'
            if local is None:
                target.unlink()
            else:
                target.write_text(local)
            self.release(version, {'AGENTS.md': 'new rules', 'resources/me.md': 'new seed',
                                   'new-personal.md': 'incoming', 'missing-personal.md': 'incoming'},
                         {'AGENTS.md': 'integration', 'resources/me.md': 'user',
                          'new-personal.md': 'user', 'missing-personal.md': 'user'})
            preview = json.loads(self.run_tool('check'))
            self.assertEqual(preview['conflicts'], [])
            self.assertEqual(set(preview['preserved_seed_only']), {'resources/me.md', 'new-personal.md', 'missing-personal.md'})
            self.run_tool('apply')
            self.assertEqual(target.read_text() if target.exists() else None, local)
            self.assertFalse((self.vault / 'missing-personal.md').exists())
            self.assertEqual((self.vault / 'new-personal.md').read_text(), 'existing personal file')

    def snapshot(self):
        return {str(p.relative_to(self.vault)): p.read_bytes() if p.is_file() else None
                for p in self.vault.rglob('*')}

    def test_ownership_transitions_are_rejected_before_writes(self):
        self.release('0.1.0-beta.1', {'AGENTS.md': 'rules v1', 'resources/me.md': 'placeholder', 'GUIDE.md': 'guide'})
        self.run_tool('init')
        before = self.snapshot()
        for path, label in [('AGENTS.md', 'template'), ('AGENTS.md', 'user'),
                            ('resources/me.md', 'template'), ('resources/me.md', 'integration'),
                            ('GUIDE.md', 'user'), ('GUIDE.md', 'integration')]:
            ownership = {'AGENTS.md': 'integration', 'resources/me.md': 'user', 'GUIDE.md': 'template'}
            ownership[path] = label
            self.release('0.1.0-beta.2', {'AGENTS.md': 'new', 'resources/me.md': 'new', 'GUIDE.md': 'new'}, ownership)
            for command in ['check', 'apply']:
                self.assertIn('Ownership transition', self.failure(command))
                self.assertEqual(self.snapshot(), before)

    def test_unicode_alias_upgrades_are_rejected_without_mutation(self):
        for original, alias in [('caf\u00e9.md', 'cafe\u0301.md'), ('cafe\u0301.md', 'caf\u00e9.md'),
                                ('Stra\u00df\u00e9.md', 'STRASSE\u0301.MD'), ('GUIDE.md', 'guide.md')]:
            for owner, incoming in [('user', 'template'), ('user', 'user'),
                                    ('template', 'template'), ('integration', 'integration')]:
                with self.subTest(original=original, owner=owner, incoming=incoming):
                    self.vault = self.root / ('vault-' + str(len(list(self.root.iterdir()))))
                    self.release('0.1.0-beta.1', {original: 'user seed'}, {original: owner})
                    self.run_tool('init')
                    state = json.loads((self.vault / '.template/state.json').read_text())
                    self.assertEqual(state['ownership_history'], {original: owner})
                    before = self.snapshot()
                    for version, content in [('0.1.0-beta.2', 'user seed'),
                                             ('0.1.0-beta.3', 'replacement')]:
                        self.release(version, {alias: content}, {alias: incoming})
                        for command in ['check', 'apply']:
                            self.assertIn('Path migration is not supported', self.failure(command))
                            self.assertEqual(self.snapshot(), before)
                            self.assertEqual((self.vault / original).read_text(), 'user seed')

    def test_unicode_manifest_aliases_and_prefix_collisions_are_rejected(self):
        self.run_tool('init')
        before = self.snapshot()
        for first, second in [('caf\u00e9.md', 'cafe\u0301.md'),
                              ('Stra\u00df\u00e9.md', 'STRASSE\u0301.MD'),
                              ('\u0390.md', '\u03b9\u0308\u0301.md')]:
            with self.subTest(first=first, second=second):
                self.release('0.1.0-beta.2', {first: 'seed', second: 'seed'})
                for command in ['check', 'apply']:
                    self.assertIn('Case/Unicode-colliding paths', self.failure(command))
                    self.assertEqual(self.snapshot(), before)
                self.vault = self.root / 'empty'
                self.assertIn('Case/Unicode-colliding paths', self.failure('init'))
                self.assertFalse(self.vault.exists())
                self.vault = self.root / 'private'
        for first, second in [('caf\u00e9', 'cafe\u0301/child.md'),
                              ('Stra\u00df\u00e9', 'STRASSE\u0301/child.md')]:
            with self.subTest(prefix=first):
                manifest = {'schema': 2, 'template': 'tustaruma', 'version': '0.1.0-beta.2',
                            'files': {first: '0' * 64, second: '0' * 64},
                            'ownership': {first: 'template', second: 'template'}}
                (self.source / 'template-manifest.json').write_text(json.dumps(manifest))
                for command in ['check', 'apply']:
                    self.assertIn('File/directory collision', self.failure(command))
                    self.assertEqual(self.snapshot(), before)

    def test_ambiguous_unicode_ownership_history_is_rejected_without_mutation(self):
        self.run_tool('init')
        state_path = self.vault / '.template/state.json'
        baseline = json.loads(state_path.read_text())
        self.release('0.1.0-beta.2', {'AGENTS.md': 'new rules'})
        for first, second in [('caf\u00e9.md', 'cafe\u0301.md'),
                              ('cafe\u0301.md', 'caf\u00e9.md'),
                              ('Stra\u00df\u00e9.md', 'STRASSE\u0301.MD'),
                              ('AGENTS.md', 'agents.md')]:
            for label in ['user', 'template']:
                with self.subTest(first=first, second=second, label=label):
                    history = dict(baseline['ownership_history'])
                    history.setdefault(first, 'user')
                    history[second] = label
                    state_path.write_text(json.dumps(dict(baseline, ownership_history=history)))
                    before = self.snapshot()
                    for command in ['check', 'apply']:
                        self.assertIn('Ambiguous ownership history', self.failure(command))
                        self.assertEqual(self.snapshot(), before)

    def test_unicode_aliases_of_removed_and_uninstalled_paths_are_rejected(self):
        self.release('0.1.0-beta.1', {'AGENTS.md': 'rules', 'caf\u00e9.md': 'seed'},
                     {'AGENTS.md': 'integration', 'caf\u00e9.md': 'user'})
        self.run_tool('init')
        self.release('0.1.0-beta.2', {'AGENTS.md': 'rules', 'Stra\u00df\u00e9.md': 'seed'},
                     {'AGENTS.md': 'integration', 'Stra\u00df\u00e9.md': 'user'})
        self.run_tool('apply')
        self.assertFalse((self.vault / 'Stra\u00df\u00e9.md').exists())
        self.release('0.1.0-beta.3', {'AGENTS.md': 'rules'})
        self.run_tool('apply')
        before = self.snapshot()
        for alias in ['cafe\u0301.md', 'STRASSE\u0301.MD']:
            for owner in ['user', 'template']:
                with self.subTest(alias=alias, owner=owner):
                    self.release('0.1.0-beta.4', {alias: 'seed'}, {alias: owner})
                    for command in ['check', 'apply']:
                        self.assertIn('Path migration is not supported', self.failure(command))
                        self.assertEqual(self.snapshot(), before)

    def test_unchanged_unicode_spellings_are_preserved_in_io_and_metadata(self):
        for name in ['caf\u00e9.md', 'cafe\u0301.md', 'ASCII.md']:
            with self.subTest(name=name):
                self.vault = self.root / ('vault-' + str(len(list(self.root.iterdir()))))
                self.release('0.1.0-beta.1', {name: 'old'})
                self.run_tool('init')
                before = self.snapshot()
                self.release('0.1.0-beta.2', {name: 'new'})
                self.assertEqual(json.loads(self.run_tool('check'))['updates'], [name])
                self.assertEqual(self.snapshot(), before)
                self.run_tool('apply')
                self.assertEqual((self.vault / name).read_text(), 'new')
                state = json.loads((self.vault / '.template/state.json').read_text())
                for field in ['files', 'ownership', 'ownership_history']:
                    self.assertEqual(list(state[field]), [name])
                backups = list((self.vault / '.template/backups').glob('*/files'))
                self.assertEqual(len(backups), 1)
                self.assertEqual((backups[0] / name).read_text(), 'old')

    def test_removed_ownership_history_and_uninstalled_seeds_cannot_be_reclassified(self):
        self.run_tool('init')
        self.release('0.1.0-beta.2', {'AGENTS.md': 'v2', 'new-user.md': 'seed'},
                     {'AGENTS.md': 'integration', 'new-user.md': 'user'})
        self.run_tool('apply')
        self.assertFalse((self.vault / 'new-user.md').exists())
        self.run_tool('check')  # Private history must not change same-version comparison.
        self.release('0.1.0-beta.3', {'AGENTS.md': 'v3'})
        self.run_tool('apply')
        before = self.snapshot()
        for name in ['resources/me.md', 'new-user.md']:
            self.release('0.1.0-beta.4', {'AGENTS.md': 'v4', name: 'seed'},
                         {'AGENTS.md': 'integration', name: 'template'})
            self.assertIn('Ownership transition', self.failure('apply'))
            self.assertEqual(self.snapshot(), before)

    def test_backup_payload_restore_json_cannot_collide_with_metadata(self):
        self.release('0.1.0-beta.1', {'AGENTS.md': 'rules v1', 'restore.json': 'precious payload'})
        self.run_tool('init')
        old_state = (self.vault / '.template/state.json').read_bytes()
        self.release('0.1.0-beta.2', {'AGENTS.md': 'rules v2', 'restore.json': 'replacement', 'new.md': 'new'})
        self.run_tool('apply')
        operations = list((self.vault / '.template/backups').iterdir())
        self.assertEqual(len(operations), 1)
        operation = operations[0]
        self.assertTrue((operation / 'files/restore.json').is_file(), 'payload must have its own backup namespace')
        self.assertEqual((operation / 'files/restore.json').read_text(), 'precious payload')
        self.assertEqual((operation / 'files/.template/state.json').read_bytes(), old_state)
        self.assertEqual(json.loads((operation / 'restore.json').read_text()), {'new_files': ['new.md']})

    def test_file_ancestor_conflicts_are_preflighted_without_any_changes(self):
        self.run_tool('init')
        (self.vault / 'private').write_text('blocking file')
        before = self.snapshot()
        self.release('0.1.0-beta.2', {'AGENTS.md': 'new rules', 'private/guide.md': 'guide'})
        for command in ['check', 'apply']:
            with self.subTest(command=command):
                self.assertIn('ancestor', self.failure(command))
                self.assertEqual(self.snapshot(), before)

    def test_backup_ancestor_conflicts_are_also_preflighted(self):
        self.run_tool('init')
        (self.vault / '.template/backups').write_text('blocking file')
        before = self.snapshot()
        self.release('0.1.0-beta.2', {'AGENTS.md': 'new rules'})
        for command in ['check', 'apply']:
            with self.subTest(command=command):
                self.assertIn('ancestor', self.failure(command))
                self.assertEqual(self.snapshot(), before)

    def test_missing_baseline_is_not_fabricated(self):
        self.vault.mkdir()
        (self.vault / 'personal.md').write_text('private')
        before = self.snapshot()
        for command in ['check', 'apply']:
            self.assertIn('No baseline migration', self.failure(command))
            self.assertEqual(self.snapshot(), before)

    def test_init_seeds_empty_vault_without_git(self):
        self.run_tool('init')
        self.assertEqual((self.vault / 'AGENTS.md').read_text(), 'rules v1')
        self.assertEqual((self.vault / 'resources/me.md').read_text(), 'placeholder')
        self.assertTrue((self.vault / '.template/state.json').is_file())
        state = json.loads((self.vault / '.template/state.json').read_text())
        self.assertEqual(state['schema'], 2)
        self.assertEqual(state['ownership_history'], state['ownership'])
        self.assertFalse((self.vault / '.git').exists())

    def test_check_is_read_only_and_apply_preserves_personal_changes(self):
        self.run_tool('init')
        (self.vault / 'resources/me.md').write_text('my private identity')
        self.release('0.1.0-beta.2', {'AGENTS.md': 'rules v2', 'resources/me.md': 'placeholder', 'GUIDE.md': 'new guide'})
        preview = self.run_tool('check')
        self.assertIn('AGENTS.md', preview)
        self.assertEqual((self.vault / 'AGENTS.md').read_text(), 'rules v1')
        self.run_tool('apply')
        self.assertEqual((self.vault / 'AGENTS.md').read_text(), 'rules v2')
        self.assertEqual((self.vault / 'resources/me.md').read_text(), 'my private identity')
        self.assertEqual((self.vault / 'GUIDE.md').read_text(), 'new guide')
        self.assertTrue(list((self.vault / '.template/backups').glob('*/files/AGENTS.md')))
        self.run_tool('apply')

    def test_conflicts_abort_entire_upgrade_and_keep_baseline(self):
        self.run_tool('init')
        (self.vault / 'AGENTS.md').write_text('private')
        state = (self.vault / '.template/state.json').read_bytes()
        self.release('0.1.0-beta.2', {'AGENTS.md': 'rules v2', 'resources/me.md': 'changed placeholder'})
        self.assertIn('Conflict', self.failure('apply'))
        self.assertEqual((self.vault / 'AGENTS.md').read_text(), 'private')
        self.assertEqual((self.vault / '.template/state.json').read_bytes(), state)

    def failure(self, command):
        result = subprocess.run([sys.executable, str(TOOL), command, '--source', str(self.source), '--vault', str(self.vault)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_untracked_files_and_upstream_removals_are_preserved(self):
        self.run_tool('init')
        (self.vault / 'journal.md').write_text('private journal')
        self.release('0.1.0-beta.2', {'AGENTS.md': 'rules v2'})
        self.run_tool('apply')
        self.assertEqual((self.vault / 'journal.md').read_text(), 'private journal')
        self.assertEqual((self.vault / 'resources/me.md').read_text(), 'placeholder')

    def test_manifest_paths_cannot_escape_source_or_vault(self):
        outside = self.root / 'escape.md'
        outside.write_text('do not touch')
        self.release('0.1.0-beta.1', {'../escape.md': 'do not touch'})
        self.failure('init')
        self.assertFalse(self.vault.exists())

    def test_hash_mismatch_fails_before_writing(self):
        (self.source / 'AGENTS.md').write_text('tampered')
        self.failure('init')
        self.assertFalse(self.vault.exists())

    def test_symlink_source_is_rejected(self):
        (self.source / 'AGENTS.md').unlink()
        (self.root / 'outside').write_text('rules v1')
        (self.source / 'AGENTS.md').symlink_to(self.root / 'outside')
        self.failure('init')
        self.assertFalse(self.vault.exists())

    def test_symlink_destination_directory_is_rejected(self):
        self.run_tool('init')
        (self.vault / 'resources/me.md').unlink()
        (self.vault / 'resources').rmdir()
        external = self.root / 'external'
        external.mkdir()
        (external / 'me.md').write_text('placeholder')
        (self.vault / 'resources').symlink_to(external, target_is_directory=True)
        self.release('0.1.0-beta.2', {'resources/me.md': 'new'})
        self.failure('apply')
        self.assertEqual((external / 'me.md').read_text(), 'placeholder')

    def test_reserved_paths_are_rejected(self):
        for name in ['.git/config', '.template/state.json', 'a\\\\b', '/absolute', 'x/../y']:
            manifest = {'schema': 2, 'template': 'tustaruma', 'version': '0.1.0-beta.1', 'files': {name: '0' * 64}, 'ownership': {name: 'template'}}
            (self.source / 'template-manifest.json').write_text(json.dumps(manifest))
            self.failure('init')
        self.assertFalse(self.vault.exists())

    def test_downgrades_and_mutated_same_version_are_rejected(self):
        self.release('0.2.0-beta.1', {'AGENTS.md': 'new'})
        self.run_tool('init')
        self.release('0.1.0-beta.9', {'AGENTS.md': 'old'})
        self.failure('apply')
        self.release('0.2.0-beta.1', {'AGENTS.md': 'mutated'})
        self.failure('apply')
        self.assertEqual((self.vault / 'AGENTS.md').read_text(), 'new')

    def test_init_refuses_nonempty_existing_vault(self):
        self.vault.mkdir()
        (self.vault / 'private.md').write_text('private')
        self.failure('init')
        self.assertEqual(list(self.vault.iterdir()), [self.vault / 'private.md'])

    def test_midwrite_failure_restores_old_files_and_state(self):
        import importlib.util
        from unittest.mock import patch
        spec = importlib.util.spec_from_file_location('template_tool', TOOL)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.run_tool('init')
        old_state = (self.vault / '.template/state.json').read_bytes()
        self.release('0.1.0-beta.2', {'AGENTS.md': 'new', 'nested/new.md': 'new', 'GUIDE.md': 'new'})
        original = module.atomic_write
        failed = False
        def fail_once(path, data):
            nonlocal failed
            if path == self.vault / 'GUIDE.md' and not failed:
                failed = True
                raise OSError('simulated disk error')
            return original(path, data)
        with patch.object(sys, 'argv', [str(TOOL), 'apply', '--source', str(self.source), '--vault', str(self.vault)]), patch.object(module, 'atomic_write', side_effect=fail_once):
            with self.assertRaises(OSError):
                module.main()
        self.assertEqual((self.vault / 'AGENTS.md').read_text(), 'rules v1')
        self.assertEqual((self.vault / '.template/state.json').read_bytes(), old_state)
        self.assertFalse((self.vault / 'nested/new.md').exists())

    def test_state_write_failure_removes_new_payloads_and_restores_state(self):
        import importlib.util
        from unittest.mock import patch
        spec = importlib.util.spec_from_file_location('template_tool', TOOL)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.run_tool('init')
        old_state = (self.vault / '.template/state.json').read_bytes()
        self.release('0.1.0-beta.2', {'AGENTS.md': 'new', 'nested/new.md': 'new'})
        original = module.atomic_write
        failed = False
        def fail_once(path, data):
            nonlocal failed
            if path == self.vault / '.template/state.json' and not failed:
                failed = True
                original(path, data)  # Simulate failure after replacement too.
                raise OSError('state write failed')
            return original(path, data)
        with patch.object(sys, 'argv', [str(TOOL), 'apply', '--source', str(self.source), '--vault', str(self.vault)]), patch.object(module, 'atomic_write', side_effect=fail_once):
            with self.assertRaisesRegex(OSError, 'state write failed'):
                module.main()
        self.assertEqual((self.vault / 'AGENTS.md').read_text(), 'rules v1')
        self.assertEqual((self.vault / '.template/state.json').read_bytes(), old_state)
        self.assertFalse((self.vault / 'nested/new.md').exists())

    def test_rollback_attempts_all_recoveries_and_reports_failures(self):
        import importlib.util
        from unittest.mock import patch
        spec = importlib.util.spec_from_file_location('template_tool', TOOL)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.release('0.1.0-beta.1', {'AGENTS.md': 'rules v1', 'GUIDE.md': 'old guide'})
        self.run_tool('init')
        old_state = (self.vault / '.template/state.json').read_bytes()
        self.release('0.1.0-beta.2', {'AGENTS.md': 'new', 'GUIDE.md': 'new guide', 'new.md': 'new'})
        original = module.atomic_write
        recovering = False
        def fail_write_and_recovery(path, data):
            nonlocal recovering
            if path == self.vault / '.template/state.json' and not recovering:
                recovering = True
                original(path, data)
                raise OSError('state write failed')
            if recovering and path == self.vault / 'AGENTS.md':
                raise OSError('recovery denied')
            return original(path, data)
        with patch.object(sys, 'argv', [str(TOOL), 'apply', '--source', str(self.source), '--vault', str(self.vault)]), patch.object(module, 'atomic_write', side_effect=fail_write_and_recovery):
            with self.assertRaises(OSError) as caught:
                module.main()
        self.assertEqual((self.vault / 'GUIDE.md').read_text(), 'old guide')
        self.assertFalse((self.vault / 'new.md').exists())
        self.assertEqual((self.vault / '.template/state.json').read_bytes(), old_state)
        self.assertIn('Rollback incomplete', str(caught.exception))
        self.assertIn('AGENTS.md', str(caught.exception))
        self.assertIn('recovery denied', str(caught.exception))
        self.assertIn('state write failed', str(caught.exception))

    def test_explicit_keep_local_resolves_only_named_conflict(self):
        self.run_tool('init')
        (self.vault / 'AGENTS.md').write_text('custom rules')
        self.release('0.1.0-beta.2', {'AGENTS.md': 'new rules', 'resources/me.md': 'new seed'})
        result = subprocess.run([sys.executable, str(TOOL), 'apply', '--source', str(self.source), '--vault', str(self.vault), '--keep-local', 'AGENTS.md'], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.vault / 'resources/me.md').read_text(), 'placeholder')
        self.assertEqual((self.vault / 'AGENTS.md').read_text(), 'custom rules')
        self.run_tool('check')


if __name__ == '__main__':
    unittest.main()
