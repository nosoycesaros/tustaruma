# Spec Delta

## MODIFIED Requirements

### Requirement: Self-contained vault paths and documentation

Paths and links inside the payload SHALL resolve relative to the copied vault, not acquire a repository `template/` prefix. Vault documentation SHALL explain source-copy and ready-to-extract release-archive creation and manual updates, preserve the public-template/private-vault boundary, and include an accessible MIT license.

#### Scenario: Follow instructions outside the repository
- **WHEN** a user follows `START-HERE.md`, performs any needed instruction renames, and reads `AGENTS.md`, `GUIDE.md`, or `README.md` in an isolated payload copy
- **THEN** bundled references resolve within that vault and the MIT license is available there
- **AND** manual setup and updates remain usable without a runtime or CLI

#### Scenario: Read a vault-relative wiki reference
- **WHEN** a bundled page links to an existing `wiki/` or workstation page
- **THEN** the link targets the corresponding path in the copied vault without a `template/` prefix
- **AND** intentional placeholders and optional future pages remain distinguished from existing targets

#### Scenario: Start from a release archive
- **WHEN** a user consults setup guidance for the published vault ZIP
- **THEN** it explains extraction into a separate new or empty private destination and that instruction files already have their active names
- **AND** it identifies `tustaruma-<version>/` as the vault root, with the internal manifest as release metadata rather than personal content
- **AND** when creating a separately named destination it copies the named folder's contents, not another nested vault folder
- **AND** it distinguishes the vault asset from GitHub's automatically generated repository source archives
- **AND** copying adapter source is not presented as plugin installation

### Requirement: Explicit creation-only CLI roadmap

The repository SHALL document the future CLI in `docs/cli-roadmap.md` as planned, not implemented. Its initial contract MUST be limited to creating a new vault from the complete bundled template, including hidden files and canonical skills, into an explicitly chosen separate nonexistent or empty destination. It MUST materialize instruction sources under their active destination names without duplicate source files; this filename transformation MUST NOT execute copied content.

#### Scenario: Read the planned creation contract
- **WHEN** a contributor consults the CLI roadmap
- **THEN** it specifies a complete bundled payload as the only creation source, independent of the caller's working directory
- **AND** it requires refusal of nonempty destinations without overwriting existing content
- **AND** it excludes upgrades, merges, migrations, overwrite modes, account access, automatic personalization, and automatic plugin installation

#### Scenario: Distinguish the roadmap from available tooling
- **WHEN** a user reads the repository's setup and CLI information after this change
- **THEN** source copying and release-archive extraction are available creation methods
- **AND** packaging scripts and GitHub release automation are distinguished from a working creation CLI, installer or published CLI package
- **AND** CLI language, packaging, implementation, and release remain deferred to a separate change

## ADDED Requirements

### Requirement: Archive-aware bootstrap fallback

The bootstrap guide SHALL support a single published vault ZIP with its internal manifest as an alternative to a repository snapshot. If tools cannot transfer it into the workspace, it MUST offer user download and attachment without requiring companion files or claiming host compatibility. Creation approval MUST remain separate from personal writes.

#### Scenario: Agent can retrieve release assets
- **WHEN** an agent can download and inspect the published vault ZIP
- **THEN** it can verify and create the blank vault without downloading the development repository
- **AND** it recognizes the one named vault folder and its internal manifest
- **AND** it does not attempt to repeat already-applied instruction renames

#### Scenario: Network and filesystem tools are separated
- **WHEN** an assistant can read web content but cannot download release assets into its workspace
- **THEN** it offers the specific public vault ZIP for the user to download and attach as a single file
- **AND** it does not install software or claim that browsing access implies filesystem access

#### Scenario: Archive is supplied by the user
- **WHEN** a user supplies only the release ZIP
- **THEN** the agent checks archive paths and uses the internal manifest to verify payload inventory and hashes before copying into an approved new or empty private destination
- **AND** rejects absolute paths, traversal, duplicate members and symlink entries before extraction
- **AND** distinguishes verification against supplied metadata from independent verification of publisher authenticity
- **AND** does not require the external archive checksum or revalidate the manifest against its own hash

#### Scenario: Verification material is missing or inconsistent
- **WHEN** an archive lacks its internal manifest or fails its inventory or hash checks
- **THEN** the agent stops before creating the vault and explains what is missing or inconsistent
- **AND** does not fabricate a source commit or report successful verification

#### Scenario: External checksum is absent
- **WHEN** the archive and internal manifest pass their checks but no external checksum was supplied
- **THEN** setup continues without requesting another download
- **AND** the agent reports the limits of internal consistency verification

#### Scenario: Blank vault is ready
- **WHEN** archive-based creation succeeds
- **THEN** the agent reports the source commit, destination and checks actually performed
- **AND** begins onboarding only in a verified private-vault context, or asks the user to open that destination in a new session
- **AND** personal writes and onboarding completion still require the existing separate approvals

### Requirement: Version-aware release selection

The bootstrap guide SHALL honor an explicitly selected release. Otherwise it MUST select the highest supported published semantic version, including beta prereleases, and identify its version and source commit before setup. It MUST NOT assume GitHub's latest-release shortcut includes prereleases or silently substitute a different version.

#### Scenario: Only beta releases are available
- **WHEN** the user requests the default download and published beta releases exist
- **THEN** the guide permits selecting the highest supported beta version rather than reporting no release because the latest-release shortcut excludes prereleases

#### Scenario: New work is not released
- **WHEN** `main` contains newer work than the selected published release
- **THEN** setup identifies the actual released version rather than claiming its contents match current `main`

#### Scenario: Requested release is unavailable
- **WHEN** the explicitly requested version has no complete published release
- **THEN** the agent explains the limitation and offers source-copy or another version as a choice, not a silent fallback
