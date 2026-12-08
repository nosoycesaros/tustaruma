# Verification

- Bun 1.4.5: `bun test` passed 9 tests and 211 assertions. Documentation
  scenario walkthroughs are recorded in `tests/bootstrap-walkthrough.md`;
  they are not agent-host tests.
- Created a disposable Git snapshot and a clean clone outside the repository.
  Installed the frozen maintainer dependencies there, then ran the test suite
  and built `v0.0.0-verification` from an unrelated working directory without
  publication. Python's standard ZIP library independently extracted the
  archive and compared all 59 payload file bytes and paths, manifest records,
  ZIP checksum and license. A second build was byte-identical; the disposable
  checkout's source payload matched the snapshot.
- Compared changed payload paths to Git: only the maintained root instruction
  source and the three setup/architecture documents changed; no seed files
  changed. Confirmed no active `AGENTS.md` or `CLAUDE.md` in `template/`.
- The package verification tests cover the seven canonical skills, their
  adapter delegation and bundled dependencies, instruction routing and license
  equality. A separate literal Markdown-link scan reported zero missing links
  across root README, `docs/` and `template/`; optional wiki placeholders are
  not treated as required files.
- `cmp LICENSE template/LICENSE`, `git diff --check`, and
  `openspec validate auto-release-vault-zip --strict` passed. Git's diff check
  does not inspect untracked files; a separate trailing-whitespace scan of
  untracked text files found no issues.
- Publication decisions were tested with mocks and workflow guards inspected
  locally. No GitHub Actions run, remote release, public download, agent-host
  installation, or host compatibility test was performed.
