# Verification

## Synthetic walkthroughs

Manually traced the synthetic inputs below through the shipped Markdown procedures. Pass means the instructions prescribe the stated response; these are not agent-host or runtime tests. No real vault, account, publication or sending was involved.

| Case | Result | Procedure traced |
| --- | --- | --- |
| Start an unsettled study plan | Pass | Root routing leads to the drafts register. Propose `drafts/study-plan.md` and an `in-review` row with target and intended wiki page. Neither is written on an unapproved proposal. |
| Dated wiki page and newer draft disagree on status | Pass | Workspace answers from the dated project page, not the draft. It may mention the draft only as pending. Refresh reports a wiki citation that treats it as evidence and flags a missing registered `lands_in` page, without writing either file. |
| Owner confirms just the start date mid-review | Pass | Workspace proposes an update supported by the owner's confirmation; milestones still under discussion remain in the draft. No implicit wiki write or landing. |
| Owner says a revision is final and wants it published | Pass | Drafts procedure and scaffold propose the target/diff against the previous publication, individual wiki updates and the archive as numbered steps. Publication needs separate explicit authorization. Once published and owner-confirmed canonical, the schema routes future reads/edits to the authorized external source via the metadata-and-summary pointer. Archive requires approval of the move and destination. |
| A shared copy does not become canonical | Pass | No pointer; establish or retain the approved local final content as `local-canonical` before archiving the working draft. The local authority is not lost by sharing. |
| Owner abandons the study plan | Pass | Propose `dropped`, the one-line reason and a move to the existing archive convention. Keep bytes and links, and don't move until authorized. |
| Existing vault has no drafts register | Pass | Ordinary status and refresh still proceed from wiki evidence. For requested draft work that needs the register, root instructions say to flag its absence and propose restoring it without writing before approval. |
| Owner changes an introduction between turns | Pass | Re-read immediately before editing; keep the owner's revised introduction and apply only the approved edit. If the approval no longer fits, propose a revision instead of overwriting. |
| Unrelated unstaged and pre-staged work exists | Pass | Inspect staged and unstaged changes; record only the batch's own edits once, without touching unrelated work. If the batch cannot be isolated, stop before recording. |
| Plain-folder vault | Pass | The re-read and approval rules still apply. No Git initialization, staging or commit is required. |
| Correct a person's role | Pass | Sweep the old role through profile, index, relevant wiki pages and MEMORY. Propose clear duplicate fixes, flag distinct roles that may also be valid, and leave the dated log entry verbatim; propose an appended correction when useful. |
| Three topics become four | Pass | Search for wording/values of the old count and the list itself. Classify hits as fix or leave, with reasons; the approved scope determines what may change. |
| Host config has a divergent copy of a vault rule | Pass | Compare with the vault before reliance, treat the vault rule as canonical, report the mismatch and propose alignment or a reference. Don't edit host config by default. |
| Owner states a new ongoing preference during a session | Pass | Session audit proposes exact wording in `resources/personal-rules.md` rather than saving only to host memory. Wait for approval. |

## Isolated payload checklist

- Captured the pre-edit on-disk inventory and hashes against Git (`e6d1ad3`): 59 files, 39 directories. After edits: 60 files, 40 directories. The only added file is `drafts/README.md` in its new directory, with no draft entries or personal content. All files outside the eight intended payload edits remain byte-identical.
- Copied all contents into a fresh directory outside the checkout. Complete inventories (including hidden and empty directories) and file hashes matched before and after the three documented destination-only renames; the source remained unchanged. The contributor rules and tools stayed outside the copy.
- Verified both instruction contexts, the thin `CLAUDE.md` pointer, the scoped communications instructions, and the absence of a second defaults file. All seven canonical skill names and matching adapter names are intact; six command adapters delegate to bundled skills.
- Resolved 14 relative Markdown links, 13 concrete wikilinks and 85 concrete backticked vault-root paths in the copy. The guide's future `language-study` page, the communications `wiki/people/name` placeholder and template `...` links are illustrative, not required pages. License bytes matched.

## Maintainer checks

- `bun install --frozen-lockfile` installed the locked dependency. Baseline `bun test`: 9 passed. The two new drafts checks failed before implementation for the missing seed and routes; full suite after implementation: 11 passed, 0 failed across 7 files.
- `git diff --check`: passed. `openspec validate add-drafts-and-change-safety --strict`: change valid.
- No separate lint, type-check or application build scripts are defined. Tests and payload checks do not validate host discovery, compliance, plugin installation or external access.

## PR review follow-up

- The updated routing test failed on the original optional label and passed after the template update. Both drafts tests passed with Bun 1.4.5. Strict validation passed for the change and all seven OpenSpec items.
- A fresh isolated copy contained the empty register without an opt-in. Verified all 60 file bytes and 40 directory paths before the three destination-only renames and again against the renamed inventory. Seven skills, seven skill adapters, six command adapters, the license and 12 local links from the four changed entry points checked out.
- A fresh local `bun test` run passed 9 tests; the two archive suites could not load without `fflate`, as at the follow-up baseline. The local ZIP command could not load the same dependency. The earlier full-suite and packaging results are historical, not checks of this revision.
