# repository-agent-context Specification

## Purpose

Give agents accurate contributor context in the Tustaruma source repository while preserving independent personal-vault instructions in its distributable template.

## Requirements

### Requirement: Contributor-specific repository entry point

Repository-root `AGENTS.md` SHALL identify the checkout as Tustaruma's public development source, explain the template and maintainer boundaries, and route repository work to relevant project documentation and OpenSpec artifacts rather than personal-vault onboarding.

#### Scenario: Start a repository development task
- **WHEN** an agent reads repository-root `AGENTS.md`
- **THEN** it learns that `template/` is the blank vault payload and root `.agents/skills/` and `openspec/` are maintainer material
- **AND** it is not directed to load template identity, memory, or personal rules as contributor context
- **AND** it is instructed not to collect personal data into the public source

### Requirement: Independent vault entry point

`template/AGENTS.md.template` SHALL be the single canonical source of maintained common vault rules and context routing, combining the former entry point and defaults without a separate `.agents/defaults/AGENTS.md`. Setup SHALL rename it to root `AGENTS.md` only in private destinations or isolated release staging. It SHALL read `resources/personal-rules.md` and route to task-relevant canonical skills relative to the vault root, preserving existing permission and personal-content boundaries.

#### Scenario: Start a task in a copied private vault
- **WHEN** an agent reads the copied vault's `AGENTS.md`
- **THEN** it contains the maintained common rules and routes to personal rules and canonical skills without a second defaults file
- **AND** it does not depend on contributor instructions or maintainer planning outside the vault
- **AND** external actions still require separate explicit authorization

#### Scenario: Edit template content as a contributor
- **WHEN** an agent inspects `template/AGENTS.md.template` or scoped template instruction sources during repository development
- **THEN** the repository entry point explains that these files describe the shipped vault's behavior, not the contributor's identity or onboarding state
- **AND** the agent preserves their intended vault semantics without personalizing the public payload

#### Scenario: Avoid active vault instructions in the source checkout
- **WHEN** the payload instruction inventory is inspected during development
- **THEN** root and scoped vault rules use `AGENTS.md.template` and the Claude pointer uses `CLAUDE.md.template`
- **AND** no active `AGENTS.md` or `CLAUDE.md` exists inside `template/`
- **AND** setup documents private-destination or isolated release-staging renames before agent use, without overwriting existing targets or retaining duplicate source copies

#### Scenario: Package active instructions without changing contributor context
- **WHEN** release tooling performs the documented renames in disposable staging outside the source payload
- **THEN** it preserves the maintained instruction bytes and leaves source filenames unchanged
- **AND** it neither adopts staged vault instructions as contributor context nor starts onboarding

### Requirement: Context-correct host entry points

Contributor context SHALL reside in repository-root `AGENTS.md`; development MUST NOT require a root `CLAUDE.md`. The vault host source SHALL be `template/CLAUDE.md.template`, renamed to `CLAUDE.md` only in a private destination or isolated disposable release staging, and SHALL route to that vault's adjacent `AGENTS.md`. It SHALL be a thin pointer, not a duplicate common-rules source. Host entry points MUST NOT depend on the other context or grant additional permissions.

#### Scenario: Develop without a root Claude entry point
- **WHEN** a contributor or agent consults development instructions
- **THEN** repository-root `AGENTS.md` supplies contributor context
- **AND** absence of repository-root `CLAUDE.md` is not a verification failure or a reason to create one

#### Scenario: Open a copied vault with a Claude-compatible host
- **WHEN** the host reads the copied vault's `CLAUDE.md`
- **THEN** it is routed to that vault's adjacent `AGENTS.md` without a development repository dependency

#### Scenario: Package a thin host pointer
- **WHEN** release tooling materializes the pointer under its active filename
- **THEN** the pointer remains byte-identical to the source and delegates to the packaged adjacent `AGENTS.md`
- **AND** no contributor entry point is copied into the archive

### Requirement: Accurate development and verification guidance

Contributor instructions SHALL describe the current documentation-and-template project, identify the CLI as future creation-only work, and name only verification procedures that exist. They MUST NOT treat retired updater specifications as current functionality or claim nonexistent automated tests or build commands.

#### Scenario: Consult contributor verification instructions
- **WHEN** a contributor reads repository-root `AGENTS.md` and `README.md`
- **THEN** they can find template-copy, skill-inventory, path, and instruction-routing verification guidance
- **AND** manual checks are distinguished from automated tooling and actual execution results
- **AND** the retired updater and future CLI are not presented as runnable features

### Requirement: Distinct contributor and vault documentation

Repository-root `README.md` SHALL describe the development layout and direct users to copy the contents of `template/`. Vault-facing documentation SHALL reside in the payload, with repository paths used only from contributor documentation and vault-relative paths used inside the payload.

#### Scenario: Find the correct setup source
- **WHEN** a user starts from repository-root `README.md`
- **THEN** the setup path identifies `template/` as the payload and includes hidden directories in the copy instructions
- **AND** it describes renaming the root/scoped `AGENTS.md.template` and root `CLAUDE.md.template` only in the private destination
- **AND** it does not direct the user to copy the repository root or personalize the public template in place
