---
type: wiki-system
title: Systems of record
tags: [system]
updated: "{{YYYY-MM-DD}}"
sources: []
---

# Systems of record

Where each kind of information lives. Local Markdown works without accounts or connectors. Record only sources you actually use; an external URL is not permission to access it.

| Information | Canonical location | Access and limits |
|---|---|---|
| Goals | [[wiki/role/priorities]] | PRIVATE local note |
| Project context | Relevant `wiki/projects/` page | Local goals or dated summaries; external status remains governed by its authoritative source |
| Decision history | Relevant `MEMORY.md` | PRIVATE local log |

## Optional external sources

Record only chosen sources. Identify the specific project, database, space or page, not merely a product name. What the owner says a source governs is separate from whether it can be read. Leave uncertain locations/authority explicit; do not resolve conflicts from tool availability or timestamps alone.

| Source / resource | Canonical URL or identifier | Information governed / authority scope | Access status | Checked on | Observed limits |
|---|---|---|---|---|---|

Illustrations only, not configured sources: a specific Jira project might govern tasks, a Notion database planning, and a Confluence page approved documentation. Confirm the actual authority with the owner. None implies global access to that service; local summaries do not supersede external authorities.

## Optional access results

| Status | Meaning |
|---|---|
| Not checked | No read attempted, including declined/deferred authorization |
| Accessible | The specific authorized resource was successfully read |
| Inaccessible | An authorized read did not establish resource access; note the observed limitation |
| No suitable tool | Available capabilities cannot check the resource; no read attempted |

Use the actual check date only when a read was attempted, scoped to that resource; leave it unset otherwise. Access today does not guarantee future access or verify project content. A login page or service homepage is not resource-access evidence. Access checks alone never establish project `as_of` or `sor_last_synced`.

Read checks require explicit authorization for the listed resources/purposes and use only already available access; no authentication or connector setup is initiated during onboarding. Permission to check is not permission to save locations/results. Keep credentials and tokens elsewhere. Other pages link here or to a dedicated source page instead of duplicating ID tables. Never imply automatic synchronization.
