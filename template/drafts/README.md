# Drafts

This optional layer holds plans, proposals and other documents the owner is still shaping. Drafts are not current facts or evidence for the wiki, MEMORY or profile resources. If `drafts/` is absent, do not recreate it unprompted; the rest of the vault works without it.

## Lifecycle

- `in-review`: Propose `drafts/<name>.md` (or `drafts/<name>/` for multi-file work) and a register row with the intended destination or audience (Target) and the wiki pages affected (Lands in, referred to as `lands_in`). Write both only after approval. Keep undecided material here; a fact the owner separately confirms may be proposed for the wiki on that confirmation alone.
- `landed`: The owner has confirmed the draft is final. Follow the approvals below; that confirmation does not authorize publication, wiki edits or an archive move.
- `dropped`: The owner has abandoned the draft. Propose the status change, a one-line reason and an archive move. Preserve the content and apply only approved changes.

## Landing and archival

When the owner says a draft has landed, show what will change as numbered proposals:

1. Name the target and show the proposed final content or diff. Compare it with the previously published version if one exists; report if that version cannot be accessed with authorization. Publish or send only with separate explicit authorization for that external action.
2. Show the outcome and exact proposed update for each `lands_in` page. If publication has occurred and the owner confirms the external system is canonical, propose a wiki `content_type: pointer` with the relevant `sor_*` fields and a short summary, not a local mirror. From then on, consult and update the external source only with authorization. If no external system is canonical, keep the authoritative final content `local-canonical` and do not propose a pointer handover. If the draft contains the only final copy, establish its approved local canonical home before retiring it.
3. Propose updating the register to `landed` and retiring the working draft to `workstations/_archive/drafts/`, not keeping it as a second live copy. For a `dropped` draft, use the same archive with the drop reason. Move only with explicit approval of the move and destination; check for collisions, update register links and the catalog at `workstations/_archive/README.md`, and preserve the original content as history. Never delete or overwrite history as part of this procedure.

## Register

| Draft | Status | Target | Lands in |
| --- | --- | --- | --- |