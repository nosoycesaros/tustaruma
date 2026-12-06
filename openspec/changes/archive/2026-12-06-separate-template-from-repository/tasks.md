# Tasks

## 1. Isolate the complete blank-vault payload

- [x] 1.1 Recheck `git status --short` and record the tracked vault-file inventory before moving anything; verify the inventory matches the move/copy map in `design.md` and distinguish any intervening user changes.
- [x] 1.2 Move `.agents/`, `.obsidian/`, `_setup/`, `resources/`, `wiki/`, `workstations/`, `MEMORY.md`, vault entry points, and vault-facing docs into `template/`; verify the resulting relative-path inventory matches the original payload and unchanged seeds retain their original bytes.
- [x] 1.3 Retain all seven canonical skills, their defaults/references, and the optional adapters in the payload; verify the seven skill names and `SKILL.md` files, unchanged workflow content, and private-vault-relative adapter delegation, with no maintainer OpenSpec skills included.
- [x] 1.4 Keep root `LICENSE` and copy it to `template/LICENSE`; verify the copies are byte-identical and the payload's license references resolve.
- [x] 1.5 Update `template/README.md`, `template/START-HERE.md`, and `template/GUIDE.md` for the standalone payload and source-checkout distinction; verify manual setup includes hidden files, existing private vaults skip blank copying, internal references remain vault-relative, and no CLI or installation requirement is introduced.
- [x] 1.6 Adjust repository `.gitignore` application-noise paths for the moved `.obsidian/`; verify representative nested workspace/plugin paths are ignored while all intended blank settings and skill files remain visible to Git.

## 2. Establish contributor and vault instruction contexts

- [x] 2.1 Replace root `AGENTS.md` with the contributor sections defined in `design.md`; verify it describes the public development checkout, routes to real project material, and does not direct contributor sessions to template profiles, personal rules, memory, or onboarding.
- [x] 2.2 Consolidate the vault entry/defaults rules into `template/AGENTS.md.template`; store the thin Claude pointer and scoped communications rules as `.md.template` sources. Verify no active vault instruction names or separate defaults file remain, the installed Claude pointer routes to adjacent `AGENTS.md`, and personal-rule routing and existing permission boundaries are preserved.
- [x] 2.3 Write contributor-oriented root `README.md` with the development layout, links to payload setup/guide, and actual manual verification guidance; verify every local documentation target exists and creation instructions select only the contents of `template/`.
- [x] 2.4 Review both instruction contexts as separate entry points; verify contributor instructions describe CLI/updater availability accurately and explain that nested vault instructions describe shipped behavior rather than contributor identity.
- [x] 2.5 Document the three destination-only instruction renames in setup, architecture, contributor verification, and the future CLI contract; verify an isolated full copy before and after the renames, including unchanged bytes, installed references, and no duplicate instruction sources.

## 3. Capture the future creation-only CLI boundary

- [x] 3.1 Add repository-only `docs/cli-roadmap.md` with the planned contract from `design.md`; verify it specifies the complete bundled template, all seven skills, hidden files, explicit separate new/empty destinations, and refusal of nonempty destinations without overwrite.
- [x] 3.2 Link the roadmap from root `README.md` and contributor instructions; verify it is absent from the payload and explicitly defers implementation, runtime, command spelling, packaging, and release to a later change.
- [x] 3.3 Review the roadmap against the confirmed creation-only scope; verify it excludes updates, merges, migrations, force-overwrite modes, automatic personalization, account access, host registration, and plugin installation, and adds no executable tooling or package scaffold.

## 4. Verify the integrated repository and isolated vault

- [x] 4.1 Copy the full payload, including hidden directories, into a fresh disposable directory under an approved temporary location; verify byte-for-byte inventory parity, all seven canonical skills, required bundled references, adapter routing, license presence, and no dependency on parent repository files.
- [x] 4.2 Audit Markdown links and required instruction/skill references from both repository and isolated-vault roots; verify real targets resolve, intentional placeholders are reported separately, and no repository `template/` prefix leaks into vault-internal references.
- [x] 4.3 Review the complete diff and payload inventory; verify no private data, maintainer workflows, Git history, unexpected seed changes, CLI implementation, or modifications to retired/archived specifications are included.
- [x] 4.4 Run `git diff --check` and `openspec validate separate-template-from-repository --strict`; record actual results and isolated-copy/manual-check coverage in the implementation handoff, distinguishing them from automated runtime tests that do not exist.

## Verification results

- Isolated full copy: all 59 payload files matched source bytes, including hidden directories. All three destination-only instruction renames preserved the mapped inventory and bytes, with no duplicate instruction sources or separate defaults file.
- Bundle/reference checks: all seven canonical skills, seven optional skill adapters, required local rules/resources, and license were present. Repository docs and the installed copy passed checks for 32 Markdown links, 13 real wikilinks, and 154 concrete vault references. Six intentional example/placeholder links were reported separately.
- Preservation review: 52 original seed, skill, adapter, and application-setting files retained their pre-move hashes. Five maintained rule sections matched the former defaults verbatim. License copies matched; no maintainer workflows, history, executable CLI, or private-vault content was added to the payload.
- Both source and installed instruction contexts were checked; the source has no active vault `AGENTS.md` or `CLAUDE.md` filenames. Retired durable specs and archived changes were not modified.
- Concurrent maintainer OpenSpec skill relocation to root `.agents/skills/` and `skillsScope: project` configuration were preserved. Current contributor links and planning references reflect that location.
- `git diff --check` and `openspec validate separate-template-from-repository --strict` passed. A separate whitespace review covered the untracked files that Git's diff check does not inspect.
- These were manual/document checks and one-off local verification scripts, not a persistent automated runtime suite. No CLI, host/plugin installation, or published package was tested, and no existing private vault was changed.
