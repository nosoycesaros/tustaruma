# Proposal

## Why

Some assistants can read GitHub files but cannot download a repository into their filesystem, blocking the current bootstrap procedure. Maintainer-selected releases with a single ready-to-extract ZIP let users download and attach a vault while allowing ordinary template iteration without publishing every change.

## What Changes

- Adding `releases/<version>.md` to `main` becomes the explicit release decision. Its filename supplies the version/tag and its contents supply the release notes; template edits and edits to existing release files do not publish.
- Use Bun-based maintainer tooling to package the complete template, including hidden files, with the three documented instruction renames applied in disposable staging.
- Publish `tustaruma-<version>.zip` containing one `tustaruma-<version>/` folder, the mapped payload and an internal verification manifest. One ZIP is sufficient for assistant setup; an external archive checksum is optional for users.
- Gate publication on inventory, byte-preservation, skill, license and extraction checks. Identify the full source commit and automatically create the selected version tag; beta versions become GitHub prereleases.
- Retain previous releases and make retries safe without overwriting published assets or updating published releases when old notes are edited.
- Update the bootstrap guide and setup documentation for the named folder and single-ZIP handoff, preserving destination and personalization approvals.
- Require `docs/releasing.md` to explain the maintainer process, versioned notes, local checks, publication, retries and verification.
- Keep packaging and CI outside the payload. This introduces distribution tooling, not the deferred creation CLI, an updater or host integration.

## Capabilities

### New Capabilities

- `vault-release`: Verified vault archive packaging and automatic publication from explicit versioned release notes.

### Modified Capabilities

- `template-distribution`: Support ready-to-extract release archives alongside source copying, document restricted-host archive handoff and distinguish available packaging from the still-unimplemented creation CLI.
- `repository-agent-context`: Permit instruction-name transformations in disposable release staging as well as private setup, while keeping active vault instructions out of the source payload.

## Impact

- Proposed additions: `.github/workflows/release-template.yml`, Bun/TypeScript packaging and verification scripts, focused tests and a versioned release-note convention under `releases/`.
- Documentation: new `docs/releasing.md`; updates to root `README.md`, `AGENTS.md`, `docs/create-vault-prompt.md`, `docs/cli-roadmap.md` and relevant payload setup/architecture guidance.
- GitHub Actions needs a read-only validation stage and a release stage with `contents: write`; publication uses the repository token, not a new account integration.
- No personal seeds are personalized; canonical skill behavior and optional adapter installation status remain unchanged.
- Bun is a maintainer/CI dependency, not an end-user requirement. No npm package or creation CLI is introduced.
- Public publication occurs only after implementation is separately requested, the workflow is enabled and a release-note file is added to `main`. This proposal itself publishes nothing.
