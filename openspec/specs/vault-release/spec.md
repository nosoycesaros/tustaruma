# vault-release Specification

## Purpose

Distribute complete, verified blank-vault archives through automatic GitHub Releases so users can obtain a usable vault without downloading the development repository.

## Requirements

### Requirement: Explicit versioned release marker

The repository SHALL automatically attempt publication when a push to `main` adds one new `releases/<version>.md` file. The filename MUST supply the version tag and nonempty file contents MUST supply the release notes. The release MUST identify the exact pushed commit and MUST NOT require a manually created tag.

#### Scenario: Maintainer marks a release
- **WHEN** a push to `main` adds `releases/v0.1.0-beta.1.md`
- **THEN** the pipeline packages the complete template from the push's final commit
- **AND** creates tag `v0.1.0-beta.1` automatically and uses that file's contents as release notes
- **AND** records the source commit without requiring a Conventional Commit message

#### Scenario: Ordinary iteration
- **WHEN** template, tooling or documentation changes reach `main` without adding a release marker
- **THEN** those changes do not publish a release

#### Scenario: Existing notes are edited
- **WHEN** a push edits, deletes or renames an existing release-note file without adding a genuinely new release marker
- **THEN** it does not republish or update that existing GitHub Release

#### Scenario: Invalid or ambiguous release request
- **WHEN** a push adds multiple release markers, an invalid version filename or an empty release-note file
- **THEN** validation fails with an actionable diagnostic and no release is published

#### Scenario: Addition combined with a historical marker removal
- **WHEN** a push adds a release marker and also deletes or renames an existing marker
- **THEN** validation fails without publication and instructs the maintainer to separate those operations into different pushes
- **AND** this applies even when Git cannot recognize a heavily rewritten rename

#### Scenario: Untrusted or tag event
- **WHEN** a pull request is opened or a tag is pushed
- **THEN** that event does not publish a release

### Requirement: Versioned release identity

Release markers SHALL use `v`-prefixed semantic versions without build metadata. The ZIP SHALL be named `tustaruma-<version>.zip`. Versions with a prerelease suffix MUST be published as GitHub prereleases; versions without one MUST be regular releases. Each tag MUST resolve to the recorded full source commit.

#### Scenario: Beta release
- **WHEN** the marker version is `v0.1.0-beta.1`
- **THEN** the release is a prerelease with asset `tustaruma-v0.1.0-beta.1.zip`

#### Scenario: Stable release
- **WHEN** the marker version is `v0.1.0`
- **THEN** the release is regular with asset `tustaruma-v0.1.0.zip`

### Requirement: Complete ready-to-extract archive

The ZIP SHALL contain one `tustaruma-<version>/` folder holding the complete `template/` payload, including hidden files, with the three documented instruction renames and an internal `.tustaruma-release.json` manifest. All payload file bytes MUST be preserved. Source files MUST remain unchanged; other maintainer material MUST be excluded.

#### Scenario: Inspect a packaged vault
- **WHEN** the archive is extracted into a fresh empty directory
- **THEN** the named folder's file inventory equals the mapped source payload plus the single internal manifest
- **AND** root and scoped `AGENTS.md` and root `CLAUDE.md` exist without their `.template` duplicates
- **AND** all seven skills, optional settings, adapter source and payload license are present
- **AND** no nested `template/`, repository history, maintainer workflows, release-note files or packaging scripts are included

#### Scenario: Packaging cannot preserve the contract
- **WHEN** a rename or reserved-manifest collision, unsupported symlink or special file, missing required file, or inventory mismatch is detected
- **THEN** packaging fails without modifying source files or publishing a release

### Requirement: Verification gates publication

Publication SHALL require comparison of source, staged and independently extracted payload inventories and bytes under the rename mapping, allowing only the internal manifest as extra content. Verification MUST include the seven canonical skills, explicitly required bundled references, instruction routing and repository/payload license equality. Template content MUST NOT be executed.

#### Scenario: Valid archive
- **WHEN** all packaging and isolated extraction checks pass
- **THEN** only the verified artifacts are eligible for publication

#### Scenario: Corruption or omission
- **WHEN** an archive file is omitted, added, altered, incorrectly named or references missing required bundled content
- **THEN** verification fails and no public release is created

### Requirement: Download provenance and integrity

Each release SHALL offer a public ZIP containing a manifest with repository, version, full source commit and each payload file's mapped path, byte length and SHA-256 digest. The manifest MUST exclude itself from its file records. A separate ZIP checksum MUST be available but MUST NOT be required for setup. Release notes MUST include source provenance and extraction/upload guidance.

#### Scenario: User verifies a downloaded archive
- **WHEN** a user obtains only the release ZIP
- **THEN** its internal manifest permits checking payload inventory and bytes without downloading the repository or companion files
- **AND** verification is described as internal consistency, not independent publisher authentication

#### Scenario: Optional whole-archive checksum
- **WHEN** a user obtains the external checksum file
- **THEN** they can additionally compare the SHA-256 digest of the complete ZIP
- **AND** its absence does not prevent single-ZIP setup

#### Scenario: User lacks a GitHub account
- **WHEN** a user follows a public release's asset links
- **THEN** obtaining the ZIP does not depend on signed-in access to expiring Actions artifacts

### Requirement: Safe publication and retries

Only the trusted `main` push publication stage SHALL receive release-write permission. A release MUST become public only after its assets are uploaded and verified. Retries MUST reuse the version and source identity, leave matching published releases unchanged and fail on conflicting tags or assets rather than replace them.

#### Scenario: Upload fails partway through
- **WHEN** an asset upload fails before release publication
- **THEN** the incomplete release remains unpublished
- **AND** retry can complete that version's matching draft without changing existing matching assets

#### Scenario: Published release is retried
- **WHEN** a run is retried for an already published version
- **THEN** it succeeds without mutation only if the release identity and complete asset checksums match
- **AND** conflicts fail with an actionable diagnostic

#### Scenario: Earlier release exists
- **WHEN** a new version is published
- **THEN** previous releases and their assets remain unchanged
- **AND** publication does not claim that bundled adapters have been installed or hosts tested

#### Scenario: Release runs overlap
- **WHEN** another version is marked while an earlier release is building
- **THEN** the newer run does not cancel the earlier run or reuse its version identity

### Requirement: Maintainer release documentation

The repository SHALL provide `docs/releasing.md` explaining version selection, release-note examples, local checks, committing a new marker to `main`, automatic tagging/publication, archive contents, single-ZIP usage, optional checksums and safe recovery. The guide MUST distinguish transient retries from packaging-code fixes and state that old release-file edits do not update published releases.

#### Scenario: Maintainer prepares a release
- **WHEN** the maintainer follows `docs/releasing.md`
- **THEN** they can prepare and validate a release by adding one versioned notes file and committing it to `main`
- **AND** no manual tag creation, npm publication or end-user Bun installation is required

#### Scenario: Publication fails
- **WHEN** the maintainer consults recovery guidance
- **THEN** it explains transient reruns, version/tag conflicts and fixing tooling before marking a new version
- **AND** does not imply that rerunning an old revision picks up newer packaging fixes
