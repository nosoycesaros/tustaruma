# First-commit foundation verification

Execution date: 2026-12-05. Scope: experimental local foundation, not a released beta. Native environment actually exercised: macOS 26.6.2 and Python 3.13.7. No dependencies or global tools were installed and no system configuration was changed.

## Automated checks

```sh
python3 -m unittest discover -s tests -v
python3 tools/release.py build
python3 tools/release.py check --artifact
openspec validate first-commit-foundation --strict --no-interactive
openspec validate standalone-cli-distribution --strict --no-interactive
git diff --check
```

The full suite ran **42 tests, all passing**. Real-filesystem tests cover schema/ownership validation; preservation of unchanged, edited, missing and newly introduced personal seeds; ownership history across removed/uninstalled paths; conflict/keep-local behavior; backup metadata isolation; destination/backup ancestor conflicts; failure cleanup and attempt-all rollback; Unicode NFC/NFD/case aliases and filename-spelling preservation; builder output symlink/path-type preflight and sentinel preservation; deterministic snapshot corruption/inventory checks; and source-only versus required-artifact checking.

Test/probe temporary directories were restricted to the configured scratch location. Existing unrelated Ruby ffi-extension warnings were not repaired or installed around. Ruby's available YAML parser successfully parsed frontmatter in 42 public Markdown files. Explicit local Markdown links in the main guides and OpenSpec artifacts resolved. Git whitespace checking passed. These checks are scoped, not an exhaustive semantic audit of all notes or a proof that no private content can ever be included.

## Actual built-snapshot exercise

A disposable test extracted the real development ZIP, validated extracted source, initialized its 66 declared seeds, and verified no Git history, remotes, maintainer planning folder, or local OpenSpec agent adapters were seeded. The manifest declares 44 template-owned, 19 user-owned, and 3 integration files.

The exercise then customized the profile and root integration rules, added a synthetic personal journal, deleted a user-owned history seed, and selected a synthetic newer local release. Conflict preview and rejected apply left all bytes unchanged. An explicit keep-local acknowledgement preserved the root customization while updating maintained defaults. The profile/journal survived unchanged, deleted history stayed absent, and a new user seed was not installed. An operation backup then restored the previous file bytes and baseline exactly through the documented manual restoration layout; only retained private backup records were excluded from that equality comparison.

The synthetic newer release was a local fixture, not a published beta. No personal working vault was modified.

## Independent reviews

- The original metadata-name collision and ancestor-file preflight defects were confirmed fixed.
- Builder review additionally reproduced an output-symlink overwrite. The fix was written with failing real-filesystem tests first, then independently re-reviewed: **passed**, no unresolved security or logic findings. The reviewer also verified checksum/source checks, corrupted-artifact rejection, and required/optional snapshot handling.
- Core review additionally reproduced a macOS Unicode-alias ownership bypass. The fix was written with failing regressions first, then independently re-reviewed: **passed**, no unresolved security or logic findings. The reviewer repeated the original three-release NFC/NFD sequence and confirmed check/apply reject before writes with original user bytes preserved.
- An optional wording refinement in the maintained defaults table was not applied after protected-file approval timed out. Root routing and OWNERSHIP still explicitly identify the user-owned personal-rules file; this was not a remaining approval blocker.

## Public snapshot boundary

The public checkout was prepared separately from an allowlisted snapshot, without copying inherited Git history. Actual verification found 91 staged files whose working-tree and index bytes matched the archive, zero public commits, no remotes, and unchanged original source HEAD/history/index with three inherited commits. The final task checklist was updated only after that verification; final metadata updates are rechecked against a rebuilt snapshot. Author identity and the initial commit remain separate confirmation steps; no push, tag, remote creation or publication is authorized by preparation.

## Not established

No standalone executables, shell/PowerShell installers, remote discovery, executable self-update, native Windows/Linux validation, hosted CI run, actual agent onboarding interoperability test, or optional client/plugin install test was completed. Concurrency, crash-proof recovery and legacy baseline adoption remain unsupported. See RELEASE-READINESS.md and UPGRADE.md for remaining beta gates and limitations.
