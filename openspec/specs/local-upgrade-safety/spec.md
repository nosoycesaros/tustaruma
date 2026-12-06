# local-upgrade-safety Specification

> Retired on 2026-12-06: the executable updater, builder and automated checks were removed at the owner's request. The requirements below describe the previous prototype, not current capabilities. Setup and updates are now manual.

## Purpose
Make experimental local template updates reject incompatible destinations before writes and preserve recoverable original content when apply operations fail.

## Requirements

### Requirement: Complete destination preflight
Preview and apply SHALL reject an existing file blocking a directory required by an eligible incoming path. Rejection MUST precede backup creation, payload changes and baseline writes; source/hash/path/schema and unresolved-conflict checks remain mandatory.

#### Scenario: An ancestor is a personal file
- **WHEN** a vault file `private` blocks the incoming template path `private/guide.md`
- **THEN** both check and apply exit nonzero and leave all existing bytes, baseline and backup footprint unchanged

### Requirement: Collision-free operation backups
Before apply mutates files, backups SHALL preserve replaced payload bytes and prior state in a namespace separate from operation metadata. The operation MUST record newly created paths and retain enough information for documented manual restoration.

#### Scenario: A payload is named like recovery metadata
- **WHEN** a template release updates root `restore.json`
- **THEN** its old bytes and the operation inventory remain separately recoverable

### Requirement: Full best-effort rollback
Handled write failures SHALL trigger attempts to restore every previously changed payload and baseline and remove new payload files. A restoration failure MUST NOT stop remaining restoration attempts. Report the original error, recovery failures and backup location rather than claiming success.

#### Scenario: Saving state fails
- **WHEN** payload changes succeed but the final state write fails
- **THEN** rollback restores prior files and state where possible and removes new payload files

#### Scenario: One restoration also fails
- **WHEN** restoring one file fails during recovery
- **THEN** every remaining restoration is still attempted and unresolved damage is reported with the private backup location

### Requirement: Safe development build outputs
The development builder SHALL validate all selected source paths and all generated outputs and ancestors before any mutation. It MUST reject output symlinks and incompatible file/directory paths without altering external sentinels or existing generated outputs. Source and artifact validation scope MUST be explicit.

#### Scenario: The manifest output is a symlink outside the source
- **WHEN** a build targets a symlinked manifest, plugin ZIP, dist directory or snapshot ZIP
- **THEN** it fails before writes and preserves source outputs, external file bytes and external inventory

### Requirement: Honest experimental contract
Documentation SHALL identify the updater as an experimental local tool, explain full-vault backups and manual recovery, and distinguish build/package checks from native-platform or client-install validation. It MUST NOT claim standalone CLI/installers or a released beta exist.

#### Scenario: A developer follows setup instructions
- **WHEN** a developer reads the first-commit snapshot
- **THEN** the commands match the local tools, limitations are visible, and standalone distribution remains explicitly deferred
