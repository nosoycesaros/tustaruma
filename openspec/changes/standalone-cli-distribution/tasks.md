# Tasks

Standalone distribution remains deferred. Narrow safety tasks completed under [first-commit-foundation](../archive/2026-12-05-first-commit-foundation/tasks.md) are marked below; this does not complete the CLI or release. Follow TDD for behavioral changes and obtain approval before dependency installation, machine configuration, external writes, or publication.

## 1. Establish the baseline and prove recovery semantics

- [x] 1.1 Capture tracked/untracked baseline and current failing/passing tests; verify a recorded inventory distinguishes pre-existing edits from implementation changes and preserve the original Git history.
- [x] 1.2 Add a real-filesystem failing test for a declared root `restore.json`, then isolate backup payloads from operation metadata; verify both original bytes and recovery inventory remain available and document the new layout.
- [x] 1.3 Add failing tests for existing files blocking incoming destination ancestors; implement complete preflight and verify both preview and apply reject without changing payload, baseline, or backup inventory.
- [x] 1.4 Add failing tests for baseline-write failure, new-file cleanup, and a restoration failure during rollback; verify every remaining restoration is attempted and errors include backup location, then document recovery limits.
- [ ] 1.5 Extend preservation tests for renamed/removed files, incompatible schemas, symlinks, invalid hashes, and repeated versions; verify all regressions pass without weakening the private-content policy.

## 2. Package a thin standalone CLI

- [ ] 2.1 Run the bounded packaging spike with an approved project-local toolchain; deliver a native executable plus a decision record measuring clean-machine runtime independence, size/startup, licensing, dependencies, and CI feasibility; stop for review if criteria fail.
- [ ] 2.2 Introduce the CLI boundary while preserving the tested lifecycle core; verify command help, documented exit codes, explicit confirmations, and separate executable/template version output with automated tests.
- [ ] 2.3 Bundle the generic template and immutable manifest; verify a packaged `init` succeeds offline without source checkout, Python/Node runtimes, Git, an agent, Obsidian, or integrations and document that path.
- [ ] 2.4 Implement destination preservation and optional noninteractive onboarding defaults; verify nonempty/private destinations are rejected without writes and missing optional profile fields do not prevent initialization.
- [ ] 2.5 Implement read-only `doctor`; verify error/warning distinctions, compatibility and adapter linkage checks, byte-for-byte nonmutation, no note-body leakage, and command examples in the guide.

## 3. Resolve and apply deliberate vault upgrades

- [ ] 3.1 Implement version/channel resolution plus a trusted local-release route; verify pinned beta, no-stable-release errors, unavailable targets, and offline source validation without uploading vault identifiers or note content.
- [ ] 3.2 Implement `upgrade --check` using the preservation planner; verify versions, eligible changes, retained removals, conflicts, actionable failures, and a fully read-only vault/backup footprint; document output and exit semantics.
- [ ] 3.3 Implement confirmed `upgrade` and explicit repeatable keep-local decisions; verify apply revalidates source/local state, rejects unnamed conflicts before any writes, preserves reviewed local content, and commits the baseline only on success.
- [ ] 3.4 Deliver the first packaged vertical slice using disposable real vaults; verify offline init, doctor, customization, verified upgrade preview/apply, both-sides conflict handling, handled-failure recovery, and a documented manual backup restoration.

## 4. Deliver installers and independent program updates

- [ ] 4.1 Define the public release metadata and artifact contract; verify fixtures cover exact version/channel/platform mapping, required checksums, missing stable releases, and incompatible metadata without relying on a live or invented endpoint.
- [ ] 4.2 Implement the minimal shell installer and inspect-before-execute instructions; verify pinned versions, custom user destination, unsupported-target errors, checksum failures, safe extraction, and unchanged profiles/PATH/vaults in isolated tests.
- [ ] 4.3 Implement the PowerShell installer and manual installation instructions; verify user-owned installation without elevation or execution-policy changes, safe ZIP handling, failed-download preservation, and actionable PATH guidance on Windows.
- [ ] 4.4 Implement independent `self update` with staged activation and recovery; verify confirmed replacement, explicit noninteractive mode, rollback on failure, Windows running-executable behavior, and no vault reads or writes.

## 5. Build and document a verifiable beta release

- [ ] 5.1 Add native build/test jobs for the proposed macOS arm64/x64, Linux x64, and Windows x64 targets; verify each advertised artifact on its native environment without language runtimes and record tested minimum OS/runtime compatibility.
- [ ] 5.2 Produce allowlisted archives, checksums, manifests, and build provenance from one reviewed revision; verify extraction safety, source/archive parity, deterministic template packaging, exclusion of private/history artifacts, and independent verification instructions.
- [ ] 5.3 Update README, START-HERE, UPGRADE, security and maintainer guides for the proven commands; verify every example against actual built artifacts, keep prototype scripts experimental, and rebuild/test any optional plugin advertised as supported.
- [ ] 5.4 Run fresh-vault sessions with distinct file-capable agents; verify a real capture/retrieval/drafting loop, source and verification-date handling, meaningful optional onboarding, and that agent-policy instructions are not advertised as sandbox enforcement.
- [ ] 5.5 Prepare a clean public first-commit snapshot without inherited Git history; verify its complete file/secret/provenance inventory, confirm public author identity and configured release/support endpoints, and do not commit or publish without authorization.
- [ ] 5.6 Complete the release gate using published-intent artifacts in an approved test environment; verify install, offline init, customization, upgrade conflict/recovery, self-update isolation, checksum/provenance instructions, and honest beta support/limitations before requesting publication approval.

## Workflow follow-up

- Obtain explicit publication authorization before creating remote repositories, pushing, tagging, enabling shared workflows, or publishing installer endpoints/artifacts.
- Use [release-positioning.md](release-positioning.md) as proposed messaging only; validate the value with real beta users before adopting comparative claims.
- Archive this change only after implementation acceptance and review. A complete planning graph is not implemented functionality or a completed release.
