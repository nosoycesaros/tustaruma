# Design

## Context

See [proposal.md](proposal.md) for motivation and the three capability specs for the behavior contract. The repository is a generic Markdown workspace plus an uncommitted Python lifecycle prototype, not a released standalone CLI. `openspec list --specs` found no accepted capabilities. OpenSpec 1.16.1 is installed locally.

The original folder has been renamed to `tustaruma-template`. Existing edits and deleted bundled-plugin files predate this specification and must be preserved. `tools/template.py` currently provides `init/check/apply` against a local release manifest. Independent review identified two unresolved defects: a declared root `restore.json` can collide with backup metadata; a destination ancestor file can escape preflight and make apply fail after earlier writes. Passing prototype tests do not establish release readiness. The plugin ZIP is still described as legacy/unrebuilt.

**Later scope update:** the owner approved the narrower [first-commit foundation](../archive/2026-12-05-first-commit-foundation/design.md), which supersedes the above baseline defect/ZIP status and establishes schema-2 ownership plus guarded local tooling. The standalone distribution architecture below remains future work; no native executables, network updates, installers, remote repositories or releases were created by that foundation.

## Goals / Non-Goals

**Goals:** an approachable standalone CLI, a small auditable installer, runtime-free end-user execution, offline workspace creation, readable diagnostics, and deliberate recoverable upgrades. Keep portable Markdown useful independently of the executable.

**Non-Goals:** a new hosted assistant, editor, graph/search service, mandatory MCP server, automatic personal-data ingestion, telemetry, scheduled activity, GUI installer, or immediate language rewrite. No automatic import of existing nonempty vaults. Installer convenience is distribution, not the product's differentiation.

## Decisions

### 1. Separate program installation from knowledge lifecycle

The shell and PowerShell installers only install a program. `self update` only replaces that program. Neither operation discovers vaults or reads their contents. The CLI separately exposes:

```text
tustaruma --version
tustaruma init PATH
tustaruma doctor PATH
tustaruma self update
tustaruma upgrade PATH --check
tustaruma upgrade PATH
```

Support explicit version/channel/destination selection for installers and self-update; pinned template selection and a local-release source for vault upgrades; explicit noninteractive confirmation for writes. `doctor` and upgrade previews default to no mutation. Optional identity profiling is performed later by the user's chosen agent, not by an installer interview or mandatory network service.

Alternative: a package-runner-first install. Rejected as the primary route because it exposes runtime/tool-manager setup to end users. Package-manager distribution remains a later option.

### 2. Package the current core before considering a rewrite

Retain the Python lifecycle core as the initial implementation direction, move behavior behind a tested CLI boundary, and produce per-target standalone executables including their runtime and a bundled immutable template. A bounded packaging spike must select and pin a suitable builder based on clean-machine behavior, artifact size/startup, licensing, native dependencies, and CI reproducibility. If the spike fails, stop and present evidence and alternatives instead of silently adopting a new language or installing global tools.

Separate release resolution, lifecycle planning, mutation/recovery, and presentation so packaging does not dictate upgrade semantics. Do not equate adding a console entry point with shipping a standalone program. Do not introduce Git as a requirement for using a private vault. Evaluate an external template engine only against preservation/recovery tests before replacing the current core.

### 3. Bundle the template and version the release contract

Each CLI artifact includes a matching generic template and declared-file hashes so `init` works offline. Report CLI and template versions separately. Keep the existing baseline location `.template/state.json` readable when its schema is valid. Add schema compatibility checks and tested versioned migrations for any future change; never synthesize a baseline from customized files.

Online `upgrade` resolves an explicitly selected template release from the project's release catalog; `--check` reports a plan, not an implicit acceptance. A local-source route works offline. Stable and beta are separate channels. Before a stable release exists, users must explicitly select beta. Released content is immutable and repeated version identifiers with different content are rejected.

### 4. Keep installers small and verification fail-closed

Use HTTPS release metadata describing exact version, channel, target, artifact, checksum, bundled template version, and compatibility. Use minimal user-owned destinations, such as a user bin directory on Unix-like systems and a LocalAppData subdirectory on Windows. Do not edit startup files, change global PATH, request elevation, weaken execution policies, install services, or configure agents. Print precise optional PATH steps.

Download into an isolated temporary location, validate all archive entries, verify expected checksums, and activate only after validation. On Windows, handle a running executable via a safe staged replacement/helper rather than assuming Unix replacement semantics. Preserve the previous executable until success is verifiable. Detect unsupported targets early.

Checksums from the same distribution endpoint detect corruption, not independent publisher identity. Generate build provenance, publish it with documented verification, and state this trust boundary honestly. Do not claim cryptographic publisher authentication merely because a checksum matches. The public domain, release repository, and signing/provenance identity must be explicitly configured and owner-approved before network distribution is enabled; never ship invented URLs.

### 5. Treat upgrades as reviewed operations

Retain baseline/local/incoming comparisons. Unrelated content remains untouched; upstream removals are retained. Upstream changes to customized files conflict. Users can accept the incoming content after backup or retain reviewed/manual-merged content with explicit per-path acknowledgement. Do not insert merge markers into live rules or offer a global force overwrite.

Preflight every target and its existing ancestors before any backup or payload write. Reject unsafe paths, symlinks, file/directory collisions, unsupported schemas, and unresolved conflicts. Revalidate at apply time; preview is not a trusted cached authorization.

Use collision-free operation backups: payloads in `operation/files/` using vault-relative paths, operation metadata outside that namespace, previous baseline preserved as payload, and an explicit inventory of new files. On handled errors, attempt every restoration independently and aggregate failures. Crash recovery and full-disk failure remain limits requiring a whole-vault backup. Concurrent writers are unsupported in the beta and documented accordingly.

### 6. Prove a limited support matrix before advertising it

Initial proposed beta build targets are macOS arm64/x64, Linux x64, and Windows x64. A target is supported only after native build and clean-machine execution evidence; unavailable combinations receive an explicit error. ARM Linux and ARM Windows are follow-up candidates, not implied support. Establish minimum OS versions and Linux runtime compatibility from the packaging spike and document the tested values before release.

A single approved release builds CLI artifacts, bundled manifests, installer scripts, checksums, and provenance from the same reviewed revision. Validate source/archive parity and deterministic template packaging; do not promise byte-identical native binaries without measuring that property. Exclude private knowledge, Git history, local state/backups, unrelated third-party plugins, and maintainer credentials.

### 7. Preserve a clean public provenance boundary

The inherited repository contains corporate author email and old branded files in history. Do not rewrite or publish that history by default. Prepare a clean public first-commit snapshot from a reviewed allowlist, leaving the original checkout/history intact. Confirm public author identity before committing. Owner confirmation of MIT rights is recorded in existing release notes; it is not an independent legal conclusion.

## Risks / Trade-offs

- Standalone builds increase maintenance and artifact size: keep initial targets bounded and require native smoke tests.
- Pipe-to-shell installation is a trust decision: publish small inspectable scripts, manual downloads, pinned versions, and verification instructions.
- File-capable agents vary in instruction discovery and compliance: test distinct agents and describe governance as explicit instructions, not a technical security sandbox.
- Local files can still reach a cloud model through a selected agent: make data handling dependent on that agent and its permissions, not a blanket privacy claim.
- Customized root rules can conflict often: show useful previews and explicit keep-local decisions; do not advertise frictionless automatic upgrades.
- A polished installer can mask a weak workflow: release only after a real capture/retrieval/drafting loop and the upgrade/recovery vertical slice succeed.

## Migration Plan

1. Record the dirty baseline and review the plan. Do not resume implementation without approval.
2. Add real-filesystem regressions for both updater defects and recovery failures, then fix them without changing private data policy.
3. Prove packaging on a single native target and pin the selected project-local build toolchain. Any installation or machine change needs separate approval.
4. Exercise CLI creation, diagnostics, customization, verified upgrade preview/apply, conflict resolution, and recovery in disposable vaults.
5. Add native target builds and installer fixtures, then tests on clean machines without language runtimes.
6. Update public setup docs to lead with standalone installation while keeping legacy scripts visibly experimental until retirement is approved.
7. Prepare a reviewed, history-free public snapshot; confirm author, distribution identity, support routes, and publication permissions.
8. Publish only after explicit authorization and release gates pass. Release rollback removes a bad version from channel resolution without mutating users' vaults; executable rollback is separate from documented vault restoration.

## Deferred Release Configuration

These values do not change the behavioral contract: final public domain/repository, artifact naming, installation directory spelling, response/support routes, minimum OS values measured by the spike, and provenance verification identity. No installer is executable against a placeholder endpoint. Release readiness requires all values to be resolved and verified.

## References and Evidence Limits

- User-supplied installation reference: https://openspec.dev/docs/installation . Indexed official documentation confirms shell/PowerShell entry points, pinned versions, and provenance verification examples; no OpenSpec code is copied into this plan.
- Local observations: `README.md`, `UPGRADE.md`, the then-existing `RELEASE-READINESS.md`, `tools/template.py`, Git status, and OpenSpec CLI help/version on 2026-12-05.
- Full-page extraction was unavailable through the configured extraction backend, and direct host retrieval failed DNS. External positioning research uses explicitly identified official indexed documentation, not product runtime testing.
