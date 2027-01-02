---
name: tustaruma-scaffold
description: "Create, pause or close personal projects and focused workstations with explicit scope and approval."
---

# Scaffold projects and workstations

Read `AGENTS.md` and `wiki/SCHEMA.md`. Confirm a PRIVATE target vault. Use supplied decisions; ask only about missing scope, desired outcome, ownership, relevant sources or placement. A solo project needs no team, board or external account.

## New project

Before proposing a project or area page, prepare its **Sources of truth** line. Cite only the artifacts the owner names; do not add folders, siblings or exclusions. For missing sources, use *TBC* and ask. Keep supporting evidence separate.

1. Propose `wiki/projects/<name>.md` from its template: summary, current state with attributed source and verification date only when actually verified, next actions, blockers, relevant people if any, decisions and sources. Attribute owner-reported context; label unverified external state explicitly. Set status only when established by a stated source, otherwise omit it and note status unknown. Omit an unestablished `as_of`; never inherit status or verification dates from a template or an access check. Remove irrelevant template sections in the proposal.
2. Offer a project `MEMORY.md` only when a separate working history is useful, including solo learning or experimentation. Link it from the wiki page once it exists.
3. Offer project `AGENTS.md` only for specific behavioral rules not already defined at root. Keep changing facts in the wiki.
4. Supporting artifacts go into the nearest `resources/` folder. External systems are optional references, not required scaffolding.
5. Propose index entry, relevant existing-page links, optional workstation active-project reference and a wiki log entry together with the main files.
6. Apply only the approved scope and report actual paths changed. Do not invent contacts or create empty supporting pages to fill a checklist.

## New area or influence page

Propose an `areas/` page only for confirmed accountability. If the vault owner contributes to something owned by others, propose a page in the fitting existing section (for example `tech/` or `orgs/`) with a Part | Owner | My role table. Use directs, consults or informed when confirmed, otherwise leave the role unknown. Confirm the wording before proposing an influence link in `wiki/role/responsibilities.md`. Do not infer decision rights or accountabilities. Include navigation and log updates in the proposed scope.

## Rename or replace a wiki section

List these changes in the proposal; apply only the approved scope. Stop on path collisions.

1. Update the section row in `wiki/SCHEMA.md`.
2. Update the affected templates and pages' frontmatter `type` and type tag, and their definitions in the schema.
3. Update affected routing tables and route references, including relevant rules and skills.
4. Update the section heading and entries in `wiki/index.md`.
5. Update links to the old path throughout the vault except historical log entries. Preserve those entries and append the approved batch to `wiki/log.md`.
6. Check that every changed link resolves. Report the result and list any unresolved targets; do not call the rename verified while any remain.

## New workstation

Confirm that focused routing is useful and that an existing workstation cannot cover the need. Propose scoped `AGENTS.md`, a `MEMORY.md` working log and a root routing row. A project table should link to wiki pages rather than duplicate current status. Communications need not own projects. A workstation is a workflow container; it needs no wiki entity page.

## Pause or close

Propose the project status and a dated outcome/lesson; update its index placement and relevant active-project references after approval. Keep the wiki page. Archiving a working folder is optional and requires explicit approval for the move and destination. If authorized, check collisions, update links and the archive catalog, and preserve contents. Never delete or overwrite a folder as part of lifecycle cleanup. A request to pause does not itself authorize a move.

If the owner confirms a related draft has landed, follow `drafts/README.md` if present: propose the target and comparison with any published version, the changes for each `lands_in` page, and the archive move as separate numbered items. Landing or closing never authorizes publication or sending. Propose a pointer instead of keeping a live local copy only if publication occurred and the owner confirms the external source is canonical; otherwise retain the approved local canonical content. After separate approval of the move and destination, archive the landed or dropped working draft under `workstations/_archive/drafts/`, preserving contents and repairing register and catalog links. Record a one-line reason for a drop.

## Conventions

Use path-qualified links to actual pages. Distinguish rules, current facts and event history. Local task lists may be canonical; do not mirror external task statuses into MEMORY. Include source metadata only when a real relationship with that source exists. Log each approved wiki maintenance batch.

Never store credentials, passwords, access tokens or recovery codes in the vault, even if supplied in source material. Redact secrets and minimize sensitive personal or third-party details.
