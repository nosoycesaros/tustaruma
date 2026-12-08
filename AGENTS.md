# Tustaruma contributor instructions

## Repository purpose

This is the public development source for Tustaruma, a Markdown personal-vault template. It is not the owner's private vault. Do not collect personal information into this checkout or run vault onboarding here.

## Layout and context

- `template/` is the complete blank-vault source, including hidden directories, canonical skills, optional adapter source, and its own license. Manual creation copies its contents and renames the instruction sources in the private destination as described in `template/START-HERE.md`.
- `template/AGENTS.md.template` is the single canonical source of maintained vault rules; `template/CLAUDE.md.template` delegates to the installed `AGENTS.md`. Scoped instructions also use `AGENTS.md.template`. These non-active source names avoid automatic instruction discovery during development. Read them when editing shipped behavior; do not adopt template profiles, memory, personal rules, or onboarding state as contributor context.
- Root `.agents/skills/` contains maintainer OpenSpec workflows, not distributable personal-vault skills. The separate `template/.agents/skills/` contains the seven vault workflows.
- `openspec/` contains project specifications and change artifacts. Read the relevant active change before implementing its tasks. The `workspace-ownership` and `local-upgrade-safety` specs are explicitly superseded/retired historical material, not current executable capabilities.
- Root `README.md` is contributor and distribution guidance; vault-facing setup and architecture live in `template/START-HERE.md` and `template/GUIDE.md`.
- [docs/cli-roadmap.md](docs/cli-roadmap.md) defines future creation-only CLI work.

## Editing boundaries

Keep the public template blank and generic. Preserve user-owned seeds, privacy and approval boundaries, canonical skill names, and the maintained-rules/personal-rules separation. Do not move, overwrite, or personalize any external private vault as part of repository work.

Paths inside shipped vault instructions, skills, and wiki links resolve from the vault root after copying. Do not prefix those internal references with the repository's payload directory. Keep maintainer files out of the payload and avoid duplicate canonical skill sources.

Follow the user's authorized scope. Do not send, publish, install, access accounts, or schedule tasks without separate task-specific authorization. Instructions describe intended agent behavior, not technical access enforcement.

## Verification

Follow the manual verification checklist in root `README.md`: check payload inventory, all seven skills and adapter references, both instruction contexts, links, license equality, and an isolated copy including hidden files. Run the maintainer packaging tests and local package checks described in `docs/releasing.md` when relevant. Run `git diff --check`; for an OpenSpec change, run `openspec validate <change-name> --strict` when the CLI is available.

Report the checks actually run and their limits. Packaging tests are not host/runtime tests; there is no application build. Do not invent commands or equate spec validation with payload/runtime testing.

## Current status

No executable CLI, installer, or updater is included. Creation and updates are manual. The future CLI is creation-only; do not restore retired upgrade tooling or introduce a CLI implementation without a separately scoped change.
