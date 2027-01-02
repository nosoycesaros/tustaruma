# Design

## Context

See `proposal.md`. The rules generalize behaviors from a private vault in long-term professional use. Each has a natural home in an existing file; none needs a new skill. Some depend on `drafts/` from `add-drafts-and-change-safety`.

## Goals / Non-Goals

**Goals:**
- Put each rule where the agent will read it at the moment of need (a template field, a skill step), with at most one line in `AGENTS.md.template`.
- Keep rules domain-neutral: they must read naturally for personal, learning and professional vaults.

**Non-Goals:**
- Decision-rights frameworks, team or sprint conventions, holiday calendars or any employer-specific routing.
- Shipping a scheduler or making scheduled refresh a default.

## Decisions

### 1. Rules live in templates and skills, not only in AGENTS

| Rule | Primary home | Also referenced in |
|---|---|---|
| Sources of truth | `areas/_template.md`, `projects/_template.md` (a "Sources of truth" line) | `SCHEMA.md` rule, `tustaruma-scaffold` |
| Ownership vs influence | `SCHEMA.md` areas row, `tech/_template.md` ownership table | `role/responsibilities.md` influence section, `tustaruma-scaffold` |
| Name variants | `people/_template.md` "Also known as" field | `tustaruma-meeting-notes-ingest`, `tustaruma-workspace` |
| People who leave | `people/_template.md` status line | `tustaruma-session-audit`, `tustaruma-wiki-refresh` |
| Partial answers | `_review/_template.md` | `tustaruma-workspace` |
| Loose-file triage | `tustaruma-wiki-refresh` report section | `tustaruma-session-audit` |
| Section rename | `tustaruma-scaffold` new subsection | `SCHEMA.md` "new sections" rule |
| Scheduled refresh contract | `GUIDE.md` optional section | `tustaruma-wiki-refresh` (still no scheduling) |

Alternative: one "hygiene" skill. Rejected because the rules fire inside other workflows (ingest, scaffold, audit); a separate skill would not be loaded at that moment and would break the seven-skill contract.

### 2. Influence pages reuse existing sections

No new `influence/` section. The ownership table goes on whichever existing section fits (`tech/` for components, `orgs/` for groups). This keeps the section set stable.

### 3. Departure is a page field, not a folder move

Moving pages of people who left breaks links. A `Status: left (date)` line keeps links intact and is easy to check in audits.

### 4. Scheduled refresh stays documentation

The template's stance is no automatic refresh. The contract is written as an example the owner may adopt in `resources/personal-rules.md`, which is user-owned and outside upgrades.

## Risks / Trade-offs

- [Templates grow fields many owners never need] → Fields are optional prompts; the existing "drop irrelevant sections" rule applies.
- [Name-variant search raises privacy concerns] → Search only within the vault and supplied sources; record only confirmed variants.
- [Dependency on drafts change] → References to `drafts/` are conditional ("if the vault uses drafts"), so the change can land alone.

## Migration Plan

Manual merge, as for other template changes. Existing person pages can gain the new fields when next edited; nothing requires a bulk rewrite.
