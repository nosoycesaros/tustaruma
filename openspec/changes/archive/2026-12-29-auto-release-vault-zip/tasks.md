# Tasks

## 1. Release marker contract and maintainer guide

- [x] 1.1 Implement versioned release-marker detection from the complete push before/after range and version/body validation; verify tests cover one new marker, ordinary template edits, historical edits/deletions/renames, fail-closed combined marker removals and additions, invalid versions, empty notes, multiple markers, missing history and multi-commit pushes.
- [x] 1.2 Create `docs/releasing.md` with the full maintainer process and example `releases/v0.1.0-beta.1.md` content, and link it from the root README; verify examples match the detector and clearly say that only adding a marker to `main` publishes, without creating an actual release marker during implementation.

## 2. Bun-based packaging and independent verification

- [x] 2.1 Add maintainer-only Bun/TypeScript scripts, tests and minimal private package configuration; pin a stable runtime, verify native ZIP support against the contract or use a pinned dependency/lockfile, and run tests showing no end-user runtime is needed.
- [x] 2.2 Implement tracked source inventory, clean-payload checks, fresh staging and the exact three instruction renames; verify fixtures reject unsupported file types, unsafe paths, rename/output/manifest collisions and missing tracked files while preserving all source bytes and filenames.
- [x] 2.3 Build `tustaruma-<version>.zip` with its single named folder, complete transformed payload and `.tustaruma-release.json`; verify tests include hidden files, exclude maintainer material, check manifest records/source/version and confirm that the manifest excludes itself.
- [x] 2.4 Generate external `SHA256SUMS` and normalize archive metadata; verify optional checksum correctness and reproducibility tests under the pinned toolchain without adding changing timestamps or CI run IDs.
- [x] 2.5 Implement independent member inspection/extraction, mapped byte comparison, seven-skill/frontmatter checks, explicit bundled dependency checks, instruction routing and license equality; verify failures for added/omitted/altered files, unsafe or duplicate paths, incorrect wrapper folders, symlinks and broken required references without rejecting intentional placeholders.
- [x] 2.6 Add actual local packaging/test commands to `docs/releasing.md` and update contributor verification guidance in `README.md` and `AGENTS.md`; verify commands from an unrelated working directory and distinguish packaging tests from host/runtime testing.

## 3. Release workflow and conflict-safe publication

- [x] 3.1 Add read-only PR validation and trusted-origin `main` push detection/build at the exact source SHA; verify workflow/event checks show template edits alone, existing-note edits, PRs and tag pushes cannot publish.
- [x] 3.2 Implement automatic `<version>` tagging, marker-body release notes plus provenance, version-named ZIP/checksum assets and prerelease/stable classification; verify mocked publication tests assert exact target SHA, notes, filenames and no manual-tag prerequisite.
- [x] 3.3 Implement draft-first upload verification, matching-draft completion and matching-published no-op behavior; verify tests cover partial failures, retries, version/tag/byte conflicts and previous-release preservation without overwrite/delete calls.
- [x] 3.4 Separate build/publication permissions, pin Actions and configure version-scoped concurrency without cancellation; verify trusted-event guards, read-only PR permissions and independent handling of overlapping versions.
- [x] 3.5 Complete `docs/releasing.md` with repository permission prerequisites, transient retries, tooling-fix/new-version recovery, conflict handling and disable-workflow rollback; verify it explains why rerunning old code does not pick up fixes and does not promise an unobserved public release.

## 4. Single-ZIP setup and release selection

- [x] 4.1 Update `docs/create-vault-prompt.md` to honor an explicit version or select the highest supported published SemVer including beta, resolve once and accept direct download or one uploaded ZIP; verify walkthroughs cover beta-only releases, unavailable requested versions, unreleased main changes, no release yet and separated browser/terminal access.
- [x] 4.2 Document and test/walk through named-folder/internal-manifest verification, absent optional checksums, malformed metadata, corruption and unsafe paths; verify one valid ZIP is sufficient and consistency checks are not misrepresented as publisher authentication.
- [x] 4.3 Preserve new/empty destination checks, scoped approval, direct contents copy without double nesting, already-active filenames and private-context onboarding; verify walkthroughs reject nonempty destinations and do not infer personalization or completion consent.
- [x] 4.4 Update relevant payload setup/architecture docs and `docs/cli-roadmap.md`; verify links and wording distinguish source copying, versioned vault archives, reserved release metadata, inactive source instructions, staging-only renames and uninstalled adapter source without claiming a creation CLI.

## 5. Integrated pre-publication verification

- [x] 5.1 Run the new Bun tests and package a test version from a clean disposable checkout without publishing; independently extract/verify the ZIP outside the repository and confirm unchanged source inventories and seed bytes.
- [x] 5.2 Run the repository manual verification checklist, `git diff --check` and `openspec validate auto-release-vault-zip --strict`; record actual results separately from unperformed GitHub publication and host testing.

## Workflow follow-up

- Merge/enable the workflow only with separate authorization; ordinary template changes do not publish. Adding a real versioned release marker to `main` is the separately authorized publication step.
- Observe the first marked release, verify public downloads without an account, and check that one uploaded ZIP is sufficient. Compare downloaded assets to the source commit and report untested host limitations.
- Review implementation against this change and archive it when ready.
