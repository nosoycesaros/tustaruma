# Proposal

## Why

The public repository currently presents itself to agents as a personal vault and mixes copyable vault files with maintainer workflows. A dedicated template payload will separate those roles, preserve the complete portable skill set, and provide a clear input boundary for a future creation-only CLI.

## What Changes

- **BREAKING**: Move the blank vault into `template/`; manual creation copies that directory's contents, including hidden directories, then renames instruction sources in the private destination rather than selecting files from the repository root.
- Include all seven canonical personal-vault skills under `template/.agents/skills/`, their maintained defaults, and the optional Claude adapters under `template/_setup/plugin/`. Maintainer OpenSpec skills remain outside the payload.
- Preserve the generated vault's current root layout, internal links, personal-rule separation, approval boundaries, and manual update workflow.
- Replace repository-root `AGENTS.md` with contributor instructions. Consolidate the vault entry point and maintained defaults into one canonical `template/AGENTS.md.template`; store the thin Claude pointer as `template/CLAUDE.md.template` and scoped instructions as `AGENTS.md.template`. Only private copies use active instruction names, with each Claude entry point routed to its corresponding AGENTS file.
- Distinguish contributor documentation from self-contained vault documentation, and retain the MIT license in both repository and copyable payload.
- Add a repository-only CLI roadmap defining future creation from the bundled template into a separate new or empty destination. CLI implementation, updates, migrations, packaging, and release are not part of this change.

## Capabilities

### New Capabilities

- `template-distribution`: A complete, independently copyable blank vault containing portable skills and optional adapters, with an explicit future creation-only CLI contract.
- `repository-agent-context`: Separate contributor and vault instruction entry points that resolve paths in the correct context and report tooling availability honestly.

### Modified Capabilities

None. `workspace-ownership` is marked superseded and `local-upgrade-safety` is marked retired; their historical automated upgrade requirements remain untouched and are not reinstated.

## Impact

- Relocates current vault files: `.agents/`, `.obsidian/`, `_setup/`, `resources/`, `wiki/`, `workstations/`, `MEMORY.md`, vault entry points, and vault-facing documentation.
- Changes repository-root navigation and agent instructions; adds `docs/cli-roadmap.md` and copies `LICENSE` into the payload.
- Keeps `.git/`, root maintainer `.agents/skills/`, `openspec/`, repository-only docs, and any future implementation tooling outside the template. The concurrent relocation of maintainer workflows from `.opencode/skills/` is preserved, not reimplemented by this change.
- Requires path, skill-inventory, instruction-routing, and isolated-copy verification. Introduces no runtime dependency, executable CLI, installer, archive build, or automatic skill/plugin installation.
- Does not relocate, personalize, or update any existing private vault.
