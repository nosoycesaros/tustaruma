# Tasks

Approved first-commit scope only. Check items after actual verification; retain standalone CLI/installer work in its separate change.

## 1. Ownership and safety

- [x] 1.1 Enforce schema-2 ownership and persistent ownership history; verify tests preserve unchanged, edited, missing and newly introduced user seeds and reject category changes.
- [x] 1.2 Separate maintained defaults, personal rules and integration entries; verify seeded file paths and manifest categories plus documented routing.
- [x] 1.3 Fix backup metadata collisions; verify a changed root restore.json and previous baseline remain recoverable.
- [x] 1.4 Fix destination ancestor-file conflicts; verify check/apply reject with unchanged bytes, state and backup footprint.
- [x] 1.5 Strengthen best-effort rollback; verify state-write failure/new-file cleanup and continuation after an individual restoration fails.

## 2. First-commit delivery

- [x] 2.1 Align the development builder, ownership validation and docs; verify unit tests plus actual build/check commands pass and no standalone release claims are introduced.
- [x] 2.2 Verify local end-to-end install/customize/preview/conflict/apply/recovery and obtain independent review; record exact output and remaining beta gates.
- [x] 2.3 Prepare and inspect a clean public checkout; verify snapshot parity, no inherited commits/remotes, reviewed staged content, and preserved original history without making a commit.

- [x] 2.4 Resolve the independently reproduced Unicode ownership-alias bypass; verify NFC/NFD, case-fold aliases, prefix collisions and ambiguous history reject without changing original filename spellings or personal bytes.
- [x] 2.5 Resolve build-output symlink writes; verify all outputs/ancestors and source paths preflight before any mutations, external sentinel preservation, and documented snapshot artifact checking.

## Workflow follow-up

- Confirm public Git author identity before committing. Obtain explicit authorization before remote creation, push, tag or publication.
- Continue `standalone-cli-distribution` only under later implementation scope. Planning completion is not implementation completion.
