# Proposal

## Why

Tustaruma currently asks users to run scripts from an extracted template folder, coupling installation to source layout and manual release selection. A standalone CLI can make creating and maintaining a private, agent-neutral workspace repeatable without requiring users to manage Python, Node, or a package runner.

## What Changes

- Deliver a `tustaruma` executable through minimal shell and PowerShell installers, plus manually downloadable release artifacts.
- Separate CLI installation and `self update` from private-vault initialization and template upgrades. Installing or updating the program never modifies a vault.
- Provide `init`, read-only `doctor`, `upgrade --check`, and explicit `upgrade` commands; bundle a version-matched template for offline initialization.
- Support pinned releases, an explicit beta channel, checksum verification, user-owned installation directories, and visible PATH instructions without silent shell/profile changes.
- Preserve customized knowledge through manifest-based previews, explicit per-file conflict decisions, recoverable apply, and strict private/public separation.
- Resolve the two known prototype updater defects before reuse: backup metadata collisions and undetected destination ancestor-file conflicts.
- Add reproducible release assembly checks, provenance generation, platform tests, and an end-to-end install/customize/upgrade/recover acceptance path.
- Keep existing scripts as an explicitly experimental development path until the CLI is proven. Do not remove or rewrite the prototype merely to change distribution.

## Capabilities

### New Capabilities

- `cli-distribution`: Verified, versioned installation, diagnostics of installation identity, and independent executable updates without vault access.
- `vault-initialization`: Empty-destination initialization from the bundled template, essential optional onboarding, and read-only workspace diagnostics.
- `vault-upgrades`: Preview and explicit application of selected template releases with private-content preservation, conflict decisions, backups, and recovery.

### Modified Capabilities

None. `openspec list --specs` returned no existing capabilities on 2026-12-05. Existing prototype behavior is context, not an already-accepted specification.

## Impact

Future implementation affects CLI packaging, release metadata and artifacts, installer scripts, the prototype upgrade core, tests/CI, and installation/upgrade documentation. It does not change the Markdown-first knowledge architecture or require a hosted service, account, agent plugin, telemetry, database, or connector.

**This broader distribution change remains deferred.** The owner subsequently approved the narrower [first-commit foundation](../archive/2026-12-05-first-commit-foundation/proposal.md), which implements ownership and local-updater safety without standalone commands/installers. That scoped approval does not authorize global tool installation, system configuration, commits before author confirmation, remote creation, deployment or publication. Existing source history is preserved.

## Out of Scope

GUI installers, package-manager distribution, cloud sync, model hosting, retrieval infrastructure, mandatory MCP servers, automatic legacy-vault adoption, silent updates, destructive migrations, concurrent writers, and unattended conflict resolution. Positioning notes are proposed messaging, not publication approval or validated competitive superiority.
