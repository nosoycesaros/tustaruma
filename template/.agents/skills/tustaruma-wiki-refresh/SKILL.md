---
name: tustaruma-wiki-refresh
description: "Review freshness and consistency in a personal vault; propose updates without automatic writes."
---

# Wiki review and refresh

Run only when the owner requests it. Default to read-only findings and proposals. No scheduled run or external status rewrite is pre-approved by this skill.

## 1. Scope and evidence

Read root rules and schema, then the requested pages. If scope is broad, use the index to identify active project/area pages and say what was checked. Read relevant local sources first. Follow an external source only within explicitly authorized access. Missing connectors never prevent a local consistency review; report inaccessible sources and use last-known dates.

Compare current state and open actions with actual evidence. Respect source authority and scope as well as timestamps. Flag conflicting claims; do not silently choose the newest. A 30-day-old `as_of` is a review cue, not an automatic expiry rule. Never advance `as_of` just because the review ran or a page was reformatted.

## 2. Report without fixing

List stale or unverified state, broken real wikilinks, missing index entries, off-taxonomy tags, oversized pages, placeholder values presented as facts and duplicated external statuses in MEMORY. Distinguish template/example links from broken real links. Note local-canonical tasks are allowed. Check optional external mirror drift only when relevant and accessible.

Report wiki pages in scope that cite drafts as evidence, not links labeled as pending proposals. If `drafts/README.md` exists, report in-review drafts in scope whose registered `lands_in` paths do not resolve to wiki pages. If the register is absent, skip the register check; do not recreate it or fix any findings without approval.

For each proposed correction show file, section, exact text, evidence/date and uncertainty. Propose changes to Current state or Open work only when supported; do not rewrite goals, relationships or decisions based on a task tracker alone.

Flag departed people still referenced in open actions and, if the vault uses drafts, in relevant drafts. If they are named as owners or assignees, propose owner unknown or ask for the successor; retain their person pages and historical attributions.

Report loose, duplicated or misplaced files as a table: File | Classification | Evidence/differences | Proposal. Classify each row as a copy of canonical material, open topic, scratch artifact or other. Compare copies against the authorized canonical source and report differences before proposing removal or replacement with a link. If comparison is unavailable, report the limitation and leave removal unproposed. Act only on individually approved rows.

## 3. Apply only approved proposals

Wait for explicit approval. Write only the approved scope, update edit dates and only genuinely verified state dates, maintain index entries and append a `refresh` entry naming changed pages in `wiki/log.md`. No log write is needed for a read-only review unless separately approved. Report actual writes, skipped sources, remaining risks and unresolved conflicts. Never push to external systems or create scheduled activity.

For a separately authorized scheduled refresh, use only the owner-adopted contract in `resources/personal-rules.md` (see `GUIDE.md` for an optional example). Within that job, rewrite only the named sections from named sources; report all other findings without writing them. Without a contract and explicit authorization, nothing runs automatically.

Never store credentials, passwords, access tokens or recovery codes in the vault, even if supplied in source material. Redact secrets and minimize sensitive personal or third-party details.
