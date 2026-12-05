# CLI Distribution

## Purpose

Let users install and maintain a standalone Tustaruma program without managing a language runtime or exposing their personal vault to installation operations.

## ADDED Requirements

### Requirement: Standalone installation
The distribution SHALL provide shell and PowerShell installers plus manually downloadable artifacts. Supported artifacts MUST run without a separately installed Python, Node, package runner, or agent application.

#### Scenario: Install on a supported clean machine
- **WHEN** a user runs the platform installer without a language runtime installed
- **THEN** the selected executable installs in a user-owned location and `tustaruma --version` identifies the installed release
- **AND** no vault is created or accessed

### Requirement: Explicit platform and release selection
The installer SHALL detect OS and architecture, reject unsupported targets before installation, support an explicit release version and destination, and require explicit selection of beta releases. An initial beta with no stable release MUST give an actionable error instead of silently substituting beta.

#### Scenario: Unsupported architecture
- **WHEN** a requested platform has no published tested artifact
- **THEN** installation exits nonzero, lists supported targets, and preserves any installed executable

#### Scenario: Pinned beta
- **WHEN** a user explicitly selects a published beta version
- **THEN** exactly that version is selected and reported rather than silently replaced by latest

### Requirement: Integrity and safe extraction
The installer SHALL download over HTTPS, verify the expected checksum before activation, reject unsafe archive paths, and leave the installed executable unchanged on download, validation, or extraction failure. Verification documentation MUST distinguish checksum consistency from publisher authenticity.

#### Scenario: Invalid artifact
- **WHEN** an artifact has a mismatched checksum or a traversal entry
- **THEN** the installer exits nonzero without activating it or modifying an existing installation

### Requirement: Minimal machine changes
The installer SHALL require no administrative elevation, avoid silent shell-profile or system PATH edits, report installation location and PATH instructions, and offer an inspect-before-execute route. It MUST NOT weaken PowerShell execution policies, install services, or configure agents or connectors.

#### Scenario: Executable directory is absent from PATH
- **WHEN** the executable is installed outside the current PATH
- **THEN** installation reports the exact location and optional user-run PATH instructions without editing startup files

### Requirement: Independent executable updates
`tustaruma self update` SHALL preview the current and target CLI version and require explicit confirmation before replacement, with a separate noninteractive confirmation option. It MUST verify the replacement, preserve the current executable on failure, and never search for, read, or modify vaults.

#### Scenario: Update the CLI beside a private vault
- **WHEN** a user confirms an available executable update
- **THEN** the verified CLI is replaced and all private-vault bytes and installed template baselines remain unchanged

### Requirement: Verifiable release identity
Published artifacts SHALL include checksums, version/platform metadata, and build provenance with documented verification instructions. The CLI MUST report its own version and bundled template version separately. Installers MUST fail closed when required release metadata is unavailable.

#### Scenario: Identify a mixed-version installation
- **WHEN** a user requests version information
- **THEN** output identifies executable version, bundled template version, and platform without reading personal content
