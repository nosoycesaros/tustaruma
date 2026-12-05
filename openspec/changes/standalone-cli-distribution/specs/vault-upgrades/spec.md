# Vault Upgrades

## Purpose

Let users adopt reviewed template improvements without treating their personal knowledge as replaceable generated output or silently changing their workspace rules.

## ADDED Requirements

### Requirement: Explicit release resolution
Vault upgrades SHALL identify current and target template versions, allow a pinned target or verified local release source, and keep beta selection explicit. They MUST reject incompatible schemas, unsupported migrations, downgrades, or different contents under an already-installed version before mutation.

#### Scenario: An executable is updated first
- **WHEN** a CLI containing a newer bundled template is installed
- **THEN** the vault retains its previous baseline until the user explicitly upgrades that vault

#### Scenario: Offline source
- **WHEN** a user selects a trusted local template release
- **THEN** preview and apply operate without network access and validate the declared release files

### Requirement: Read-only actionable preview
`tustaruma upgrade PATH --check` SHALL report versions, proposed changes, conflicts, retained upstream removals, and compatibility failures without changing vault files, baseline, backups, or agent configuration. It MUST return a nonzero status when the plan cannot safely apply.

#### Scenario: A file blocks an incoming directory
- **WHEN** a personal file named `private` blocks an incoming `private/guide.md`
- **THEN** preview reports the incompatible destination and returns nonzero without any writes
- **AND** apply rejects the same condition before backing up or changing any files

### Requirement: Preserve customized and personal content
Upgrade planning SHALL compare installed release hashes, local content, and incoming release hashes. It MUST preserve unrelated files and local changes when upstream is unchanged, retain upstream removals, accept content already equal to incoming, and block all apply writes on unresolved conflicts.

#### Scenario: Both sides changed differently
- **WHEN** local agent rules and their upstream template have different edits since the installed baseline
- **THEN** the path is reported as a conflict and no changes are applied to any path

#### Scenario: Local personal content outside the manifest
- **WHEN** an upgrade updates template files beside personal notes
- **THEN** unrelated personal notes remain byte-for-byte unchanged and removed upstream files are retained and reported

### Requirement: Deliberate conflict acknowledgement
Users SHALL be able to preserve manually merged or customized conflict paths through repeated explicit `--keep-local PATH` acknowledgements. Unnamed conflicts MUST still block apply. No force-overwrite or automatic conflict-marker insertion into active rules is permitted.

#### Scenario: Keep one reviewed customization
- **WHEN** a user acknowledges an actual conflict path and no other unresolved conflicts remain
- **THEN** apply preserves that path, records the incoming release baseline, and updates only eligible other files

### Requirement: Confirmed preflight and safe apply
Apply SHALL revalidate source hashes, safe paths, all existing destination ancestors, schema compatibility, and local conflicts immediately before mutation. It MUST require explicit confirmation or an explicit noninteractive confirmation flag, and stop if a requested release is unavailable or invalid.

#### Scenario: Source changes after preview
- **WHEN** a selected release fails hash validation at apply time
- **THEN** apply exits nonzero without changing files, upgrade state, or backups

### Requirement: Collision-free recovery data
Before mutation, apply SHALL save replaced file bytes and the previous baseline in a private operation backup, with payloads in a namespace separate from recovery metadata. It MUST record newly created paths and document a tested restoration procedure.

#### Scenario: A template contains restore metadata-like filenames
- **WHEN** an incoming release updates a declared root `restore.json`
- **THEN** its original bytes remain recoverable and do not collide with operation metadata

### Requirement: Best-effort complete rollback
A handled apply failure SHALL attempt restoration of every previously changed file and baseline and remove newly created payload files. It MUST report every recovery failure, preserve backups, and avoid declaring success or a committed baseline after a partial operation.

#### Scenario: One restoration fails
- **WHEN** a write fails and restoring one file also fails
- **THEN** rollback still attempts every remaining restoration and reports the original failure, failed recoveries, and backup location

#### Scenario: State write fails
- **WHEN** payload writes succeed but saving the new baseline fails
- **THEN** old files and baseline are restored where possible and newly created payload files are removed

### Requirement: No silent personal-data transfer
Vault lifecycle commands SHALL not upload vault contents, enable telemetry, sync knowledge, schedule work, or grant connector access. Any release fetch MUST be limited to public release metadata and artifacts and disclose its network behavior.

#### Scenario: Resolve an online template release
- **WHEN** a user requests a remote upgrade preview
- **THEN** only release metadata and artifacts are fetched and no note content, profile, or vault file listing is transmitted
