# Design

## Context

See `proposal.md` for motivation. The payload is Markdown instructions; behavior is defined by `AGENTS.md.template`, `wiki/SCHEMA.md` and seven canonical skills. Existing rules already cover propose-before-write, `updated` vs `as_of`, source metadata (`pointer`, `mirror`, `derived`, `local-canonical`) and preserving history. The new rules extend those rather than adding a parallel system. The rules come from a private vault in long-term use; this change carries the generic behavior only, not that vault's content or employer specifics.

## Goals / Non-Goals

**Goals:**
- Give drafts one home and one lifecycle, with the same approval boundaries as the rest of the vault.
- Make the pointer handover explicit, since `content_type: pointer` exists but nothing says when to switch.
- Keep each rule short in `AGENTS.md.template`, with procedure detail in the skill that executes it.

**Non-Goals:**
- Publication integrations, external connectors, an automated landing tool or version-control tooling.
- A new canonical skill. The seven-skill contract and adapter set stay unchanged.
- Migrating any existing private vault.

## Decisions

### 1. `drafts/` at the vault root, outside `wiki/`

Drafts are a standard layer for iterating on unsettled documents. The complete blank payload always includes `drafts/README.md` with an empty register. Drafts are not entities and must not be cataloged as facts, so they sit beside `wiki/` rather than inside it. `drafts/README.md` is both the convention and the register, like `workstations/_archive/README.md`. Alternative: a `status: draft` frontmatter field on wiki pages. Rejected because agents already read the wiki as evidence; a field is easy to miss, a folder boundary is not.

### 2. Archive location reuses `workstations/_archive/`

Landed or dropped drafts move to `workstations/_archive/drafts/` after approval, so there is still one archive with one catalog. Alternative: `drafts/_archive/`. Rejected to avoid two archive conventions.

### 3. Pointer handover is a SCHEMA rule, applied by the landing step

`wiki/SCHEMA.md` gains the rule; the landing procedure in `drafts/README.md` and `tustaruma-scaffold` (pause/close section) applies it. The owner decides whether the external system is canonical; nothing is inferred from the act of publishing.

### 4. Version control is conditional

The template does not ship or require git. Rules are phrased "when the vault uses version control" so plain-folder vaults are unaffected. The re-read rule is unconditional because it protects owner edits in any setup.

### 5. Where each rule lives

| Rule | `AGENTS.md.template` | Procedure detail |
|---|---|---|
| Drafts are not facts | Files table row + one paragraph | `drafts/README.md`, `tustaruma-workspace` |
| Landing / dropping | Pointer to `drafts/README.md` | `drafts/README.md` |
| Pointer handover | Freshness and sources section | `wiki/SCHEMA.md` |
| Preserve owner edits | Permission boundaries | `tustaruma-workspace` step on writes |
| Fact sweep | Writing and maintenance | `tustaruma-workspace`, `tustaruma-session-audit` |
| Single rules home | New short section | `GUIDE.md` (why), `tustaruma-session-audit` (where rules go) |

`tustaruma-wiki-refresh` gains two report-only checks: wiki pages that cite drafts as evidence, and in-review drafts whose `lands_in` pages are missing.

## Risks / Trade-offs

- [More rules lengthen `AGENTS.md.template`] → Keep each to one or two sentences there; procedures go to skills.
- [Owners without git read version-control wording as a requirement] → Conditional phrasing plus an explicit "not required" line; covered by a walkthrough.
- [Sweep rule invites broad unrequested edits] → Sweep results are part of the proposal and stay within the approved scope; legitimately different hits are flagged only.
- [Pointer handover deletes something the owner wanted] → Retirement is proposed, never automatic, and history is preserved by archive or version control.

## Migration Plan

Existing vaults update manually: owners compare the incoming `AGENTS.md.template`, `SCHEMA.md` and skills with their files, add the seed register if missing and approved, and merge rules deliberately. Never overwrite an existing register or recreate a missing one without approval. Ordinary work in an older or customized vault can continue without it. Rollback is not copying the change.
