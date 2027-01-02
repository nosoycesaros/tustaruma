# Tustaruma

A personal, agent-neutral second brain built from Markdown files: your life, career, learning and projects, with optional professional workflows.

**Markdown personal-vault template.** Check the project's Releases page for actual release availability. No executable tooling, automated checks, CLI or installers are included in this vault. Licensed under MIT; see [LICENSE](LICENSE).

Use a text editor without an agent or account; Obsidian is optional. For guided help, use a host with access to the selected private files and their active instructions, plus permission for any writes. No plugin, connector, scheduler or employer-specific service is required. An optional Claude adapter is included as source, not as the core workflow.

## Start with a private vault

The downloaded template is public material. Your personalized vault is PRIVATE. Keep them in separate directories, and never submit your filled-in vault as a template contribution. `.gitignore` is not a privacy boundary: it does not make notes confidential, remove history or prevent sharing, synchronization or agent access.

Start with [START-HERE.md](START-HERE.md). If this is already a private vault, continue with personalization there.

Copy this blank vault directory's **contents**, including hidden directories such as `.agents/` and `.obsidian/`, into a separate empty private folder using your file manager. In a source checkout, select the dedicated payload directory, not the repository root, and follow [START-HERE.md](START-HERE.md) to rename the instruction sources in the destination. A versioned vault ZIP, when available, has one named folder whose contents can be copied directly; its instructions are already active and its manifest is release metadata. Do not double-nest the folder or confuse the vault ZIP with a repository source archive. If this is already your private vault, do not copy blank files over it.

The copy includes all seven canonical skills, maintained defaults, optional application settings, optional adapter source, and `LICENSE`. No runtime, dependencies, CLI or build step are needed. Application settings are optional to use; review them before enabling anything. Repository history and maintainer workflows are not part of this blank vault.

## What lives where

| Layer | Location | Purpose |
|---|---|---|
| Rules | Root/scoped `AGENTS.md` after setup | One canonical common-rules file, with scoped additions; `CLAUDE.md` only delegates |
| Personal rules | `resources/personal-rules.md` | Owner-specific preferences, seeded once and never replaced by upgrades |
| Personal context | `resources/` | Identity, voice and working preferences |
| Knowledge | `wiki/` | Dated facts, goals, relationships and project summaries |
| Drafts | [`drafts/README.md`](drafts/README.md) | Standard home for work in review, not evidence of current facts |
| Working history | `MEMORY.md` files | Decisions, notes and actions |
| Focused workflows | `workstations/` | Task-specific rules and references |
| Portable skills | `.agents/skills/` | Canonical procedures readable by any file-capable agent |

See [GUIDE.md](GUIDE.md) for architecture and [wiki/SCHEMA.md](wiki/SCHEMA.md) for page conventions.

## Everyday prompts

- “Use the onboarding skill in this verified private vault. Start with what would be useful to know about me and explain my options before saving.”
- “What is my next step on the home project? Show the source and its date.”
- “Capture these notes; propose the files and exact text before writing.”
- “Draft a message to a friend using my voice. Do not send it.”
- “Audit this session for anything worth keeping.”
- “Review stale project pages. Report first; do not change files.”

Agents normally propose exact changes for approval. In active onboarding, the installed root rules and skill may also allow explicit incremental capture in named existing resources, subject to owner and host rules; you can choose review-first or no capture. No profile, project or completion flag is needed for ordinary work. Agents do not monitor accounts, refresh pages or run on a schedule by default. External access is separately opt-in and limited to the requested task.

## Updates

Updates are manual. Back up your private vault, compare the incoming template with your files, and copy or merge only the maintained changes you choose. Compare incoming `AGENTS.md.template` and `CLAUDE.md.template` sources with their active `.md` destinations; the same mapping applies to scoped instructions. Never replace personal content with blank defaults or recreate optional pages you deleted. Merge customized instructions deliberately. There is no automated ownership enforcement or rollback.

## Privacy and optional integrations

Use local files first. Before allowing an agent or synchronization service access, review what data it can read, where it sends data, and its retention settings. Do not store credentials in notes. Minimize sensitive personal data and information about other people. Professional use is optional and must respect the applicable confidentiality rules.

The optional Claude adapter source in `_setup/plugin/` requires access to the private vault and its canonical `.agents/skills/` files. It is not self-contained. No packaged ZIP is supplied, and actual client installation has not been tested.
