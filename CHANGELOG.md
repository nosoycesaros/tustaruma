# Changelog

## 0.1.0-beta.1 (unreleased development foundation)

- Adapt the inherited workspace into a personal, agent-neutral Markdown template under MIT, with publication rights confirmed by the owner.
- Put canonical portable procedures in `.agents/skills/`, maintained rules in `.agents/defaults/AGENTS.md`, and personal rules in a separate user-owned seed.
- Separate the public template from private personalized vaults and remove the unnecessary bundled third-party Obsidian plugin from the working tree.
- Enforce schema-2 `template`, `user`, and `integration` file ownership: personal files are seeded once, never updated by upgrades; known paths cannot be silently reclassified.
- Provide experimental local initialization, preview, conflict/keep-local handling, backups and guarded apply, with regression coverage for recovery-metadata collisions and destination ancestor-file conflicts.
- Supply stdlib tests and a deterministic development snapshot/plugin builder and validator. Artifact checks are not client installation or cross-platform runtime verification.
- Record the larger standalone CLI/distribution plan separately; its commands and installers are not shipped.

### Limits

No automatic release discovery, executable self-update, signed distribution, background sync, legacy adoption, destructive migration, automatic conflict merge, or crash-recovery guarantee. Read `UPGRADE.md`, `OWNERSHIP.md`, and `RELEASE-READINESS.md` before using experimental tools. Publication, real-agent/client smoke tests and native-platform verification remain separate gates.
