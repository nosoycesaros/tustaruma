# Proposal

## Why

The owner approved a narrow first-commit foundation before standalone CLI distribution: explicit file ownership and the two identified local-updater safety fixes. This establishes an inspectable development baseline without pretending that the beta or installer is released.

## What Changes

- Enforce `template`, `user`, and `integration` ownership through a schema-2 manifest and private ownership history.
- Keep root agent instructions as a small integration entry point; maintained defaults live in `.agents/defaults/AGENTS.md` and personal rules in user-owned `resources/personal-rules.md`.
- Seed personal files once and never write them during upgrades, including missing files and new upstream user-owned seeds.
- Prevent ownership changes through ordinary upgrades, including removed/reintroduced paths.
- Fix recovery-metadata collisions and destination ancestor-file preflight defects, with real-filesystem regression tests.
- Complete the interrupted development builder's command entry point so documented build/check commands work; keep all tools visibly experimental.
- Prepare a clean public checkout without inherited history. No commit until the public author identity is confirmed; no push or release publication.

## Capabilities

### New Capabilities

- `workspace-ownership`: Explicit seed-only personal files, maintained defaults, and guarded integration boundaries.
- `local-upgrade-safety`: Complete nonmutating preflight and collision-free, best-effort recovery for the experimental local updater.

### Modified Capabilities

None. There are no accepted main specifications yet. The broader `standalone-cli-distribution` change remains a deferred plan; this change supplies its initial ownership/safety foundation without implementing its network/installer commands.

## Impact

Local prototype, builder, manifests/tests, generic rules/docs, and OpenSpec status. The original source history and existing private vault are preserved. No new dependencies, global configuration, standalone binaries, remote release discovery, self-update, CI platform promises, or external publication.
