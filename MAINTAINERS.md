# First-commit maintainer notes

This is an experimental development foundation targeting `0.1.0-beta.1`, not a released beta. MIT was selected by the owner, who confirmed inherited template/plugin publication rights. Preserve the license and review future third-party additions separately.

## Build and validate locally

From the blank source checkout:

```sh
python3 -m unittest discover -s tests -v
python3 tools/release.py build
python3 tools/release.py check --artifact
```

The stdlib-only builder regenerates `_setup/second-brain-plugin.zip`, schema-2 `template-manifest.json`, and an allowlisted snapshot ZIP in `dist/`. This is a local development artifact, not release publication. The release checker verifies hashes, ownership classification, adapter targets, JSON and source/archive consistency. `check --artifact` requires and byte-validates the snapshot ZIP. Ordinary `check` also validates an existing snapshot, but permits extracted source copies with no `dist/`. All source paths and generated output ancestors are preflighted before build writes. Static checks do not prove absence of all private content or host compatibility.

## Ownership

See `OWNERSHIP.md`. Classify every new seed deliberately in `tools/release.py` and cover policy changes with tests. User knowledge, rules/preferences, histories and application settings are seed-only. `.agents/defaults/`, canonical skills and page templates are maintained. Root/scoped AGENTS and root CLAUDE are integration entries. Normal upgrades cannot migrate a known path between owners, even after removal/reintroduction.

## Optional adapter

Maintain procedures in `.agents/skills/`, not duplicate rulebooks in the plugin. Rebuilt plugin skills/commands point to those files in a private vault; an installed plugin alone does not grant filesystem access. The ZIP is source-validated, not tested by an actual client install. Do not claim verified product menus, plugin discovery, approval modes or scheduling behavior.

## Clean public first commit

Never use a personalized vault as source. Inspect tracked/untracked/ignored files and archives, not only `.gitignore`. Preserve the inherited repository locally: it has three inherited commits with corporate author metadata and historical branded material. Prepare the public checkout from the reviewed snapshot without copying `.git/`; verify zero existing commits and no remotes. Confirm public author identity and obtain authorization before the initial commit. Do not create remotes, push, tag or publish without authorization. A clean snapshot is not proof that all private content has been found.

The owner selected MIT and confirmed inherited-material publication rights on 2026-12-05; this is an owner confirmation, not an independent legal determination. The unnecessary bundled third-party Obsidian plugin was removed at the owner's request without a new local backup; inherited history was not rewritten. Historical verification is recorded in `openspec/changes/archive/2026-12-05-first-commit-foundation/verification.md`.

## Deferred beta gates

Standalone executable packaging, curl/PowerShell installers, remote discovery, executable self-update, native platform CI, real-agent onboarding/capture/retrieval/drafting tests, optional client install tests, live support/release/security endpoints and publication approval remain separate work. Run actual remote CI and review release artifacts and provenance before publication. See `openspec/changes/standalone-cli-distribution/`; planning completion does not mean implementation is complete. Do not install dependencies or alter global configuration just to run these instructions.
