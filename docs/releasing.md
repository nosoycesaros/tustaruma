# Releasing a vault archive

This is the maintainer process; do not treat it as proof that any release has
been published. Publishing requires the release workflow to be implemented and
enabled, repository Actions permissions to allow its publication job to write
contents/tags/releases, and any tag protection rules to permit that job.
Verify those settings before a separately authorized release.

## Select and review a marker

Choose a unique `v`-prefixed SemVer without build metadata. A prerelease such
as `v0.1.0-beta.1` becomes a GitHub prerelease; a version without a prerelease
suffix is stable. For example, a **new** file named
`releases/v0.1.0-beta.1.md` could contain:

```markdown
## First beta

This release contains the blank Tustaruma vault.
```

This is an example, not an actual release marker. The filename is the version
and the nonempty body is the authored release text. Add exactly one new marker
to `main` only when publication is intended. Ordinary template changes, edits,
deletions or renames of historical notes do not publish or update releases.
Invalid versions, blank notes and multiple new markers fail validation.
Do not add a marker in the same push that deletes or renames an existing one:
that combination fails closed, because Git cannot reliably distinguish a
rewritten rename from a genuine addition. Split the changes into separate pushes.
The complete before/after push range must be available and fast-forward; if a
push contains multiple commits, the **final pushed commit** is released.

## Local checks and publication

Use the exact Bun version in `package.json` and install the locked maintainer
dependencies with `bun install --frozen-lockfile` in the checkout. From any
working directory, set `REPO` to the absolute checkout path, then run
`bun test "$REPO/tests"` and, from a clean checkout, run
`bun "$REPO/scripts/package-vault.ts" v0.1.0-beta.1 /absolute/empty/output`
to produce a local sample; choose an unused output directory. Packaging does not
publish. The builder independently inspects and verifies the archive before
writing its assets. Verify the change and repository settings before enabling
the workflow; a local sample is not evidence of a published release.

After implementation and validation are complete, open a pull request with
one new marker and review read-only checks. Merge it to trusted `main` only
with explicit publication authorization. The workflow should build the final
pushed SHA, create the matching tag automatically, upload verified assets to a
draft, verify uploaded bytes and publish. No manual tag or npm publication is
required. Monitor the run and independently check the public release and its
downloads; local or mocked tests do not establish remote success.

The ZIP is `tustaruma-<version>.zip`, containing one
`tustaruma-<version>/` folder, already-active instructions, hidden payload files
and `.tustaruma-release.json`. The manifest identifies the source commit and
records payload hashes, excluding itself. A user can download or attach that
single ZIP. `SHA256SUMS` is an optional additional whole-ZIP check; neither it
nor the internal manifest authenticates the publisher independently. Optional
adapter source is not an installed plugin. Users need no Bun runtime.

## Recovery

For a transient network failure, rerun the original workflow. A matching draft
may acquire missing assets; a matching complete published release should be a
no-op. A mismatched tag, identity or asset must fail rather than overwrite or
delete anything. Investigate conflicts without changing prior releases.

For a packaging or workflow defect, fix and review the tooling first, then
choose and mark a new version. Rerunning the old revision executes its old
code and cannot pick up the fix. Do not move an existing version to a different
commit. If necessary, disable the publication workflow while keeping manual
source copying available; do not delete releases or change private vaults.
