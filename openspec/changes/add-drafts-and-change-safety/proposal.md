# Proposal

## Why

The vault has a home for facts (wiki), history (MEMORY) and rules (AGENTS), but none for work the owner is still shaping: plans, proposals, essays and documents meant for somewhere else. In practice these get saved as wiki pages or loose files and are later quoted as fact. Long-lived private vaults also show three recurring ways agents lose or fork the owner's work: overwriting hand edits made between turns, fixing a fact in one file while copies elsewhere stay wrong, and keeping a second copy of the vault rules in an agent-specific config that then drifts.

## What Changes

- Ship `drafts/` as a standard layer for iteration in every new vault. Its `drafts/README.md` seed defines the purpose, lifecycle (`in-review`, `landed`, `dropped`), empty register table with a `lands_in` column, and landing procedure requiring owner approval at each external step.
- Add rules that drafts are proposals, never facts: agents do not quote a draft as current state and do not use it to update wiki pages until it lands.
- Add a source-of-truth handover rule: when approved content is published to an external system that becomes canonical, the local draft is retired and replaced by a `content_type: pointer` page, so no stale local copy survives.
- Add change-safety rules: re-read (and, when the vault uses version control, diff) a file before editing it, build on the owner's current wording, stage and record only the files the agent touched, and keep one record per approved batch.
- Add a fact-sweep rule: after an approved fact correction, search the vault for other copies of the fact and for counts or enumerations it changes, fix clear duplicates within the approved scope and flag ones that may legitimately differ.
- Add a single-rules-home rule: vault rules live in the vault; agent-specific configs point to them rather than copying them, and any unavoidable copy is compared with the vault before it is relied on.
- Route the new rules through `AGENTS.md.template`, `wiki/SCHEMA.md`, `GUIDE.md` and the relevant canonical skills. No new skill is added; the seven-skill inventory is unchanged.

## Capabilities

### New Capabilities

- `vault-drafts`: Standard work-in-progress layer, its lifecycle, the drafts-are-not-facts boundary and the handover to an external source of truth.
- `vault-change-safety`: How agents edit an existing private vault without losing owner edits, leaving stale duplicate facts or forking the vault rules into agent-specific copies.

### Modified Capabilities

None. The payload gains one seed file, but the `template-distribution` requirements already cover a complete copyable payload; the seven-skill contract is unchanged.

## Impact

- Payload: new `drafts/README.md`; edits to `AGENTS.md.template`, `wiki/SCHEMA.md`, `GUIDE.md`, `README.md` (layer table), and the canonical skills `tustaruma-workspace`, `tustaruma-scaffold`, `tustaruma-session-audit` and `tustaruma-wiki-refresh`. Adapters keep delegating and need no content change.
- Existing private vaults adopt the changes manually. A missing register is never recreated without approval, and an existing register is never overwritten with a blank seed.
- No executable tooling, version-control requirement, publication integration or scheduling. Version-control steps are conditional on the owner already using it.
