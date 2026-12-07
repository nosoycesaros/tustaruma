# Spec Delta

## MODIFIED Requirements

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
