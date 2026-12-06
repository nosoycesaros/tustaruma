"""Offline, stdlib-only public release builder and validator (Python 3.10+)."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

VERSION = '0.1.0-beta.1'
SKILLS = ('draft-communication', 'meeting-notes-ingest', 'second-brain-onboarding',
          'second-brain-scaffold', 'second-brain-workspace', 'session-audit', 'wiki-refresh')
INSTALL_ROOT = ('README.md', 'START-HERE.md', 'AGENTS.md', 'CLAUDE.md',
                'GUIDE.md', 'MEMORY.md', 'UPGRADE.md', 'OWNERSHIP.md', 'LICENSE')
PUBLIC_ROOT = ('CHANGELOG.md', 'MAINTAINERS.md', 'CONTRIBUTING.md',
               'SECURITY.md', '.gitignore')
OBSIDIAN = ('app.json', 'appearance.json', 'community-plugins.json',
            'core-plugins.json', 'graph.json')
JUNK = {'.git', '.template', '__pycache__', '.DS_Store', 'node_modules',
        '.venv', 'venv', '.pytest_cache'}


def clean(name):
    return not any(part in JUNK or part.startswith('._') for part in Path(name).parts)


def select(root, patterns):
    """Select only explicit public patterns; never dereference symlinks."""
    names = set()
    for pattern in patterns:
        for path in root.glob(pattern):
            name = path.relative_to(root).as_posix()
            if not clean(name):
                continue
            if any((root / Path(*Path(name).parts[:i])).is_symlink()
                   for i in range(1, len(Path(name).parts) + 1)):
                raise ValueError('Symlink in release source: ' + name)
            if path.is_file():
                names.add(name)
    return sorted(names)


def plugin_files(root):
    return select(root, ('_setup/plugin/.claude-plugin/plugin.json',
                         '_setup/plugin/commands/*.md', '_setup/plugin/skills/**/*.md'))


def seed_files(root):
    patterns = (*INSTALL_ROOT, '_setup/ROUTINES.md', '_setup/second-brain-plugin.zip',
                '.agents/defaults/**/*.md',
                *('.agents/skills/' + skill + '/**/*.md' for skill in SKILLS),
                'resources/**/*.md', 'wiki/**/*.md',
                'workstations/**/*.md', 'tools/template.py',
                *('.obsidian/' + name for name in OBSIDIAN))
    return sorted(set(select(root, patterns) + plugin_files(root)))


def public_files(root):
    return sorted(set(seed_files(root) + select(root, (*PUBLIC_ROOT,
        'tools/*.py', 'tests/*.py', '.github/workflows/*.yml',
        '.github/workflows/*.yaml', 'template-manifest.json',
        'openspec/**/*.md', 'openspec/**/*.yaml'))))


def ownership(name):
    """Classify declared seed files; never infer user data from hash equality."""
    path = Path(name)
    if name.startswith('.agents/'):
        return 'template'
    if path.name in ('AGENTS.md', 'CLAUDE.md'):
        return 'integration'
    if path.name == 'MEMORY.md' or name.startswith(('resources/', '.obsidian/')):
        return 'user'
    if name.startswith('wiki/'):
        return 'template' if name == 'wiki/SCHEMA.md' or path.name == '_template.md' else 'user'
    if name.startswith('workstations/') and 'resources' in path.parts:
        return 'user'
    return 'template'


def archive_bytes(root, names, prefix=''):
    output = io.BytesIO()
    # ZIP_STORED avoids compressor/library-version differences across platforms.
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_STORED) as archive:
        for name in sorted(names):
            member = name[len(prefix):] if prefix else name
            info = zipfile.ZipInfo(member, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, (root / name).read_bytes())
    return output.getvalue()


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def preflight_outputs(root):
    """Reject unsafe output entries and every existing ancestor before writing."""
    target = 'dist/second-brain-template-' + VERSION + '.zip'
    for name in ('_setup/second-brain-plugin.zip', 'template-manifest.json', target):
        path = (root / name).absolute()
        for ancestor in reversed(path.parents):
            if ancestor.is_symlink():
                raise ValueError('Symlink in release output ancestor: ' + str(ancestor))
            if ancestor.exists() and not ancestor.is_dir():
                raise ValueError('Release output ancestor is not a directory: ' + str(ancestor))
        if path.is_symlink():
            raise ValueError('Symlink in release output: ' + str(path))
        if path.exists() and not path.is_file():
            raise ValueError('Release output is not a regular file: ' + str(path))
    return target


def build(root):
    root = Path(root)
    target = preflight_outputs(root)
    # Validate the complete source allowlist before creating or replacing outputs.
    public_files(root)
    plugin = root / '_setup/second-brain-plugin.zip'
    plugin.parent.mkdir(parents=True, exist_ok=True)
    plugin.write_bytes(archive_bytes(root, plugin_files(root), '_setup/plugin/'))
    names = seed_files(root)
    manifest = {'schema': 2, 'template': 'tustaruma', 'version': VERSION,
                'files': {name: sha256(root / name) for name in names},
                'ownership': {name: ownership(name) for name in names}}
    (root / 'template-manifest.json').write_bytes(
        (json.dumps(manifest, indent=2, sort_keys=True) + '\n').encode('utf-8'))
    (root / target).parent.mkdir(parents=True, exist_ok=True)
    (root / target).write_bytes(archive_bytes(root, public_files(root)))
    return target


def check(root, *, artifact=False):
    """Validate read-only; artifact=True requires the otherwise optional snapshot."""
    root = Path(root)
    errors = []
    for name in (*INSTALL_ROOT, '.agents/defaults/AGENTS.md', 'resources/personal-rules.md'):
        if not (root / name).is_file():
            errors.append('Missing required root document: ' + name)
    entry = root / 'AGENTS.md'
    if entry.is_file():
        entry_text = entry.read_text(encoding='utf-8')
        if any(target not in entry_text for target in ('.agents/defaults/AGENTS.md', 'resources/personal-rules.md')):
            errors.append('Root AGENTS routing must reference maintained defaults and personal rules')
    expected = seed_files(root)
    try:
        manifest = json.loads((root / 'template-manifest.json').read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        return ['Invalid or missing template-manifest.json: ' + str(exc)]
    if not isinstance(manifest, dict):
        return ['Invalid manifest metadata: expected object']
    if (manifest.get('schema'), manifest.get('template'), manifest.get('version')) != (2, 'tustaruma', VERSION):
        errors.append('Invalid manifest metadata')
    files = manifest.get('files')
    if not isinstance(files, dict):
        return errors + ['Invalid manifest files mapping']
    if set(files) != set(expected):
        errors.append('Manifest file set mismatch; missing=' + repr(sorted(set(expected) - set(files)))
                      + '; extra=' + repr(sorted(set(files) - set(expected))))
    owners = manifest.get('ownership')
    if not isinstance(owners, dict) or owners != {name: ownership(name) for name in expected}:
        errors.append('Manifest ownership mismatch')
    # Only access allowlisted names, never untrusted manifest paths.
    for name in expected:
        if files.get(name) != sha256(root / name):
            errors.append('Manifest hash mismatch: ' + name)
    plugin = root / '_setup/second-brain-plugin.zip'
    expected_plugin = archive_bytes(root, plugin_files(root), '_setup/plugin/')
    if not plugin.is_file() or plugin.read_bytes() != expected_plugin:
        errors.append('Plugin zip does not match deterministic source build')
    for name in public_files(root):
        if name.endswith('.zip'):
            continue
        try:
            text = (root / name).read_text(encoding='utf-8')
        except UnicodeError:
            errors.append('Invalid UTF-8: ' + name)
            continue
        if ('celo' + 'nis') in text.casefold():
            errors.append('Employer reference in release file: ' + name)
        if name.endswith('.json'):
            try:
                json.loads(text)
            except ValueError:
                errors.append('Invalid JSON: ' + name)
        if name.endswith('.md') and re.search(
                r'(?i)(?:/(?:Users|home)/[^\s`]+|[A-Z]:[\\/](?:Users|Documents and Settings)[\\/][^\s`]+)', text):
            errors.append('Developer-specific absolute path in public docs: ' + name)
    required_skills = SKILLS
    canonical = set(select(root, tuple('.agents/skills/' + skill + '/SKILL.md' for skill in SKILLS)))
    for skill in required_skills:
        name = '.agents/skills/' + skill + '/SKILL.md'
        if name not in canonical:
            errors.append('Missing canonical skill: ' + name)
    adapters = select(root, ('_setup/plugin/commands/*.md', '_setup/plugin/skills/*/SKILL.md'))
    for name in adapters:
        text = (root / name).read_text(encoding='utf-8')
        targets = re.findall(r'\.agents/skills/[^\s`\"<>]+/SKILL\.md', text)
        if not targets or any(target not in canonical for target in targets):
            errors.append('Adapter has missing or invalid canonical skill target: ' + name)
        if '/skills/' in name:
            own = '.agents/skills/' + Path(name).parent.name + '/SKILL.md'
            if own not in targets:
                errors.append('Adapter must reference its canonical skill: ' + name)
    for name in canonical:
        adapter = '_setup/plugin/skills/' + Path(name).parent.name + '/SKILL.md'
        if adapter not in adapters:
            errors.append('Missing plugin skill adapter: ' + adapter)
    snapshot = root / ('dist/second-brain-template-' + VERSION + '.zip')
    if snapshot.exists():
        if not snapshot.is_file() or snapshot.read_bytes() != archive_bytes(root, public_files(root)):
            errors.append('Snapshot zip does not match deterministic source build')
    elif artifact:
        errors.append('Missing required snapshot zip: ' + str(snapshot))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['build', 'check'])
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--artifact', action='store_true',
                        help='check requires the dist snapshot; existing snapshots are always validated')
    args = parser.parse_args()
    if args.command == 'build':
        print('Built', build(args.root))
    else:
        errors = check(args.root, artifact=args.artifact)
        if errors:
            print('\n'.join(errors), file=sys.stderr)
            return 2
        print('Release check passed')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError) as error:
        print('Error:', error, file=sys.stderr)
        sys.exit(2)
