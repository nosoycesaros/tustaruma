# Tustaruma framework guide

Tustaruma is a personal Markdown knowledge workspace. It can hold a learning plan, home project, career transition or creative practice. Professional projects fit the same structure without defining the whole vault.

## Architecture

| Layer | Where | Job |
|---|---|---|
| Rules | Root/scoped `AGENTS.md` | Canonical maintained rules, context routing and scoped additions |
| Personal context | `resources/` | Identity, voice, preferences |
| Wiki | `wiki/` | Dated summaries, current facts, relationships |
| Drafts | [`drafts/README.md`](drafts/README.md) | Unsettled documents and their intended destinations |
| Working history | `MEMORY.md` files | Events, actions, decisions with context |
| Workstations | `workstations/` | Focused workflows and supporting resources |
| Portable skills | `.agents/skills/` | Canonical repeatable procedures |

The wiki compiles useful knowledge from local notes and optional authorized sources. It is not a live feed. Agents cannot know what happened outside accessible sources, and the structure does not guarantee reliable recall or instruction compliance.

```text
AGENTS.md                  Canonical maintained rules and context routing
CLAUDE.md                  Optional host pointer to AGENTS.md
MEMORY.md                  Cross-area working log
resources/                 Personal profile, voice, working preferences
wiki/
  SCHEMA.md                Conventions and metadata
  index.md                 Navigation
  log.md                   Approved change history
  role/                    Goals and responsibilities (personal or professional)
  areas/                   Ongoing commitments the owner is accountable for
  projects/                Work with an outcome
  people/                  Relevant relationships, minimally recorded
  systems/                 Local and optional external sources of truth
  partners/ boards/ orgs/ tech/  Optional specialist sections
  1on1s/                   Optional conversations and agreed follow-ups
  _review/                 Unresolved questions
drafts/                    Work in progress and its register
workstations/
  communications/          Drafting resources
  _archive/                Archived project folders, if explicitly moved
.agents/skills/            Agent-neutral procedures
_setup/                    Optional adapter source and upkeep prompts
```

## Start small

Use [START-HERE.md](START-HERE.md) to create a PRIVATE vault separate from the public template. From source, copy the blank payload contents into an empty folder, including hidden files, skills, optional adapter source and `LICENSE`; then rename the three inactive instruction sources only in the destination. Alternatively, a published versioned vault ZIP has one named folder with active instruction names already materialized in isolated release staging. Verify it and copy its contents directly, not the wrapper, into an empty destination. Its `.tustaruma-release.json` is reserved release metadata, not personal content. GitHub's generated repository source archives are not vault ZIPs. If this is already a private vault, skip blank-vault copying.

Setup and future updates are manual. No runtime, CLI or build step is required. Copied optional application settings and adapters are not automatically installed or enabled.

Start with what would be useful to know about you, or go straight to a local task. No saved profile or project page is needed for ordinary help. Share only relevant roles, interests, priorities, boundaries or preferences. Mentioning a project does not start planning or scaffolding. Add structure when it reduces repeated explanation.

Use `.agents/skills/tustaruma-onboarding/SKILL.md` with a host that can access the verified private vault and use its instructions, or edit Markdown by hand without an agent. The guided flow asks one focused question at a time by default and reuses relevant answers. You can skip, use generic defaults without saving them as facts, pause or switch to a task. Voice illustrations and writing samples are optional. Finish without filling a profile or tracking a project; recording completion requires separate permission and never gates ordinary work.

Profile and voice belong in `resources/me.md` and `resources/voice-principles.md`; recurring work and habits belong in `resources/ways-of-working.md`. For relevant projects, `wiki/systems/systems-of-record.md` maps authoritative locations and optional dated access results. Approve an enumerated set of minimal read checks using existing tools/access, or defer them. Onboarding never initiates authentication or installs/configures connections. Read consent is separate from saving results; neither successful access nor a local summary proves externally current status.

## Facts, history and rules

A project needs `wiki/projects/<name>.md`. It does not automatically need a folder full of instructions.

- The wiki page holds its purpose, state, next steps, dates, sources and relevant relationships.
- A project `MEMORY.md` exists when a separate working history is useful, including solo experiments or recurring conversations.
- A project `AGENTS.md` exists only for real project-specific rules.
- Supporting artifacts belong in the nearest `resources/` folder.

Keep one version of each vault rule, including owner-specific rules in `resources/personal-rules.md`. When a host config or prompt points to the vault rather than copying the rule, an owner edit carries across hosts without parallel wording drifting. If a copy is unavoidable, compare it with the vault before relying on it and propose reconciling differences rather than patching each copy separately.

A workstation groups repeated work such as writing or study. If one is useful, give it scoped rules and a working log, add its root routing row, and link its projects. Avoid duplicating facts across layers.

For paused or completed projects, first propose the lifecycle change. Update the wiki and index after approval. Keep the wiki page as history. Moving a project folder into `_archive/` needs separate explicit approval and link repair; pausing does not require moving or deleting files.

The drafts layer ships with every new vault. Use it to iterate on unsettled documents outside the wiki. A draft stays `in-review` until the owner confirms it has `landed` or is `dropped`. A landing is not permission to publish, update the wiki or move files. Follow [the register and lifecycle](drafts/README.md) for separate approvals and archival.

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

Local notes can be the source of truth. External references may be pointers, mirrors or derived summaries, as described in root `AGENTS.md`. Source metadata is optional and should describe real access and real comparison dates, not a plan to connect later. Do not turn a local goal page into an external mirror by default.

Compare conflicting claims by source authority, scope and date. Preserve unresolved differences rather than silently accepting the newest timestamp. External task status belongs in the external system; the wiki can hold a dated summary and link. MEMORY records the decision or action context, not a second live task tracker.

## Approval and maintenance

The owner controls writes. Normally an agent proposes file, section, exact text and source, then applies the approved scope. A specific edit request may already authorize that scope. In active onboarding only, the installed `AGENTS.md` and canonical onboarding skill can allow explicit scoped incremental capture for named existing resources; you can choose exact review or no capture instead. Stricter owner and host rules still apply. The exception does not apply to ordinary tasks, session audit or wiki changes. A request to review or refresh does not grant blanket write permission. New wiki pages require index entries, and approved maintenance batches get log entries.

| Need | Canonical skill |
|---|---|
| Navigate and answer | `tustaruma-workspace` |
| Personalize | `tustaruma-onboarding` |
| Create or close a project/workstation | `tustaruma-scaffold` |
| Capture supplied notes | `tustaruma-meeting-notes-ingest` |
| Review freshness and consistency | `tustaruma-wiki-refresh` |
| Draft without sending | `tustaruma-draft-communication` |
| Propose durable session learnings | `tustaruma-session-audit` |

All live in `.agents/skills/<name>/SKILL.md`. Plugin files are thin optional adapters, not duplicate sources of truth. A host must be able to read the private vault to use them. No packaged ZIP is supplied, and actual host installation is untested.

Nothing runs automatically. Ask for reviews when needed; scheduling is a separate host-specific choice requiring explicit authorization. Missing integrations do not block local workflows.

### Optional example: scheduled refresh contract

The default is **no scheduling**. If the owner asks for a scheduled refresh, offer the following example for them to adapt and adopt in `resources/personal-rules.md`. The contract does not create a schedule, grant source access or authorize a job. Scheduling and any external access require separate explicit authorization.

- **Write scope:** name the pages and sections the job may rewrite (for example, Current state and Open work on selected project pages), and the authorized sources it may use for each. Rewrite only those sections when supported by those sources.
- **Verification:** record the date actually checked for each updated claim in its allowed section or the report. If the source is missing, unavailable or conflicting, flag it; do not guess or advance verification dates.
- **Report only:** flag stale claims, broken links, off-taxonomy tags, duplicated statuses and all other findings outside the write scope. Do not change frontmatter, index, history, rules or other sections unless explicitly included in the applicable authorization and contract.

## Manually adopt renamed skills

Older copies used the names below. In an existing private vault, back up first, compare your customized procedures and adapters with the new sources, then manually reconcile directory names, frontmatter and references. Stop on collisions; do not overwrite personal content or copy blank resource seeds over filled-in files. This is a naming map, not an automatic migration or a second set of canonical procedures.

| Old skill name | Current skill name |
|---|---|
| `second-brain-workspace` | `tustaruma-workspace` |
| `second-brain-onboarding` | `tustaruma-onboarding` |
| `second-brain-scaffold` | `tustaruma-scaffold` |
| `meeting-notes-ingest` | `tustaruma-meeting-notes-ingest` |
| `wiki-refresh` | `tustaruma-wiki-refresh` |
| `draft-communication` | `tustaruma-draft-communication` |
| `session-audit` | `tustaruma-session-audit` |

The map applies to `.agents/skills/` and optional `_setup/plugin/skills/`. Update your saved prompts and optional command delegation as needed; optional command filenames such as `onboard.md` remain unchanged. No updater is supplied and no external private vault is modified by this source change.

## Privacy and release boundaries

The public template contains placeholders and generic examples. The personalized vault contains private information and must not be used as release input. Review backups, git remotes, sharing permissions, agent access and sync destinations independently. `.gitignore` is not access control and does not erase history.

Do not put credentials in the vault. Limit health, financial, relationship and third-party details to what is needed and explicitly approved. Optional professional content may have additional confidentiality obligations.

This is a Markdown template; check the project's Releases page for actual version availability. Ownership is a manual convention: preserve user-owned context/history, compare maintained procedures, and merge customized integration entries deliberately. Back up the private vault before updates; there is no automated enforcement or rollback. Licensed under MIT; see `LICENSE`.
