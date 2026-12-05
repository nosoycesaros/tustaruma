# First-commit and beta readiness

## Scope

The approved first-commit boundary is explicit file ownership, fixes for the two local-updater safety defects, consistent experimental-tool documentation, and a reviewed history-free public checkout. It is **not** a beta release or authorization to commit, push or publish.

The larger standalone CLI, shell/PowerShell installers, remote discovery, executable self-update and platform distribution work remain in `openspec/changes/standalone-cli-distribution/`. The narrow implemented scope and verification checklist are tracked separately in `openspec/changes/first-commit-foundation/`.

## Foundation

- Personal, agent-neutral Markdown structure with canonical portable procedures and an optional Claude adapter.
- Small root integration entry, maintained defaults, and a separate user-owned personal-rules file.
- Schema-2 explicit ownership: personal context/knowledge/history is seed-only; maintained files and integration entries use guarded comparisons; ownership transitions require a separate migration.
- Experimental local initialization, preview, conflict/keep-local handling, operation backups and best-effort recovery.
- Real-filesystem regression requirements for backup-metadata collisions and destination ancestor-file preflight, plus rollback failures and baseline preservation.
- A stdlib development builder/checker for deterministic snapshot/plugin archives and manifest validation. Rebuilt plugin packaging does not establish client compatibility.
- MIT selected and inherited-material publication rights confirmed by the owner on 2026-12-05; this records owner confirmation, not an independent legal determination.
- Unneeded bundled third-party Obsidian plugin removed at the owner's request without a new local backup. Original Git history is preserved, not rewritten.

The foundation checklist and later verification record distinguish actual test evidence from planned requirements. Do not equate complete OpenSpec planning with implemented or released functionality.

## Public history boundary

The original checkout has three inherited commits containing corporate author metadata and historical branded material. Removing references from current files does not sanitize those commits. Preserve that repository locally and do not push its history as the public beta history by default.

Prepare the public repository from the reviewed development snapshot with no inherited `.git/`. A newly initialized, staged public checkout must have zero existing commits and no remotes. Confirm the desired public author name/email before its first commit. A clean snapshot is an inspected starting point, not a guarantee that a scanner can prove absence of all private content.

## Remaining human and distribution gates

- Confirm public Git author identity and authorize the initial commit after reviewing the prepared snapshot.
- Exercise fresh-vault onboarding, capture, source-aware retrieval and drafting with actual file-capable agents before advertising interoperability.
- If advertising the optional plugin as supported, install and exercise it in the intended client; static archive checks are insufficient.
- Implement the separately planned standalone distribution and verify every advertised native platform without separately installed language runtimes.
- Configure owner-approved public release/support/security endpoints, run actual remote CI and review release artifacts/provenance.
- Explicitly authorize repository creation, pushes, tags, deployment and publication. None is implied by first-commit preparation.

## Limits

No automatic discovery/download, executable self-update, signed distribution, background sync, destructive migrations, legacy-vault adoption, concurrent writers, automatic conflict merge, or crash-recovery guarantee. Existing schema-1/no-baseline vaults require backed-up manual migration. The existing personal Tustaruma vault was not upgraded or reorganized by this template task. Read `UPGRADE.md` and `OWNERSHIP.md` before experimental use.
