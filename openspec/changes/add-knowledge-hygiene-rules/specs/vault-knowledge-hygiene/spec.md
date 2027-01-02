# Spec Delta

## Purpose

Keep a growing private vault accurate about where truth lives, who owns what and who people are, so agents do not manufacture authority, duplicate identities or guess answers.

## ADDED Requirements

### Requirement: Sources of truth are exactly what the owner names

Agents SHALL record as sources of truth only the artifacts the owner names, and SHALL NOT add containing folders, sibling files or notes about what is not a source. Unnamed sources are marked *TBC* and raised as a question. Area and project pages declare their sources of truth near the top of the page.

#### Scenario: Owner names one document as canonical
- **WHEN** the owner names one specific document as the source of truth for an area
- **THEN** the agent proposes exactly that link in the area's sources-of-truth line
- **AND** does not add the folder it sits in or other documents found nearby

#### Scenario: Source not yet named
- **WHEN** a page needs a source of truth the owner has not named
- **THEN** the agent writes *TBC* and asks, rather than choosing a plausible candidate

### Requirement: Accountability and influence are distinct

An `areas/` page SHALL only be proposed for something the owner is accountable for. For something the owner contributes to or influences without owning, agents SHALL propose a page with an ownership table (Part | Owner | My role: directs, consults or informed) in the fitting section and link it from `role/responsibilities.md`, rather than an area page. Agents SHALL NOT add decision rights or accountabilities without the owner's confirmation.

#### Scenario: Owner advises on a shared component
- **WHEN** the owner describes something they advise on but another person owns
- **THEN** the agent proposes a page with an ownership table naming each part's owner and the owner's role
- **AND** proposes an influence line in `role/responsibilities.md` only after the owner confirms its wording

### Requirement: One page per person across name variants

Before proposing a new person page for a name that matches no page, agents SHALL search existing people pages and other relevant files for the first name and likely variants (other surnames, shortened names, transliterations), and SHALL ask the owner whether it is an existing person. Once confirmed, all known variants are recorded on that person's page.

#### Scenario: Same person, different spelling
- **WHEN** a source spells a person's name differently from the existing page
- **THEN** the agent asks whether it is the same person before creating a page
- **AND** after confirmation proposes adding the variant to the existing page

### Requirement: People who leave keep their pages

When a person leaves a shared context, their page SHALL be kept and marked as left (with a date if known), so links still resolve. Agents SHALL NOT name them as owners or assign them work, and SHALL flag remaining references in open actions and drafts during audits.

#### Scenario: Draft still names a departed person
- **WHEN** an audit finds a person marked as left named as an owner in an open action or draft
- **THEN** the agent flags it and proposes "owner unknown" or asks who now owns it

### Requirement: Partial answers stay partial

When the owner answers some questions in a batch, agents SHALL apply only the answered items and keep the rest open in the relevant `wiki/_review/` file. A blanket remark does not settle specific factual questions such as a person's availability or a handover outcome.

#### Scenario: Owner answers two of five questions
- **WHEN** the owner answers two questions from a five-item review list
- **THEN** the agent proposes edits for those two and leaves the other three open with their evidence-needed notes

### Requirement: Loose files are triaged per file

When agents find loose, duplicated or misplaced files, they SHALL present a per-file table classifying each (copy of something canonical elsewhere, open topic, scratch artifact, other) with a proposal, and SHALL act only on approved rows. A copy of something canonical elsewhere is compared with the canonical version before it is proposed for removal.

#### Scenario: Stale copy of an external procedure
- **WHEN** the vault contains a copy of a procedure maintained elsewhere
- **THEN** the agent compares the two, reports differences and proposes replacing the copy with a link, acting only on approval

### Requirement: Section renames keep the vault linked

When an approved change renames or replaces a wiki section, agents SHALL update the schema section row, frontmatter `type` and type tag, routing tables, the index heading and every link to the old path except historical log entries, and SHALL verify that every changed link resolves.

#### Scenario: Owner renames a section
- **WHEN** the owner approves renaming a wiki section
- **THEN** the agent's proposal lists each of those updates and ends with a link check whose result is reported

### Requirement: Scheduled refresh is opt-in and bounded

The payload SHALL keep "no scheduling" as the default and MAY document an example contract for owners who choose to schedule a refresh: the job rewrites only named sections (for example Current state and Open work) from named sources, records the verification date it actually checked, and only flags everything else (staleness, broken links, off-taxonomy tags, duplicated statuses). The example MUST be placed where it is clearly optional and owner-adopted.

#### Scenario: Owner wants a weekly refresh
- **WHEN** the owner asks to schedule a refresh
- **THEN** the agent offers the documented contract for the owner to adopt in `resources/personal-rules.md`
- **AND** does not create a schedule without separate explicit authorization
