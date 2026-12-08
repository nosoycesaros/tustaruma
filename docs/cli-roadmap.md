# Future CLI: creation only

**Status: planned, not implemented or released.** This document defines the first CLI's scope for a later implementation change. There is no runnable creation command, installer, published package, or application build today. Use the manual setup in the [repository README](../README.md) and [vault setup guide](../template/START-HERE.md).

Source copying and, when published, versioned vault ZIP extraction are separate manual creation methods. Maintainer packaging scripts and release automation are not a creation CLI, installer, updater or published CLI package. Vault ZIPs include reserved release metadata and already-active instructions; source files keep inactive names and are renamed only in private destinations or isolated release staging.

## Outcome and payload boundary

The initial CLI will create a new blank private vault from a complete **bundled copy of the `template/` payload**. It will not scan the caller's working directory, copy the repository root, or use a personalized vault as release input.

The result must have the payload's existing relative layout directly at the destination root, including:

- `AGENTS.md`, `CLAUDE.md`, `MEMORY.md`, vault documentation, and `LICENSE`.
- Maintained rules in root `AGENTS.md` and all seven canonical skills under `.agents/skills/`: `tustaruma-draft-communication`, `tustaruma-meeting-notes-ingest`, `tustaruma-onboarding`, `tustaruma-scaffold`, `tustaruma-workspace`, `tustaruma-session-audit`, and `tustaruma-wiki-refresh`.
- `resources/`, `wiki/`, and `workstations/`, with blank seeds and vault-relative references preserved.
- Hidden files/directories, including `.agents/` and optional `.obsidian/` settings.
- Optional Claude adapter source under `_setup/plugin/`, still delegating to the selected private vault's canonical skills.

Root maintainer `.agents/skills/` workflows, `openspec/`, repository-only docs, Git history, and implementation tooling must not enter the created vault. Only the seven vault workflows in `template/.agents/skills/` are bundled. Creation must work independently of the caller's current working directory and without access to the development checkout.

The bundled source stores root and scoped instructions as `AGENTS.md.template` and the Claude pointer as `CLAUDE.md.template` to avoid loading vault instructions during repository development. Creation must materialize them as `AGENTS.md` and `CLAUDE.md` at the corresponding destination paths, without retaining duplicate `.template` copies or introducing a separate defaults file. This is a filename transformation, not execution of copied content; manual setup performs these same renames today.

## Destination contract

1. The user explicitly chooses a destination outside the source payload/development checkout; the CLI must not infer the destination from the current directory.
2. The destination must be nonexistent or a genuinely empty directory. Any existing entry, including a hidden file, makes a directory nonempty. An existing file or another incompatible path is ineligible.
3. Before writing, the CLI must refuse a nonempty or incompatible destination with an actionable explanation, leaving existing content unchanged. There is no merge, overwrite, or force-overwrite mode.
4. A symlink destination must not be treated as implicit authorization to write elsewhere. Detailed ancestor/path validation and interrupted-creation recovery will be specified before implementation, not advertised as already implemented.

## No side effects beyond blank creation

Copying the payload must not execute copied content, launch onboarding, collect personal details, enable Obsidian plugins, register skills with an agent host, install plugins, access accounts, connect services, or schedule tasks. Skill and adapter files are bundled source, not a promise of host discovery or validated installation.

After creation, the user can read the copied `START-HERE.md` and separately choose whether to personalize the private vault, use an agent, or enable optional integrations.

## Explicitly out of scope

- Updates or upgrades to existing vaults.
- Merging, migration of legacy layouts, ownership-baseline tracking, or restoring the retired updater.
- Overwrite/force modes, automatic personalization, automatic host registration, or plugin installation.
- Account access, connector setup, background monitoring, or scheduled work.
- Self-update or publication/release automation.

Existing private-vault updates remain manual and require private backups and deliberate comparison. Creation-only tooling is not permission to modify a personalized vault.

## Deferred implementation decisions

A separate proposal will choose the CLI language/runtime, command spelling, source-package layout, distribution channel, package format, and release process. It must also settle path/symlink safety, interrupted-copy recovery, and executable acceptance tests before implementation. Maintainer packaging configuration does not constitute a CLI package or installer.

That future change must verify complete payload parity under the documented instruction-filename mapping (including hidden files, all seven skills, adapters, and license), execution from an unrelated working directory without the source checkout, and unchanged sentinels in refused destinations. These are future acceptance criteria, not runtime test results for the current Markdown project.
