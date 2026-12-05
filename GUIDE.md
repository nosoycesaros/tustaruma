# Tustaruma framework guide

Tustaruma is a personal Markdown knowledge workspace. It can hold a learning plan, home project, career transition or creative practice. Professional projects fit the same structure without defining the whole vault.

## Architecture

| Layer | Where | Job |
|---|---|---|
| Rules | Root/scoped `AGENTS.md`, `.agents/defaults/AGENTS.md` | Integration entry points and maintained rules |
| Personal context | `resources/` | Identity, voice, preferences |
| Wiki | `wiki/` | Dated summaries, current facts, relationships |
| Working history | `MEMORY.md` files | Events, actions, decisions with context |
| Workstations | `workstations/` | Focused workflows and supporting resources |
| Portable skills | `.agents/skills/` | Canonical repeatable procedures |

The wiki compiles useful knowledge from local notes and optional authorized sources. It is not a live feed. Agents cannot know what happened outside accessible sources, and the structure does not guarantee reliable recall or instruction compliance.

```text
AGENTS.md                  Small integration entry point
CLAUDE.md                  Optional host entry point
MEMORY.md                  Cross-area working log
resources/                 Personal profile, voice, working preferences
wiki/
  SCHEMA.md                Conventions and metadata
  index.md                 Navigation
  log.md                   Approved change history
  role/                    Goals and responsibilities (personal or professional)
  areas/                   Ongoing commitments and interests
  projects/                Work with an outcome
  people/                  Relevant relationships, minimally recorded
  systems/                 Local and optional external sources of truth
  partners/ boards/ orgs/ tech/  Optional specialist sections
  1on1s/                   Optional conversations and agreed follow-ups
  _review/                 Unresolved questions
workstations/
  communications/          Drafting resources
  _archive/                Archived project folders, if explicitly moved
.agents/defaults/          Maintained common rules
.agents/skills/            Agent-neutral procedures
_setup/                    Optional adapter source and maintainer notes
```

## Start small

Use `START-HERE.md` to create a PRIVATE vault separate from the public template. Baseline-managed initialization uses the empty-destination command documented there and in `UPGRADE.md`. A manual copy is usable but does not record an update baseline.

Fill a short profile and one goal, then create one project page using the matching template. Remove irrelevant placeholder sections in your private copy. You do not need a manager, team, task tracker, account connector or workstation per interest. Add structure when it reduces repeated explanation.

Onboarding can run through `.agents/skills/second-brain-onboarding/SKILL.md` with any file-capable agent, or you can edit by hand. Optional writing samples should be redacted. Skip fields that are unnecessary or too sensitive.

## Facts, history and rules

A project needs `wiki/projects/<name>.md`. It does not automatically need a folder full of instructions.

- The wiki page holds its purpose, state, next steps, dates, sources and relevant relationships.
- A project `MEMORY.md` exists when a separate working history is useful, including solo experiments or recurring conversations.
- A project `AGENTS.md` exists only for real project-specific rules.
- Supporting artifacts belong in the nearest `resources/` folder.

A workstation groups repeated work such as writing or study. If one is useful, give it scoped rules and a working log, add its root routing row, and link its projects. Avoid duplicating facts across layers.

For paused or completed projects, first propose the lifecycle change. Update the wiki and index after approval. Keep the wiki page as history. Moving a project folder into `_archive/` needs separate explicit approval and link repair; pausing does not require moving or deleting files.

## Navigation and links

Find relevant pages through `wiki/index.md`; answer from the actual pages. Use path-qualified links such as `[[wiki/projects/language-study]]` in the private vault once the target exists. Connect related entities, but do not manufacture a person or technical page merely to produce links. Rules may link outward to facts; facts should not depend on instruction files as their source.

| Question | Useful context |
|---|---|
| What should I focus on? | `wiki/role/priorities.md` and relevant project pages |
| What is the next step on my move? | Its project page, then working history if needed |
| What did I decide last time? | Linked MEMORY log and sources |
| Draft a message to a mentor | Voice principles, audience style, relevant facts |
| Where is the reference material? | Systems-of-record map and source links |

## Freshness and provenance

`updated` is the edit date; `as_of` records actual verification of current state. Do not refresh dates without checking sources. Roughly 30 days can be a review cue, but some facts age faster or slower. If verification is unavailable, say “last known as of …”.

Local notes can be the source of truth. External references may be pointers, mirrors or derived summaries, as described in `.agents/defaults/AGENTS.md`. Source metadata is optional and should describe real access and real comparison dates, not a plan to connect later. Do not turn a local goal page into an external mirror by default.

Compare conflicting claims by source authority, scope and date. Preserve unresolved differences rather than silently accepting the newest timestamp. External task status belongs in the external system; the wiki can hold a dated summary and link. MEMORY records the decision or action context, not a second live task tracker.

## Approval and maintenance

The owner controls writes. An agent proposes file, section, exact text and source, then applies the approved scope. A specific edit request may already authorize that scope. A request to review or refresh does not grant a blanket write exception. New wiki pages require index entries, and approved maintenance batches get log entries.

| Need | Canonical skill |
|---|---|
| Navigate and answer | `second-brain-workspace` |
| Personalize | `second-brain-onboarding` |
| Create or close a project/workstation | `second-brain-scaffold` |
| Capture supplied notes | `meeting-notes-ingest` |
| Review freshness and consistency | `wiki-refresh` |
| Draft without sending | `draft-communication` |
| Propose durable session learnings | `session-audit` |

All live in `.agents/skills/<name>/SKILL.md`. Plugin files are thin optional adapters, not duplicate sources of truth. A host must be able to read the private vault to use them. The development builder rebuilds the ZIP from source, but actual host installation is untested.

Nothing runs automatically. `_setup/ROUTINES.md` provides prompts for owner-triggered reviews; scheduling is a separate host-specific choice requiring explicit authorization. Missing integrations do not block local workflows.

## Privacy and release boundaries

The public template contains placeholders and generic examples. The personalized vault contains private information and must not be used as release input. Review backups, git remotes, sharing permissions, agent access and sync destinations independently. `.gitignore` is not access control and does not erase history.

Do not put credentials in the vault. Limit health, financial, relationship and third-party details to what is needed and explicitly approved. Optional professional content may have additional confidentiality obligations.

Development target: `0.1.0-beta.1`, not a released beta. File ownership is explicit: user-owned context/history is seeded once, maintained procedures can update, and integration entry points use conflict guards. See `OWNERSHIP.md`. Licensed under MIT; see `LICENSE`. Read `UPGRADE.md` for safe updates and `_setup/MAINTAINERS.md` for public release preparation.
