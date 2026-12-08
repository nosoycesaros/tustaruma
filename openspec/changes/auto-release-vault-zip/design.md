# Design

## Context

See `proposal.md` for motivation. The repository currently has no release workflow or packaging suite. `template/` is the canonical blank vault; its three inactive instruction sources must become active filenames in copies. The bootstrap guide currently requires a complete repository snapshot.

This revision replaces the earlier per-template-push proposal with an explicit release process. The maintainer selects a version and commits its notes; the workflow handles tagging, packaging and publication. Existing destination-only instruction wording is reconciled through the `repository-agent-context` delta.

## Goals / Non-Goals

**Goals:**
- Allow normal iteration without publishing until the maintainer marks a release.
- Produce a versioned, one-file download usable without an end-user runtime.
- Share Bun-based packaging and verification between local checks and CI.
- Preserve source provenance, safe retries and private-vault approval boundaries.

**Non-Goals:**
- Automatic version calculation, Conventional Commit enforcement, bot release PRs or npm publication.
- Per-template-commit releases, moving preview assets, automatic updates or private-vault creation from CI.
- Independent publisher authentication, plugin installation or host-compatibility certification.
- Arbitrary-ref recovery publication or rewriting existing releases.

## Decisions

### 1. A newly added release-note file is the publication signal

Use `releases/<version>.md`, for example `releases/v0.1.0-beta.1.md`. The filename is the only version source; the nonempty Markdown body is the authored release text. Versions are `v`-prefixed SemVer without build metadata. Runtime/tooling versions in a maintainer package manifest are not the vault release version.

On `main` pushes, inspect the complete before/after Git change set for newly added release markers, preserving rename detection. Do not merely scan for every untagged existing file or trigger on any changelog edit. Zero new markers means no publication; more than one, an invalid filename or an empty file fails validation. Edits/deletions/renames of existing notes do not update a published release. A new marker can accompany template/tooling edits or be the only changed file.

Git infers renames from similarity rather than recording them, so a rewritten rename can be indistinguishable from a deletion and a new file. Fail closed if a push both adds a marker and removes or renames an existing marker, including detected renames; perform those operations in separate pushes. This deliberately rejects some genuine additions instead of accidentally publishing a rewritten historical note.

Build the final pushed commit, not a later branch tip. A marker included in a multi-commit push releases the final state; document this so the maintainer does not expect an earlier intermediate snapshot. Require normal non-force-pushed release history and fail clearly if the before/after range cannot be established.

Alternative: cumulative `CHANGELOG.md` parsing. Rejected because versioned files give an explicit, easily reviewed signal without confusing historical typo fixes with new releases.

### 2. Read-only validation and narrowly scoped publication

Add `.github/workflows/release-template.yml` with read-only PR validation covering release files, payload and maintainer tooling. Main push runs perform detection before deciding to publish; correctness must not depend solely on GitHub path-filter limits. Tag pushes and PR events never publish.

Separate build/verify from a `contents: write` publication job guarded for the origin repository's trusted `main` push. Pin external Actions to full SHAs, pin Bun's stable version, disable unnecessary persisted checkout credentials and transfer only verified artifacts between jobs. Do not use `pull_request_target` or execute template content.

Use release-version-scoped concurrency with `cancel-in-progress: false`. Different versions must not cancel each other; repeated attempts for one version must still check remote identity. This is lightweight single-maintainer release preparation, not a multi-party approval system.

### 3. Bun-based packaging, with no end-user dependency

Use `scripts/package-vault.ts` and Bun tests under `tests/`, with minimal private maintainer package configuration. Bun runs the scripts/tests; users only extract the resulting ZIP. Prefer native ZIP APIs after verifying support in the exact pinned stable runtime. If they cannot meet the contract, use a small pinned ZIP dependency and committed lockfile; do not require canary Bun.

Build from the tracked `template/` tree at the checked-out source commit. Refuse a dirty payload, missing tracked files, symlinks, submodules, special files, unsafe paths, output collisions and reserved metadata collisions. Stage outside `template/` in fresh disposable directories; leave source bytes and filenames untouched.

Apply the three documented transformations relative to the vault root:

| Source | Packaged path |
|---|---|
| `AGENTS.md.template` | `AGENTS.md` |
| `CLAUDE.md.template` | `CLAUDE.md` |
| `workstations/communications/AGENTS.md.template` | `workstations/communications/AGENTS.md` |

Use sorted paths, normalized entry metadata and ordinary ZIP store/deflate compression for broad extraction compatibility. Test reproducibility under the pinned toolchain; do not assume ZIP-library defaults are deterministic. Do not include timestamps or CI run IDs in generated metadata. A retry should reuse verified matching build assets when available; conflicting published bytes never justify clobbering.

### 4. One named folder and one internal manifest

For version `v0.1.0-beta.1`, publish:

```text
tustaruma-v0.1.0-beta.1.zip
    tustaruma-v0.1.0-beta.1/
        .tustaruma-release.json
        AGENTS.md
        CLAUDE.md
        .agents/
        .obsidian/
        ...
```

The named folder contains the exact transformed payload plus `.tustaruma-release.json`. Reserve that metadata path; it must not already exist in `template/`. The manifest records a schema version, repository URL, release version, full source SHA and sorted payload records with relative path, byte length and SHA-256. Paths are relative to the named vault folder.

The manifest excludes itself from its records: it describes the payload, not a circular checksum of itself. Verification allows exactly that one additional file and checks metadata structure, expected folder/version agreement and the recorded inventory. It is release metadata, not personal memory or a source of onboarding facts.

Also publish `SHA256SUMS` for the whole ZIP. It is optional for users and not needed for attachment-based setup. Do not require a separate manifest download. Neither an internal manifest nor an unauthenticated external checksum proves publisher authenticity.

Alternative: flat ZIP plus external manifest/checksum. Rejected because the named folder is friendlier for manual extraction and one uploaded file is the agreed user experience.

### 5. Independent verification gates publication

Compare source and staging under the exact rename mapping. Verify all seven skill names/frontmatter, explicit required bundled dependencies, root/scoped instructions, thin Claude routing and repository/payload license equality. Define required dependencies explicitly; do not treat every example or optional future wiki path as mandatory.

Independently reopen/inspect the ZIP before extraction. Reject absolute/traversal paths, backslashes, duplicate members, unexpected top-level folders and symlink/special entries. Extract to a fresh isolated directory and compare every payload path and byte with both the source expectation and manifest. Test omissions, additions and corruption by mutating fixtures/artifacts independently of the builder.

Packaging scripts, maintainer release notes, workflow files and repository history never enter the archive. Checks inspect staged instructions as data; they do not activate contributor onboarding.

### 6. Versioned draft-first publication and safe retries

Create tag `<version>` targeting the full source SHA after successful validation. A conflicting existing tag fails. Use the marker body as release notes and append a generated provenance/download section identifying the source commit and named-folder layout. Publish prerelease versions as GitHub prereleases and stable versions as regular releases.

Create a draft, upload the versioned ZIP and `SHA256SUMS`, download/check the uploaded bytes, then publish. A matching draft may acquire missing assets without changing existing matching ones. A complete matching published release is a no-op; mismatched identity, bytes or an incomplete public release fails without overwrite/delete calls. Later versions leave previous releases unchanged.

For transient network/upload failures, rerun the original workflow. For packaging-code defects, fix tooling first and mark a new version; rerunning the old revision will not pick up new scripts. Do not silently move an existing version to a newer commit. A manual arbitrary-ref recovery workflow is outside this initial scope.

### 7. Single-ZIP bootstrap and version selection

The bootstrap guide honors an explicitly selected version. Otherwise select the highest supported published SemVer, including beta prereleases, from the Releases listing/API, not the latest-release shortcut. SemVer ordering makes a stable version higher than its prereleases. Resolve once and report the selected version/source; do not claim it represents unreleased `main` changes.

Use direct asset retrieval when available; otherwise offer a public version-specific ZIP link for user download/attachment. An unavailable requested version prompts a choice rather than silent substitution. Retain source-copy setup for capable agents, explicit source revisions and situations with no release yet.

For attached ZIPs, inspect paths before extraction, locate the one expected folder and validate its internal manifest, inventory and hashes. Stop on missing/invalid internal metadata, not on absence of external checksums. Explain that this establishes internal consistency without independent source/publisher verification.

Retain an approved new/empty private destination. If it differs from the archive folder name, copy that folder's contents directly into the destination to avoid double nesting. Do not rename already-active instructions again. Personalization writes and completion confirmation remain separately approved; unsafe host context switching requires a new private-vault session.

### 8. Document the release process under docs/

Require `docs/releasing.md` with: prerequisites and pinned Bun setup; choosing a version; an example release file; local package/test checks; committing/merging one new marker to `main`; automatic tagging and prerelease behavior; archive layout; single-ZIP usage; optional checksum verification; transient retries versus tooling fixes; conflict handling; and disabling publication.

Link the guide from the root README. Update contributor verification/status statements, bootstrap instructions and relevant payload setup docs. Explain already-renamed files and named-folder extraction without changing canonical workflow behavior. Keep the whole-vault ZIP distinct from an installed or separately packaged adapter. Clarify that Bun packaging is not the deferred creation CLI.

## Risks / Trade-offs

- Release-file mistakes could request an unintended version -> Validate in PR and again before publication; one new marker per push.
- Network-restricted assistants still need manual upload -> One ZIP is sufficient; do not promise zero-click setup.
- Internal checks do not prove authenticity -> State actual verification limits; external checksum remains available.
- Toolchain changes can affect archive bytes -> Pin runtime/dependencies and test reproducibility; fail on conflicts instead of replacing assets.
- Old release-file edits can diverge from published notes -> State clearly that published releases are not synchronized retroactively.
- GitHub policy or outages can block tags/uploads -> Fail visibly, preserve drafts and document retries without claiming unobserved remote success.

## Migration Plan

1. Implement and locally test marker detection, Bun packaging, independent extraction and publication decisions without release-write calls.
2. Add CI validation/publication and the maintainer/setup documentation. Do not add a real release marker merely to exercise implementation.
3. Before enabling publication, check repository Actions/token/tag settings. Merging template changes alone does not publish; separately authorized addition of a release marker does.
4. Observe the first marked release and compare public downloaded assets with its source commit. Distinguish that remote check from local/mock tests.
5. To roll back, disable publication while retaining manual source-copy setup. Do not delete previous releases or alter private vaults without separate authorization.
