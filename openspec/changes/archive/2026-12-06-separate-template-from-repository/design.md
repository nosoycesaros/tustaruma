# Design

## Context

See `proposal.md` for motivation. The checkout has no executable application, package manifest, builder, or test suite; `tools/` and `tests/` are empty. The README explicitly describes a Markdown template with manual setup. Root `AGENTS.md` currently routes development sessions into personal-vault defaults, profile context, and memory.

At initial discovery, the canonical seven vault skills were under `.agents/skills/`, and `_setup/plugin/` contained thin Claude adapters resolving procedures against a separately selected private vault. During implementation, a concurrent change relocated maintainer OpenSpec workflows from `.opencode/skills/` to root `.agents/skills/`. Preserve those maintainer files separately from the vault skills now under `template/.agents/skills/`.

The two existing durable specs carry explicit retirement/supersession notices. This change does not revive their executable updater, ownership manifest, release builder, or rollback machinery.

## Goals / Non-Goals

**Goals:**

- Make a directory boundary, rather than a repository-root exclusion list, define the copyable payload.
- Preserve existing paths inside a generated vault so skills and wiki links do not need a repository prefix.
- Give contributor sessions accurate instructions without weakening the instructions shipped with a private vault.
- Define the documentation contract for a future creation-only CLI without selecting its implementation stack.

**Non-Goals:**

- Implementing a CLI, package, installer, archive builder, updater, ownership manifest, or new automated test framework.
- Personalizing the public payload, migrating existing private vaults, registering skills with hosts, or installing plugins.
- Rewriting archived changes or the retired durable specifications.

## Decisions

### 1. Treat `template/` as the payload root

Use the following move/copy map:

| Existing source | Destination / treatment |
|---|---|
| `.agents/` | Move skills to `template/.agents/`; merge maintained defaults into `template/AGENTS.md.template` |
| `.obsidian/` | Move to `template/.obsidian/`; settings remain optional and no plugins are installed |
| `_setup/` | Move to `template/_setup/`, retaining optional adapter source |
| `resources/`, `wiki/`, `workstations/` | Move to corresponding directories under `template/`; rename scoped `AGENTS.md` to `AGENTS.md.template` |
| `MEMORY.md` | Move to `template/MEMORY.md` |
| Existing `AGENTS.md`, `CLAUDE.md` | Merge vault entry/defaults rules into `template/AGENTS.md.template`; store thin Claude pointer as `template/CLAUDE.md.template`; maintain separate contributor entries at root |
| Existing vault-facing `README.md`, `START-HERE.md`, `GUIDE.md` | Move to `template/`, then adjust setup wording for the new distribution boundary |
| `LICENSE` | Keep at root and copy unchanged to `template/LICENSE` |
| `.gitignore` | Keep repository-only; update application-noise patterns to cover the relocated `.obsidian/` |
| `.git/`, `openspec/`, root maintainer `.agents/skills/` | Keep outside the payload; preserve the concurrent maintainer-skill relocation |
| `tools/`, `tests/` | Leave alone; empty directories do not justify inventing a CLI structure |

Add a contributor-oriented root `README.md` and `docs/cli-roadmap.md`. There is no root `MEMORY.md` after the move: contributor history belongs in project changes or Git, not a copied personal memory.

Alternative: leave the current root as a vault and have future tooling maintain a copy allowlist. Rejected because every repository addition would create another accidental-distribution risk. A nested payload is easier to inspect and package later.

### 2. Bundle procedures, not host installations

Retain these exact skill directory names:

```text
template/.agents/skills/
  draft-communication/SKILL.md
  meeting-notes-ingest/SKILL.md
  second-brain-onboarding/SKILL.md
  second-brain-scaffold/SKILL.md
  second-brain-workspace/SKILL.md
  session-audit/SKILL.md
  wiki-refresh/SKILL.md
```

Move the existing vault skill contents without rewriting workflow semantics. Required references remain vault-relative. Do not copy root maintainer OpenSpec skills or create duplicate host-specific canonical skill trees. The optional adapters stay with the payload and continue delegating to the selected private vault.

Here, "bundle/package skills" means include the files and their local dependencies in the copyable payload. It does not mean create a ZIP, publish a package, automatically register skills, or promise host discovery support.

Alternative: move skills into repository tooling and have vaults reference them. Rejected because a vault must work after separation from the development checkout.

### 3. Separate contributor and vault instruction contexts

Repository-root `AGENTS.md` will be a concise contributor entry with these sections:

- **Repository purpose:** public source for a Markdown vault template; not the owner's private vault.
- **Layout:** `template/` is the payload, root `.agents/skills/` and `openspec/` are maintainer material, and `docs/cli-roadmap.md` describes future work.
- **Working boundaries:** preserve blank/user-owned seeds and vault privacy rules; do not personalize template files or treat their profile, memory, or onboarding state as contributor facts.
- **Template edits:** paths inside shipped instructions resolve from the future vault root. Read scoped files to understand the behavior being edited, not to adopt a fabricated personal identity.
- **Verification:** reference actual manual inventory, path, isolated-copy, and whitespace checks; do not advertise nonexistent application/test commands.
- **Status:** no CLI or updater currently exists. The future CLI is creation-only; updates remain manual.

Root `CLAUDE.md` continues pointing to adjacent root `AGENTS.md`. Vault common rules and routing have one canonical source, `template/AGENTS.md.template`, replacing the circular root-entry/defaults split. Keep personal preferences separate in `resources/personal-rules.md` and preserve all approval, privacy, context-routing, and scoped communications rules.

Store the vault Claude pointer as `template/CLAUDE.md.template` and scoped communications rules as `template/workstations/communications/AGENTS.md.template`. No active `AGENTS.md` or `CLAUDE.md` remains inside the source payload. Manual setup copies everything to a separate empty destination, then renames these three sources by removing `.template` only there. Do not keep duplicate copies or overwrite an existing target. In the resulting vault, `CLAUDE.md` points to adjacent `AGENTS.md`, and all rule references use installed vault-relative names.

Alternative: keep active nested instruction names and explain the context boundary only in prose, or have root instructions delegate into the payload. Rejected because automatic discovery can still load vault behavior during development. A separate defaults file also adds indirection and conflicting ownership cues without a distinct role.

### 4. Keep two documentation audiences

Root `README.md` explains the development layout and links to `template/START-HERE.md`, `template/GUIDE.md`, and the CLI roadmap. It says to copy the contents of `template/`, including dot-directories, into a separate empty private destination and perform the three destination-only instruction renames before agent use.

Inside the payload, keep paths such as `.agents/skills/...` and `wiki/SCHEMA.md`, never `template/wiki/...`. Adapt setup text to distinguish using a blank standalone vault copy from selecting the payload in a source checkout. Existing private vaults skip blank-vault copying entirely. No setup step requires a runtime or CLI.

Keep the root license as the repository license and an identical payload copy so existing vault-relative license links remain valid after separation. Do not ship repository ignore rules as a privacy feature; retain explicit warnings that ignore files are not access control.

### 5. Document a future CLI contract, not CLI functionality

`docs/cli-roadmap.md` will label the CLI as planned and define:

- Its initial operation creates a blank vault from a complete bundled copy of `template/`, including dot-directories, all seven canonical skills, optional adapter source, and the license.
- Creation materializes root/scoped `AGENTS.md.template` and root `CLAUDE.md.template` as their active `.md` destination names, without duplicate source copies or a defaults layer.
- It takes an explicit destination outside the source payload/development checkout; it does not infer a private destination from the caller's current directory.
- A nonexistent or genuinely empty directory is eligible. Any existing entry, including a hidden file, makes a destination nonempty; an existing file is ineligible. A symlink destination is not an implicit authorization to write elsewhere.
- It must refuse nonempty or incompatible destinations before writing and never merge or overwrite a personalized vault.
- Creation does not run onboarding, collect personal details, enable Obsidian plugins, register agent skills, connect accounts, or execute copied content.
- Updates, migrations, overwrite/force modes, and self-update are outside the first CLI's scope.
- Runtime, command spelling, source-package layout, distribution channel, and detailed failure-recovery behavior will be selected in a separate implementation proposal. Any example is explicitly conceptual, not a runnable instruction.

Keep these as roadmap acceptance criteria, not claims that this change adds executable behavior. No empty CLI package scaffold or dependency manifest is necessary now.

Alternative: implement creation immediately while moving files. Rejected because the requested current scope is repository/template organization and future-CLI planning.

## Risks / Trade-offs

- [Agents may discover nested vault instructions] -> Use non-active `.md.template` source names throughout the payload; explain the contributor/vault boundary at root and activate instruction names only in private copies.
- [Moves can break setup links] -> Audit Markdown links and required references from both repository and isolated-vault roots; distinguish intentional placeholder targets.
- [Hidden files can be missed during copying] -> Make dot-directory inclusion explicit and verify complete inventories in an isolated copy.
- [Bundled skills may lose their referenced rules or resources] -> Verify all seven names, required local targets, and adapter delegation against the copied payload.
- [Two license copies can drift] -> Require byte equality when checking payload completeness.
- [Old spec text could be mistaken for active updater behavior] -> Retain retirement notices and explicitly describe those specs as historical in contributor guidance.
- [No persistent automated suite is added] -> Document reproducible manual checks and their actual results; do not equate OpenSpec validation with payload/runtime verification.

## Migration Plan

1. Record the tracked blank-vault inventory and distinguish files that need documentation edits from seeds that should move unchanged. Recheck local modifications before moving anything.
2. Move only the known template files according to the map; preserve content and relative layout. Create the payload license copy.
3. Replace root contributor entry points and README; update payload setup documentation, repository ignore paths, and the repository-only CLI roadmap.
4. Verify move completeness, seed/skill preservation, both instruction contexts, links, license equality, and absence of maintainer material in the payload.
5. Copy the full payload, including hidden directories, into a fresh disposable directory under an approved temporary location. Verify byte parity, then perform the three destination-only renames and verify the mapped inventory and vault references without relying on parent repository files, personalization, or host installation.
6. Run `git diff --check` and validate this OpenSpec change. Review the diff for unexpected content changes and record which manual checks actually ran.

This affects only the public source checkout. Existing private vaults are unchanged and require no migration. If the reorganization must be undone, reverse only this change's reviewed moves and edits while preserving intervening user changes; do not use a destructive repository reset.

## Open Questions

- The future CLI's runtime, command name, packaging, and release mechanism remain deliberately deferred. They do not affect this change's directory boundary, documentation contracts, or implementation tasks.
