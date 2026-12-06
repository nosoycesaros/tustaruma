# Design

## Context

The existing template is dirty from the approved adaptation. Thirteen prototype upgrade tests initially passed, but independent review found two missing cases. The interrupted release builder also lacked its documented command entry point. See proposal.md for the authorized scope; this is not the full standalone distribution project.

## Goals / Non-Goals

Goals: enforce ownership without reorganizing personal data, correct both safety defects, prove local behavior, and prepare a clean first-commit checkout.

Non-goals: packaged CLI, installers, network resolution, self-update, automated legacy migration, beta publication, or rewriting inherited Git history.

## Decisions

### Ownership is data, not a heuristic

Schema 2 declares `files` and an equally keyed `ownership` map using only `template`, `user`, and `integration`. The builder classifies maintained defaults/skills, schema/page templates, generic docs and tools as template-owned; identity, real knowledge seeds/index/log/history, workstation resources, and application settings as user-owned; root/workstation AGENTS and root CLAUDE as integration files. Ownership history in private state prevents removed paths from later being reclassified.

Initialization seeds every declared file into an empty destination. An upgrade never creates, replaces or deletes user-owned paths, even when their bytes equal blank seeds or the owner deleted them. New user seed defaults require deliberate manual adoption. Template/integration paths use three-way guards and explicit keep-local acknowledgement. Ownership changes require a separate migration and cannot be accepted by keep-local.

### Keep integration small

Move generic root rules into `.agents/defaults/AGENTS.md`. Root AGENTS delegates to defaults and `resources/personal-rules.md`. Existing paths for personal knowledge remain unchanged. Root/workstation customizations remain guarded, not forcibly managed. Instruction policy is not technical access control.

### Correct preflight and recovery

Validate all eligible destination ancestors as directories before backups or payload writes. A personal file blocking a required directory makes both preview and apply fail without mutations. Store backup payloads in operation `files/` and recovery metadata beside, not inside, that namespace. Preserve the previous state and inventory new files. On handled failure attempt every restoration, aggregate recovery errors, and preserve backups for manual recovery.

### Keep compatibility conservative

Schema-1 experimental state lacks ownership and is rejected with a manual migration explanation. Do not fabricate its missing semantics. There is no public stable release to preserve; the target version remains reserved and unreleased. Source and installed vault must stay separate. No concurrent writers are supported.

### Independent-review hardening

Use normalized, case-folded identities for manifest collisions and ownership history, preserving original path spellings for I/O. Reject ambiguous aliases and spelling-only migrations of known paths; the macOS filesystem can otherwise equate NFC/NFD names that a simple case-fold misses.

Preflight every builder source and generated output, including ancestors of the plugin ZIP, manifest and dist snapshot, before any write. Never follow an output symlink outside the source. Validate the generated snapshot explicitly or document source-only checks separately; source consistency alone does not establish artifact parity.

### Prepare without publishing

Build/check from generic source only; exclude private state, OS junk and inherited Git history. Rebuild the optional adapter ZIP from canonical source but do not claim client-install compatibility. Initialize and stage a separate public checkout, verify it has zero commits/remotes and matches the reviewed snapshot. Confirm author identity before any initial commit. Preserve the source checkout/history.

## Risks / Trade-offs

- More conservative ownership means some new personal defaults are not automatically adopted: report seed-only files and document manual adoption.
- Experimental schema-1 users need reviewed migration: reject clearly rather than guess.
- Recovery can still fail after crashes or disk failures: require a full private backup and document limitations.
- Personal edits to maintained/integration files can conflict: prefer user-owned rules and explicit review rather than force overwrite.
- Clean snapshot privacy depends on source review: ignore files are not access control and no scanner proves absence of all private content.

## Migration Plan

Record baseline; add failing ownership/safety tests; implement the minimal fixes; align builder/docs; run real local install/upgrade/recovery probes; obtain independent review; prepare a history-free checkout. Keep standalone distribution tasks deferred. Do not change the existing personal vault, commit, push or publish.
