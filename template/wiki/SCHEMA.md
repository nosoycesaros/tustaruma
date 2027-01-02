---
type: wiki-schema
title: Wiki schema
description: Personal knowledge page types, source conventions and maintenance rules.
tags: []
updated: "{{YYYY-MM-DD}}"
---

# Wiki schema

## Purpose and layers

The wiki is the dated, compiled view of the owner's life, career, learning and projects. It is not a live feed. Local files can be the source of truth; professional tools are optional.

| Layer | Where | Role |
|---|---|---|
| Sources and history | Relevant MEMORY logs, resources and supplied notes; optional authorized external sources | Evidence and detailed events |
| Wiki | `wiki/` | Current summaries, goals, relationships and provenance |
| Drafts | `drafts/README.md` ([register](../drafts/README.md)) | Unsettled documents, never current-state evidence |
| Rules and procedures | Root/scoped AGENTS and `.agents/skills/` | How agents work; not an entity database |

## Project files

Every tracked project has `wiki/projects/<name>.md`: purpose, dated current state, next actions, blockers, decisions and sources. A project MEMORY log is optional when separate history helps, including solo learning or experiments. Project AGENTS is optional and contains only specific rules. Artifacts belong in the nearest `resources/` folder.

Do not duplicate external task statuses in MEMORY. Local task lists may be canonical. A wiki summary of an external task records the source and `as_of` only for actually verified state; otherwise label it unverified. Neither form promises live synchronization.

Closing or pausing means an approved status/outcome update, not deletion. Keep the wiki page and index history. Moving a working folder into `_archive/` is optional and separately authorized; preserve contents and repair links.

## Sections

| Folder | One page per… | Useful sections |
|---|---|---|
| `areas/` | Ongoing commitment or responsibility the vault owner is accountable for | Sources of truth, Summary, Current state, Related projects |
| `projects/` | Effort with an intended outcome | Sources of truth, Summary, Current state, Next actions and blockers, Key decisions, Sources |
| `role/` | Goals or responsibilities across personal/career life | Priorities, commitments, next steps; optional decision rights |
| `people/` | Relevant person or relationship | Context, shared projects, useful preferences; professional title/role only if relevant |
| `partners/` | Service provider, collaborator or optional vendor | Purpose, contacts, commitments, open questions, sources |
| `systems/` | Local or external information source | What lives there, paths/URLs, access limits |
| `tech/` | Useful technical component | What it is, related projects, decisions, references |
| `boards/` | Optional planning board in any tool | What it tracks, source location, conventions |
| `orgs/` | Optional community, organization or group | Purpose, relationship, relevant people |
| `1on1s/` | Optional recurring conversation | Dated agreed topics, decisions and actions |
| `_review/` | Unresolved question set | Questions, evidence needed, resolution notes |

Use the existing templates as starting points. `role/` has starter pages rather than a `_template.md`. Template fields are prompts, not required personal disclosures. Drop irrelevant sections in private pages. Propose a new section only when existing ones do not fit; include its conventions/template in the proposal. For a section rename, follow the checklist in `.agents/skills/tustaruma-scaffold/SKILL.md`.

For something the vault owner influences but is not accountable for, propose a page in the fitting existing section (for example `tech/` or `orgs/`), with a Part | Owner | My role table. Use directs, consults or informed for My role when confirmed; leave unknowns open. Confirm the wording before proposing an influence link in `wiki/role/responsibilities.md`. Do not add decision rights or accountabilities without owner confirmation.

## Frontmatter

Use the relevant type: `wiki-area`, `wiki-project`, `wiki-role`, `wiki-person`, `wiki-partner`, `wiki-system`, `wiki-tech`, `wiki-board`, `wiki-org`, `wiki-1on1` or `wiki-review`.

```yaml
---
type: wiki-project
title: "Language study"
tags: [project, learning]
status: active
updated: "YYYY-MM-DD"
as_of: "YYYY-MM-DD"
sources: []
---
```

This is an illustrative schema example, not a seeded fact. Set `updated` to the actual edit date on edited wiki/resource pages. Project and area pages include `as_of` only when the stated current information was actually verified against an identified source; otherwise omit it and explicitly label the state unverified. Owner confirmation can establish local goals or preferences without verifying external status. Status values, when established: `active`, `blocked`, `paused`, `done`, `cancelled`; omit unknown status rather than inheriting the example's `active`. Do not advance verification dates for formatting, passive reads, access checks or unverified historical notes.

Local-canonical is the default. Optional source metadata describes an actual source relationship:

```yaml
content_type: mirror # pointer, mirror, derived, or local-canonical
sor_system: "chosen system name"
sor_id: "native identifier, if needed"
sor_url: "canonical source URL, if any"
sor_version: "version, if available"
sor_last_synced: "YYYY-MM-DD"
```

Only record a sync date when source comparison/import actually happened. Pointer means link/summary; mirror means copied content; derived means synthesis. No type authorizes external access, sync or publication. AGENTS/MEMORY are local-canonical and need no source frontmatter.

After separately authorized publication of landed content, hand authority over only if the owner confirms the external system is canonical. Propose a wiki `content_type: pointer` with the applicable `sor_*` fields and a short summary, and propose retiring the draft under the register's archive procedure instead of keeping a parallel live copy. Future questions and edits go to the canonical source, within authorized access; the pointer is navigation. Sharing a noncanonical copy leaves the final vault content `local-canonical` and does not trigger a handover.

## Tags

Use a small taxonomy; propose additions before using them. Do not import an external service's labels wholesale.

- Types: `role`, `area`, `project`, `person`, `partner`, `system`, `tech`, `board`, `org`, `1on1`.
- Optional domains: `personal`, `career`, `learning`, `creative`, `home`, `community`.
- Optional status signals: `active`, `blocked`, `paused`, `at-risk`.
- Resource tags: `identity`, `profile`, `voice`, `writing`, `communication`, `ways-of-working`, `tools`, `style`, `audience`, `templates`.

## Rules

1. Date current state and cite evidence. Roughly 30 days is a review cue, not an automatic expiry. Label stale/unverified state as last known.
2. Compare source authority, scope and dates. Preserve unresolved conflicts with attribution; newer alone does not mean correct.
3. Link to external material rather than copying sensitive or large source content. Follow it only when relevant and authorized. Missing access does not justify invented facts.
4. Use path-qualified wikilinks for real related entities with pages. Do not require a fixed number of links or create unwanted personal records. Template/example placeholders are not real links.
5. Add new wiki pages to `index.md`; templates and review drafts are not cataloged as established facts. Append one entry to `log.md` for each approved wiki maintenance batch.
6. Propose exact changes and apply only approved scope. Refresh has no blanket write exception. A read-only review does not itself need a log write.
7. Credentials never belong here. Minimize sensitive personal and third-party information and get explicit approval before retaining it. Raw transcripts generally remain source artifacts, not wiki pages.
8. Keep pages scannable, roughly 200 lines or less where practical; propose splits rather than discarding history.
9. Keep source identifiers and locations in `systems/` or a dedicated board page; other pages link to the canonical map instead of duplicating tables.
10. A resolved review question is marked/dated or moved only within approved scope, not silently deleted. Never rewrite historical events to match current facts.
11. Put **Sources of truth** near the top of area and project pages. List exactly the sources the owner names, with no added parent folders, sibling files or notes about what is not a source. For each unnamed source, mark it *TBC* and ask. Supporting evidence elsewhere on the page does not become a source of truth.
