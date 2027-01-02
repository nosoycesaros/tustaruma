# Spec Delta

## Purpose

Give the owner a place to iterate on documents that are not yet facts, and define how a draft lands, is dropped or hands its authority to an external source of truth.

## ADDED Requirements

### Requirement: Standard drafts layer

The complete blank payload SHALL include `drafts/README.md` as the standard work-in-progress layer at the vault root. The register SHALL describe a lifecycle with the states `in-review`, `landed` and `dropped` and contain a table with at least Draft, Status, Target and Lands in columns. The seed MUST be blank: no example drafts, personal topics or real targets.

#### Scenario: New vault starts from the complete template
- **WHEN** a new vault is created by copying the full template or using its release archive
- **THEN** it includes `drafts/README.md` with an empty register without requiring an opt-in

#### Scenario: Owner starts a document they are still shaping
- **WHEN** the owner asks an agent to work on a plan, proposal or other document that is not settled
- **THEN** the agent proposes a `drafts/<name>.md` (or `drafts/<name>/` folder for multi-file work) and a register row naming its intended target and the wiki pages it will land in
- **AND** writes them only after approval

#### Scenario: Existing vault has no drafts register
- **WHEN** an older or customized vault has no `drafts/README.md`
- **THEN** other workflows continue to work and agents do not recreate it without approval
- **AND** if requested draft work needs the register, the agent flags its absence and proposes restoring it

### Requirement: Drafts are proposals, not facts

Agents SHALL NOT quote a draft as current state, use it as evidence for a status answer, or use it to update wiki pages, MEMORY logs or profile resources until the owner says it has landed. A fact the owner separately confirms while a related draft is in review MAY be written to the wiki as a fact; only the undecided parts stay in the draft.

#### Scenario: Status question touches a draft
- **WHEN** the owner asks about the current state of a topic that has both a wiki page and an in-review draft
- **THEN** the agent answers from the wiki page and its date, and mentions the draft only as a pending proposal

#### Scenario: Owner confirms one fact mid-review
- **WHEN** the owner confirms a specific fact (for example a date another party agreed) while the draft that mentions it is still in review
- **THEN** the agent may propose that fact for the wiki page and leaves the rest of the draft unlanded

### Requirement: Landing requires explicit approval at each step

When the owner says a draft has landed, the agent SHALL show what will change (including a comparison with any previously published version), publish or send only with separate explicit authorization for that external action, propose the outcome for each `lands_in` page, and then propose archiving the draft. Dropping a draft records a one-line reason. Neither action deletes history without authorization.

#### Scenario: Owner says a draft is final
- **WHEN** the owner says a draft has landed
- **THEN** the agent lists the target, the `lands_in` page updates and the archive move as numbered proposals
- **AND** performs no external publication without a separate explicit go-ahead

#### Scenario: Owner drops a draft
- **WHEN** the owner abandons a draft
- **THEN** the agent proposes marking it `dropped` with a reason and archiving it, preserving its content

### Requirement: Published content hands over the source of truth

When landed content is published to an external system that the owner treats as canonical, the agent SHALL propose retiring the local draft instead of keeping it as a parallel copy, and SHALL leave a wiki page with `content_type: pointer`, the relevant `sor_*` fields and a short summary. From then on, changes are made in the external system and the local page is only navigation.

#### Scenario: Document is published to an external wiki
- **WHEN** a landed draft is published to an external document system the owner names as the source of truth
- **THEN** the agent proposes a pointer page with source metadata and summary, and proposes removing or archiving the local copy
- **AND** later questions about the document consult the external source rather than the retired draft

#### Scenario: External system is not canonical
- **WHEN** the owner shares a copy externally but keeps the vault as the source of truth
- **THEN** the local file stays `local-canonical` and no pointer handover is proposed
