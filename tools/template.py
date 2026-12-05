"""Experimental local, offline Tustaruma init/check/apply tooling (Python 3.10+)."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata
import uuid


def digest(data):
    return hashlib.sha256(data).hexdigest()


def path_identity(name):
    """Comparison only: retain original spellings for paths and metadata."""
    return unicodedata.normalize('NFC', unicodedata.normalize('NFC', name).casefold())


def safe_path(root, name):
    """Reject nonportable paths and symlinks, including ancestor symlinks."""
    if not isinstance(name, str) or not name or '\\' in name or ':' in name:
        raise ValueError('Unsafe path: ' + repr(name))
    parts = name.split('/')
    if any(p in ('', '.', '..') or p.endswith((' ', '.')) for p in parts):
        raise ValueError('Unsafe path: ' + name)
    path = root / name
    for node in [path, *path.parents]:
        if node.is_symlink():
            raise ValueError('Symlink not allowed: ' + str(node))
        if node != path and node.exists() and not node.is_dir():
            raise ValueError('Destination ancestor is not a directory: ' + str(node))
    return path


def validate_manifest(data):
    if not isinstance(data, dict) or type(data.get('schema')) is not int or data.get('schema') != 2 or data.get('template') != 'tustaruma':
        raise ValueError('Unsupported template manifest; schema 2 ownership is required. No baseline migration is supported; use init in a new empty destination and migrate personal content manually.')
    if not isinstance(data.get('version'), str) or not re.fullmatch(r'\d+\.\d+\.\d+(?:-beta\.\d+)?', data['version']):
        raise ValueError('Invalid release version')
    files = data.get('files')
    if not isinstance(files, dict) or not files:
        raise ValueError('Manifest must declare files')
    ownership = data.get('ownership')
    if (not isinstance(ownership, dict) or ownership.keys() != files.keys()
            or any(not isinstance(label, str) or label not in ('template', 'user', 'integration') for label in ownership.values())):
        raise ValueError('Invalid or missing ownership: declare exactly one template|user|integration label per file. No baseline migration is supported; use init in a new empty destination and migrate personal content manually.')
    folded = set()
    for name, value in files.items():
        safe_path(Path('.'), name)
        if path_identity(name.split('/')[0]) in {'.git', '.template', 'template-manifest.json'}:
            raise ValueError('Reserved path: ' + name)
        if not isinstance(value, str) or not re.fullmatch('[0-9a-f]{64}', value):
            raise ValueError('Invalid file hash: ' + name)
        if path_identity(name) in folded:
            raise ValueError('Case/Unicode-colliding paths: ' + name)
        folded.add(path_identity(name))
    for name in folded:
        if any('/'.join(name.split('/')[:i]) in folded for i in range(1, len(name.split('/')))):
            raise ValueError('File/directory collision: ' + name)
    return data


def load_manifest(path):
    return validate_manifest(json.loads(path.read_text(encoding='utf-8')))


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp-' + uuid.uuid4().hex)
    try:
        temp.write_bytes(data)
        temp.replace(path)
    finally:
        if temp.exists():
            temp.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['init', 'check', 'apply'])
    parser.add_argument('--source', required=True, type=Path, help='Trusted extracted release folder')
    parser.add_argument('--vault', required=True, type=Path, help='Private destination, never the public template')
    parser.add_argument('--keep-local', action='append', default=[], metavar='PATH', help='Explicitly retain a named conflicting file after reviewing it (repeatable)')
    args = parser.parse_args()
    if args.command == 'init' and args.keep_local:
        raise ValueError('--keep-local is only for upgrades')
    source = args.source.expanduser().absolute()
    vault = args.vault.expanduser().absolute()
    safe_path(source, 'template-manifest.json')
    safe_path(vault, '.template/state.json')
    safe_path(vault, '.template/backups/operation')
    if source.resolve() == vault.resolve() or source.resolve() in vault.resolve().parents or vault.resolve() in source.resolve().parents:
        raise ValueError('Source and vault must be separate, non-nested directories')
    manifest = load_manifest(source / 'template-manifest.json')
    payload = {}
    for name, expected in manifest['files'].items():
        payload[name] = safe_path(source, name).read_bytes()
        if digest(payload[name]) != expected:
            raise ValueError('Release hash mismatch: ' + name)
        target = safe_path(vault, name)
        if target.exists() and not target.is_file():
            raise ValueError('Destination is not a file: ' + name)
    state = safe_path(vault, '.template/state.json')
    removed, conflicts, preserved = [], [], []
    if args.command == 'init':
        if vault.exists() and any(vault.iterdir()):
            raise ValueError('init requires an empty destination; existing vaults need a reviewed migration')
        changes = list(manifest['files'])
        history = dict(manifest['ownership'])
    else:
        if not state.is_file():
            raise ValueError('Missing installed baseline. No baseline migration is supported; use init in a new empty destination and migrate personal content manually.')
        baseline = load_manifest(state)
        # Private state adds an append-only ownership map to the release fields.
        # Include removed paths and user seeds that upgrades never installed.
        history = baseline.get('ownership_history')
        if (not isinstance(history, dict)
                or any(not isinstance(label, str) or label not in ('template', 'user', 'integration') for label in history.values())
                or any(history.get(name) != label for name, label in baseline['ownership'].items())):
            raise ValueError('Invalid ownership history; No baseline migration is supported; use init in a new empty destination and migrate personal content manually.')
        known = {}
        for name in history:
            safe_path(vault, name)
            identity = path_identity(name)
            if identity in known:
                raise ValueError('Ambiguous ownership history: ' + known[identity] + ' / ' + name)
            known[identity] = name
        for name, label in manifest['ownership'].items():
            previous = known.get(path_identity(name))
            if previous is not None:
                if previous != name:
                    raise ValueError('Path migration is not supported: ' + previous + ' -> ' + name)
                if history[previous] != label:
                    raise ValueError('Ownership transition is not supported: ' + name)
        history = dict(history, **manifest['ownership'])
        def version_key(version):
            core, _, beta = version.partition('-beta.')
            return (*map(int, core.split('.')), 0 if beta else 1, int(beta) if beta else 0)
        if version_key(manifest['version']) < version_key(baseline['version']):
            raise ValueError('Downgrades are not supported')
        release_fields = ('schema', 'template', 'version', 'files', 'ownership')
        if manifest['version'] == baseline['version'] and any(manifest[key] != baseline[key] for key in release_fields):
            raise ValueError('Release changed without a version bump')
        changes = []
        removed = sorted(set(baseline['files']) - set(manifest['files']))
        for name, new_hash in manifest['files'].items():
            if manifest['ownership'][name] == 'user':
                preserved.append(name)
                continue
            old_hash = baseline['files'].get(name)
            if old_hash == new_hash:
                continue
            target = safe_path(vault, name)
            local_hash = digest(target.read_bytes()) if target.exists() else None
            if local_hash != new_hash:
                if local_hash != old_hash:
                    conflicts.append(name)
                else:
                    changes.append(name)
    keep = set(args.keep_local)
    if keep - set(conflicts):
        raise ValueError('--keep-local must name an actual conflict: ' + ', '.join(sorted(keep - set(conflicts))))
    conflicts = [name for name in conflicts if name not in keep]
    print(json.dumps({'version': manifest['version'], 'updates': changes, 'conflicts': conflicts, 'kept_local': sorted(keep), 'preserved_seed_only': sorted(preserved), 'retained_upstream_removals': removed}, indent=2))
    if conflicts:
        raise ValueError('Conflict: review local and incoming files; nothing changed')
    if args.command == 'check':
        return
    vault.mkdir(parents=True, exist_ok=True)
    before = {name: (safe_path(vault, name).read_bytes() if safe_path(vault, name).exists() else None) for name in changes}
    before['.template/state.json'] = state.read_bytes() if state.exists() else None
    if args.command == 'apply':
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '-' + uuid.uuid4().hex
        backup = safe_path(vault, '.template/backups/' + stamp)
        for name, data in before.items():
            if data is not None:
                saved = safe_path(backup / 'files', name)
                atomic_write(saved, data)
        atomic_write(backup / 'restore.json', json.dumps({'new_files': [n for n, b in before.items() if b is None]}, indent=2).encode())
        print('Backup (private):', backup)
    try:
        for name in changes:
            atomic_write(safe_path(vault, name), payload[name])
        atomic_write(state, (json.dumps(dict(manifest, ownership_history=history), indent=2) + '\n').encode())
    except OSError as error:
        failures = []
        for name, data in before.items():
            try:
                target = safe_path(vault, name)
                if data is None:
                    if target.exists():
                        target.unlink()
                else:
                    atomic_write(target, data)
            except (OSError, ValueError) as recovery_error:
                failures.append(name + ': ' + str(recovery_error))
        if failures:
            raise OSError('Rollback incomplete after ' + str(error) + '; ' + '; '.join(failures)) from error
        raise


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as error:
        print('Error:', error, file=sys.stderr)
        sys.exit(2)
