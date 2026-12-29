# Proposal

## Why

Once a private vault holds more than a few projects and relationships, the same mistakes recur: agents record extra "sources of truth" the owner never named, create area pages for things the owner only influences, split one person into two pages because tools spell names differently, assign work to people who have left, and apply guesses when the owner answered only some questions. Loose files and section renames also leave broken links. These are generic knowledge-hygiene rules, independent of any employer or tool.

## What Changes

- Sources of truth: record exactly the sources the owner names, mark the rest *TBC* and ask; area and project pages declare their sources of truth near the top.
- Ownership vs influence: `areas/` is for what the owner is accountable for; something they only influence gets a page with a Part | Owner | My role (directs, consults, informed) table, typically under `tech/` or `orgs/`, linked from `role/responsibilities.md`.
- Name variants: before creating a person page for an unmatched name, search existing pages for the first name and known variants and ask; record confirmed variants on the page.
- People who leave: keep their pages, marked as left with a date if known; never name them as owners or assign them work; flag them in drafts and open actions during audits.
- Partial answers: apply only what the owner answered and keep the rest open in `wiki/_review/`.
- Loose-file triage: present loose or duplicate files as a per-file table (what it is → proposal) and act only on approved rows.
- Section rename checklist in `tustaruma-scaffold`: schema row, frontmatter type and tag, routing, index heading, links (except log history), then a link check.
- An opt-in scheduled-refresh contract as a documented example in `GUIDE.md`, not a maintained default: which sections a scheduled job may rewrite and what it may only flag.

## Capabilities

### New Capabilities

- `vault-knowledge-hygiene`: Rules for recording sources of truth, ownership and influence, people identity and departures, partial answers, loose files and section renames in a private vault.

### Modified Capabilities

None.

## Impact

- Payload edits: `AGENTS.md.template`, `wiki/SCHEMA.md`, `wiki/people/_template.md`, `wiki/areas/_template.md`, `wiki/projects/_template.md`, `wiki/tech/_template.md`, `wiki/role/responsibilities.md`, `wiki/_review/_template.md`, `GUIDE.md`, and the canonical skills `tustaruma-workspace`, `tustaruma-scaffold`, `tustaruma-meeting-notes-ingest`, `tustaruma-session-audit` and `tustaruma-wiki-refresh`.
- No new seed files, skills, tooling or scheduling. The scheduled-refresh contract is documentation the owner may adopt in `resources/personal-rules.md`; the default stays "no scheduling".
- Builds on `add-drafts-and-change-safety` where it references drafts; it can land independently if the drafts references are made conditional.
