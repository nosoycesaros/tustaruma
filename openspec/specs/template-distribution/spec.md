# template-distribution Specification

## Purpose

Provide a complete blank Tustaruma vault independently of its development repository, including portable workflows and an explicit boundary for future creation tooling.

## Requirements

### Requirement: Dedicated copyable vault payload

The repository SHALL provide the complete blank-vault source under `template/`. Copying its contents, including hidden directories, into a separate empty destination and renaming root/scoped `AGENTS.md.template` and root `CLAUDE.md.template` to their active `.md` names there MUST produce the vault-root layout without requiring files from the repository parent.

#### Scenario: Create a vault by copying the payload
- **WHEN** a user copies all contents of `template/` into a separate empty directory and performs the documented destination-only instruction renames
- **THEN** the destination contains canonical root rules, a thin Claude pointer, memory, resources, wiki, workstations with scoped rules, canonical skills, optional application settings, and optional adapter source
- **AND** these files are not nested under another `template/` directory
- **AND** there are no duplicate `.md.template` instruction copies or separate common-defaults file

#### Scenario: Repository material stays outside the vault
- **WHEN** the payload's complete file inventory is inspected
- **THEN** it excludes repository history, root maintainer OpenSpec skills, `openspec/`, repository-only docs, and implementation tooling

### Requirement: Complete canonical vault skill bundle

The payload SHALL include `SKILL.md` for `tustaruma-draft-communication`, `tustaruma-meeting-notes-ingest`, `tustaruma-onboarding`, `tustaruma-scaffold`, `tustaruma-workspace`, `tustaruma-session-audit`, and `tustaruma-wiki-refresh` under `.agents/skills/`. Directory names and frontmatter names MUST agree, and their required local references MUST resolve within the copied vault.

#### Scenario: Use a skill without the development checkout
- **WHEN** a file-capable agent reads any bundled skill in an isolated copy of the payload
- **THEN** its canonical procedure and required bundled references are available without the development repository, a plugin, an account, or an installation step

#### Scenario: Preserve the full portable workflow set
- **WHEN** the payload skill inventory is checked
- **THEN** all seven branded skills are present with their approval, privacy, and source-handling boundaries
- **AND** maintainer-only OpenSpec skills are absent
- **AND** legacy unprefixed or `second-brain-*` skill directories are absent rather than retained as duplicate canonical procedures

#### Scenario: Follow maintained skill references
- **WHEN** a user follows a canonical skill reference in maintained payload instructions, documentation, another skill or an optional command
- **THEN** it resolves to the corresponding branded skill in the selected private vault
- **AND** contributor verification guidance checks the same branded inventory

#### Scenario: Adopt renamed skills in an existing private vault
- **WHEN** an owner consults the documented rename guidance
- **THEN** it provides the old-to-new skill mapping and advises backup, comparison and manual reconciliation of personalized skills and references
- **AND** it does not prescribe overwriting private content or imply automatic migration tooling

### Requirement: Optional adapters delegate to bundled procedures

The payload SHALL retain the optional Claude adapter source under `_setup/plugin/`. Adapter skills MUST use the same branded names as their canonical counterparts and resolve canonical procedures against the explicitly selected private vault rather than the development checkout. Documentation MUST distinguish included source from an installed or validated host integration.

#### Scenario: Resolve an adapter's canonical workflow
- **WHEN** an adapter requests `tustaruma-onboarding` in a copied private vault
- **THEN** it directs the agent to that vault's `AGENTS.md` and `.agents/skills/tustaruma-onboarding/SKILL.md`
- **AND** it grants no additional permissions and requires no maintainer files

#### Scenario: Adapter source is not an installation claim
- **WHEN** a user reads the copied vault's adapter documentation
- **THEN** it states that adapters are optional source, require vault access, and have not been validated as installed client integrations

#### Scenario: All adapters use branded counterparts
- **WHEN** the seven adapter skill directories and frontmatter names are inspected
- **THEN** each matches its branded canonical skill and delegates to that skill's private-vault-relative path
- **AND** existing optional command entry points delegate to the renamed procedures without becoming duplicate canonical sources

### Requirement: Self-contained vault paths and documentation

Paths and links inside the payload SHALL resolve relative to the copied vault, not acquire a repository `template/` prefix. Vault documentation SHALL explain manual creation and updates, preserve the public-template/private-vault boundary, and include an accessible MIT license.

#### Scenario: Follow instructions outside the repository
- **WHEN** a user follows `START-HERE.md`, performs the instruction renames, and reads `AGENTS.md`, `GUIDE.md`, or `README.md` in an isolated payload copy
- **THEN** bundled references resolve within that vault and the MIT license is available there
- **AND** manual setup and updates remain usable without a runtime or CLI

#### Scenario: Read a vault-relative wiki reference
- **WHEN** a bundled page links to an existing `wiki/` or workstation page
- **THEN** the link targets the corresponding path in the copied vault without a `template/` prefix
- **AND** intentional placeholders and optional future pages remain distinguished from existing targets

### Requirement: Explicit creation-only CLI roadmap

The repository SHALL document the future CLI in `docs/cli-roadmap.md` as planned, not implemented. Its initial contract MUST be limited to creating a new vault from the complete bundled template, including hidden files and canonical skills, into an explicitly chosen separate nonexistent or empty destination. It MUST materialize instruction sources under their active destination names without duplicate source files; this filename transformation MUST NOT execute copied content.

#### Scenario: Read the planned creation contract
- **WHEN** a contributor consults the CLI roadmap
- **THEN** it specifies a complete bundled payload as the only creation source, independent of the caller's working directory
- **AND** it requires refusal of nonempty destinations without overwriting existing content
- **AND** it excludes upgrades, merges, migrations, overwrite modes, account access, automatic personalization, and automatic plugin installation

#### Scenario: Distinguish the roadmap from available tooling
- **WHEN** a user reads the repository's setup and CLI information after this change
- **THEN** manual copying remains the available creation method
- **AND** no working CLI, installer, published package, or executable creation command is claimed
- **AND** CLI language, packaging, implementation, and release are deferred to a separate change
