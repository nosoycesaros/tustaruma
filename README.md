# Tustaruma

A personal, agent-neutral second brain built from Markdown files: life, career, learning, and projects, with optional professional workflows.

**Public development repository, not a private vault.** The copyable blank vault lives in [`template/`](template/). Check Releases for actual availability. Maintainer packaging tests are not host/runtime tests; there is no creation CLI, installer, updater or application build. Licensed under [MIT](LICENSE).

## Create a private vault

**Guided setup.** Use an agent host that can access the selected local folder with your permission. Guided creation needs to inspect, copy and verify files, including hidden files; from a ZIP it also needs to inspect and extract the archive and check hashes. Personalization needs the private vault's active instructions and permission for any writes. Cowork, Claude Code and Codex are examples to evaluate for those capabilities in your setup, not tested compatibility or automatic skill-discovery claims.

**Manual setup.** If the host cannot access local files, or you prefer not to use an agent, use the manual steps below. A file manager and text editor are enough; no account, Obsidian, integration, installer or CLI is needed.

For guided setup, give your agent this prompt:

> Read https://raw.githubusercontent.com/nosoycesaros/tustaruma/refs/heads/main/docs/create-vault-prompt.md and help me configure my first Tustaruma vault.

The agent will establish the destination and obtain approval before copying the blank template. Optional personalization follows the installed private vault's rules and requires separate consent for writes.

Alternatively, create the vault manually:

1. Choose a separate empty private directory outside this checkout.
2. Copy the **contents of `template/`**, including hidden directories such as `.agents/` and `.obsidian/`, into that destination. Do not copy the repository root or nest the payload in an extra `template/` directory.
3. Before opening the destination with an agent, follow the copied `START-HERE.md` to rename the root and scoped `AGENTS.md.template` files to `AGENTS.md`, and root `CLAUDE.md.template` to `CLAUDE.md`, in that destination only. See the [setup guide](template/START-HERE.md) and [vault architecture](template/GUIDE.md) here before copying if useful.

The complete payload includes all seven canonical vault skills, maintained defaults, optional Obsidian settings, optional Claude adapter source, and its own license. A text editor is enough; no runtime, dependencies, plugin, account, CLI, or build step is required. Copying optional integrations does not install or enable them.

Do not personalize the public template or copy blank files over an existing private vault. Keep private notes and backups separate from this source, and never submit a filled-in vault as a contribution. `.gitignore` is not confidentiality or access control and does not erase shared history.

## Repository layout

| Location | Role |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Contributor instructions; no root `CLAUDE.md` is required for development |
| [`template/`](template/) | Complete blank-vault source; instruction sources use `.md.template` until copied |
| [`template/AGENTS.md.template`](template/AGENTS.md.template), [`template/CLAUDE.md.template`](template/CLAUDE.md.template) | Canonical vault rules and thin Claude pointer; not contributor instructions |
| [`template/.agents/skills/`](template/.agents/skills/) | Seven canonical personal-vault workflows |
| [`template/_setup/plugin/`](template/_setup/plugin/) | Optional Claude adapter source; installation is untested |
| [`.agents/skills/`](.agents/skills/) | Maintainer OpenSpec workflows, separate from the vault skill bundle |
| [`openspec/`](openspec/) | Maintainer specifications and change artifacts |
| [`docs/cli-roadmap.md`](docs/cli-roadmap.md) | Future creation-only CLI contract; no implementation |
| [`docs/releasing.md`](docs/releasing.md) | Maintainer archive and release process |
| [`LICENSE`](LICENSE) | Repository license; identical copy included in the payload |

The vault layout, prompts, knowledge schema, and approval boundaries are documented in its own [README](template/README.md), [guide](template/GUIDE.md), and [schema](template/wiki/SCHEMA.md). Paths inside those files are vault-relative, not repository-relative.

## Contributing

Read [AGENTS.md](AGENTS.md) and the relevant OpenSpec change first. Keep template seeds blank and generic; preserve the vault's privacy, approval, personal-rule, and optional-integration boundaries. Template instruction files describe the behavior being shipped, not a contributor's identity or onboarding state.

### Manual verification checklist

Maintainer packaging tests supplement, but do not replace, manual payload and host checks. For template changes:

1. Compare the payload inventory and unchanged seed bytes against the pre-change inventory. Keep `.git/`, root maintainer `.agents/skills/`, `openspec/`, repository-only docs, and implementation tooling outside the payload. Only the seven personal-vault workflows belong in `template/.agents/skills/`.
2. Confirm `.agents/skills/` in the payload contains `SKILL.md` for `tustaruma-draft-communication`, `tustaruma-meeting-notes-ingest`, `tustaruma-onboarding`, `tustaruma-scaffold`, `tustaruma-workspace`, `tustaruma-session-audit`, and `tustaruma-wiki-refresh`. Check matching directory/frontmatter names, their bundled rules/resources and each optional adapter's private-vault-relative delegation.
3. Check repository-root `AGENTS.md` provides contributor context; no root `CLAUDE.md` is required for development. Confirm no active `AGENTS.md` or `CLAUDE.md` remains anywhere in `template/`: its canonical root rules, thin Claude pointer, and scoped communications rules use `.md.template`. After destination renames, the vault's `CLAUDE.md` must route to its adjacent `AGENTS.md`, which contains maintained rules and reads personal rules without a second defaults file.
4. Follow local Markdown links and required instruction/skill references from their appropriate roots. Distinguish intentional template placeholders and future pages from broken existing targets.
5. Copy the entire payload, including hidden directories, into a fresh disposable directory outside the checkout. First compare relative file inventories and bytes; then perform the three destination-only renames in `START-HERE.md` and verify the mapped inventory and unchanged bytes. Inspect its entry points and skill references without relying on parent repository files. Do not personalize it or install integrations.
6. Confirm the repository and payload licenses are identical, then check whitespace:

   ```sh
   cmp LICENSE template/LICENSE
   git diff --check
   ```

   Git's diff check does not inspect untracked files; review new files separately as well.

7. When working on an OpenSpec change and the OpenSpec CLI is available, run `openspec validate <change-name> --strict` with the actual change name. Spec validation is not runtime or host-installation testing.

Run `bun test` and the local package checks in [docs/releasing.md](docs/releasing.md) where applicable. These check packaging behavior, not agent-host behavior or client installation. Report actual checks and limitations.

## Creation and updates

Creation is manual today. A future CLI is planned for **creation only**, using the complete bundled template in a separate new or empty destination; it is not implemented or released. See the [CLI roadmap](docs/cli-roadmap.md) for the contract and deferred implementation decisions.

Existing private-vault updates remain manual: back up the vault, compare maintained changes, and merge only what you choose. Never overwrite personal content with blank seeds or silently recreate removed optional pages. The existing `workspace-ownership` and `local-upgrade-safety` specifications have explicit superseded/retired notices and do not describe available updater tooling.
