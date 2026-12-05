# Vault Initialization

## Purpose

Create a private, usable knowledge workspace from a version-matched template while keeping installation, personal onboarding, and optional external access separate.

## ADDED Requirements

### Requirement: Offline initialization from a bundled template
`tustaruma init PATH` SHALL create an empty-destination workspace using the executable's bundled template without network access, accounts, Obsidian, connectors, or an agent plugin. It MUST record the template identity, release version, and declared-file hashes for future upgrade comparisons.

#### Scenario: Initialize offline
- **WHEN** a user initializes a new destination with networking unavailable
- **THEN** the complete bundled workspace and upgrade baseline are created and its template version is reported
- **AND** no external access or language runtime installation is attempted

### Requirement: Preserve existing destinations
Initialization SHALL reject nonempty destinations, unsafe paths, symlink-based destinations, and placement inside the public template checkout. It MUST NOT fabricate an upgrade baseline for an existing personalized vault or overwrite its content.

#### Scenario: Existing personal notes
- **WHEN** the destination contains a personal note or existing Git metadata
- **THEN** initialization exits nonzero without changing it and explains the reviewed manual-migration route

### Requirement: Private workspace boundary
Initialization SHALL copy only declared workspace assets, not source-repository Git history, remotes, tests, build credentials, or maintainer records. It MUST explain that personalized content belongs in a separate private location and that local storage does not constrain an external agent's data handling.

#### Scenario: Create from a public template release
- **WHEN** a user initializes a private workspace
- **THEN** it has no inherited public remote or commit history and its setup guidance explains the privacy boundary

### Requirement: Essential and optional onboarding
Initialization SHALL collect only essential workspace setup inputs, support explicit noninteractive defaults, and leave optional personal profiling to a later agent-guided workflow. Missing optional profile fields MUST NOT block unrelated use. It MUST show the next local command or prompt without installing agent adapters.

#### Scenario: Skip personal profiling
- **WHEN** a user creates a workspace without identity samples, integrations, or an agent selection
- **THEN** initialization succeeds with marked unconfirmed fields and actionable optional onboarding instructions

### Requirement: Read-only workspace diagnostics
`tustaruma doctor PATH` SHALL report structural errors, baseline compatibility, unresolved required setup, optional profile gaps, and canonical skill/adapter linkage. It MUST distinguish errors from warnings, return a documented machine-usable status, avoid network access by default, and never modify notes or reveal their full contents.

#### Scenario: Diagnose a partially configured workspace
- **WHEN** required structure is valid but optional profile fields remain unfilled
- **THEN** diagnostics report warnings rather than an unusable workspace, and leave all workspace bytes unchanged

#### Scenario: Missing baseline
- **WHEN** diagnostics find no usable upgrade baseline
- **THEN** they report upgrade unavailability and a backed-up manual migration path without inventing state
