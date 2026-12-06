# Tustaruma

A personal, agent-neutral second brain built from Markdown files: your life, career, learning and projects, with optional professional workflows.

**Development foundation, not a released beta.** The reserved target version is `0.1.0-beta.1`. The local updater is experimental; standalone CLI/installers are planned, not shipped. Licensed under MIT; see [LICENSE](LICENSE).

Use a text editor, an optional Obsidian vault, or any agent that can read and write local files. No plugin, account, connector, scheduler or employer-specific service is required. An optional Claude adapter is included as source, not as the core workflow.

## Start with a private vault

The downloaded template is public material. Your personalized vault is PRIVATE. Keep them in separate directories, and never submit your filled-in vault as a template contribution. `.gitignore` is not a privacy boundary: it does not make notes confidential, remove history or prevent sharing, synchronization or agent access.

Start with [START-HERE.md](START-HERE.md). If this is already an initialized private vault, continue with personalization there; do not run initialization again.

From a separate blank **source checkout**, prepare and validate a disposable development trial:

```sh
python3 tools/release.py build
python3 tools/release.py check --artifact
```

Then initialize a separate empty vault with a recorded ownership baseline:

```sh
python3 tools/template.py init --vault /path/to/private-vault --source /path/to/template
```

Python 3.10+ and its standard library are sufficient; no dependencies are required. The destination must be an EMPTY vault directory. `--source` is a trusted local downloaded/extracted release directory, not a URL. Review its instructions and code before running it.

## What lives where

| Layer | Location | Purpose |
|---|---|---|
| Rules | `AGENTS.md` → `.agents/defaults/AGENTS.md` | Small integration entry point and maintained defaults |
| Personal rules | `resources/personal-rules.md` | Owner-specific preferences, seeded once and never replaced by upgrades |
| Personal context | `resources/` | Identity, voice and working preferences |
| Knowledge | `wiki/` | Dated facts, goals, relationships and project summaries |
| Working history | `MEMORY.md` files | Decisions, notes and actions |
| Focused workflows | `workstations/` | Task-specific rules and references |
| Portable skills | `.agents/skills/` | Canonical procedures readable by any file-capable agent |

See [GUIDE.md](GUIDE.md) for architecture and [wiki/SCHEMA.md](wiki/SCHEMA.md) for page conventions.

## Everyday prompts

- “Help me set up this private vault using the onboarding skill.”
- “What is my next step on the home project? Show the source and its date.”
- “Capture these notes; propose the files and exact text before writing.”
- “Draft a message to a friend using my voice. Do not send it.”
- “Audit this session for anything worth keeping.”
- “Review stale project pages. Report first; do not change files.”

Agents propose changes for approval. They do not monitor accounts, refresh pages or run on a schedule by default. Local notes and pasted material are sufficient; external access is opt-in and limited to the requested task.

## Updates

Read [UPGRADE.md](UPGRADE.md) before upgrading. Preview, then apply from a trusted release:

```sh
python3 tools/template.py check --vault /path/to/private-vault --source /path/to/template
python3 tools/template.py apply --vault /path/to/private-vault --source /path/to/template
```

`init` seeds an empty vault and records a schema-2 baseline with explicit ownership. `check` previews changes. `apply` never writes user-owned files, guards template/integration updates with conflict checks, blocks the entire apply on unresolved conflicts, and never deletes files removed upstream. Read [OWNERSHIP.md](OWNERSHIP.md) before customizing maintained files. Back up your private vault first. A manually copied vault has no recorded baseline; do not run `init` over it or assume it can be safely upgraded.

## Privacy and optional integrations

Use local files first. Before allowing an agent or synchronization service access, review what data it can read, where it sends data, and its retention settings. Do not store credentials in notes. Minimize sensitive personal data and information about other people. Professional use is optional and must respect the applicable confidentiality rules.

The optional Claude adapter in `_setup/plugin/` requires access to the private vault and its canonical `.agents/skills/` files. It is not self-contained. The development builder rebuilds the adapter ZIP from source, but actual client installation has not been tested; it is not advertised as a supported beta adapter.
