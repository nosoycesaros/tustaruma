# workspace-ownership Specification

> Superseded on 2026-12-06: automated ownership enforcement and its manifest were removed at the owner's request. The requirements below describe the previous prototype. Ownership is now a manual convention, not a software guarantee.

## Purpose
Make the ownership of shipped workspace files explicit so users can personalize knowledge without turning every blank seed into upgrade-managed output.

## Requirements

### Requirement: Complete declared ownership
A release SHALL declare exactly one `template`, `user`, or `integration` owner for every hashed seed path. Missing, invalid or incompatible ownership metadata MUST block installation and upgrades with an actionable error rather than inferring ownership from contents.

#### Scenario: An old experimental manifest lacks ownership
- **WHEN** a schema-1 source or baseline is used
- **THEN** the operation fails without changing the vault and explains the reviewed migration route

### Requirement: Seed-only user content
Initialization SHALL seed user-owned files into an empty destination. Upgrades MUST NOT write, recreate or delete user-owned files, including unmodified or missing local seeds and newly introduced incoming user seeds.

#### Scenario: An untouched profile is still user-owned
- **WHEN** upstream changes a user-owned profile that locally equals the old blank seed
- **THEN** upgrade preserves the local file without replacing it or treating it as a conflict

#### Scenario: A user deletes an optional seed
- **WHEN** upstream includes an updated or new user-owned file
- **THEN** upgrading an existing vault does not recreate or add that seed and reports its seed-only treatment

### Requirement: Guarded maintained and integration files
Template-owned and integration files SHALL update only through baseline/local/incoming comparisons. Conflicting customizations MUST block the entire apply until explicitly resolved, and no global force-overwrite option is permitted.

#### Scenario: Local routing customization conflicts
- **WHEN** a customized integration entry differs from a changed incoming version
- **THEN** preview reports a conflict and apply changes nothing unless the user resolves it explicitly

### Requirement: Persistent ownership boundaries
Ordinary upgrades SHALL reject owner changes for any known path, including removed paths later reintroduced and user seed paths previously offered but not installed. Keep-local acknowledgement MUST NOT bypass ownership migration checks.

#### Scenario: A removed personal path is reclassified
- **WHEN** a later release reintroduces a formerly user-owned path as template-owned
- **THEN** preview and apply reject the ownership transition without modifying content or baseline

### Requirement: Unambiguous path identity
Manifest collisions and ownership history SHALL compare Unicode-normalized, case-folded path identities while preserving original spellings for I/O and metadata. Ambiguous aliases and different spellings of known paths MUST be rejected as unsupported migrations, even when their owners match.

#### Scenario: An alternate Unicode spelling targets a personal file
- **WHEN** an incoming NFC/NFD or case alias refers to a known path using a different spelling
- **THEN** preview and apply reject the alias before changes instead of treating it as a new upgrade-managed file

### Requirement: Small personalizable entry point
The root integration entry SHALL route agents to maintained defaults and a separate user-owned personal-rules file. Documentation MUST explain these ownership boundaries without promising agent compliance or technical access enforcement.

#### Scenario: Add personal preferences
- **WHEN** the owner adds preferences to the personal-rules file
- **THEN** the entry point directs compatible agents to those preferences and subsequent upgrades leave that file untouched
