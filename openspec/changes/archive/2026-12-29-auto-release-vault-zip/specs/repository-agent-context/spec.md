# Spec Delta

## MODIFIED Requirements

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
