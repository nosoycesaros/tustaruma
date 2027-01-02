# Tasks

## 1. Drafts layer

- [x] 1.1 Capture the pre-edit payload inventory, then add a blank `template/drafts/README.md` with purpose, lifecycle (`in-review`, `landed`, `dropped`), landing and dropping steps, the pointer handover, and an empty register table (Draft, Status, Target, Lands in); verify it contains no personal or example content and that the inventory differs only by this file.
- [x] 1.2 Document drafts as a standard layer in `AGENTS.md.template` (files table row, drafts-are-not-facts paragraph, routing row), `README.md` (layer table), `GUIDE.md` (layout and lifecycle) and `wiki/SCHEMA.md` (layers table). Verify those entry points link to the shipped register without treating it as optional.
- [x] 1.3 Add the pointer handover rule to `wiki/SCHEMA.md` and the landing and archive step to `tustaruma-scaffold`; verify the wording requires owner confirmation that the external system is canonical and never authorizes publication by itself.
- [x] 1.4 Update `tustaruma-workspace` (answer status from wiki, not drafts) and `tustaruma-wiki-refresh` (report wiki pages citing drafts as evidence and in-review drafts with missing `lands_in` pages); verify both stay read-only by default.
- [x] 1.5 Walk through synthetic cases: start a draft, status question with a draft present, mid-review confirmed fact, land with publication, land without a canonical external system, drop, existing vault with no drafts register. Record results in `verification.md`.

## 2. Change safety

- [x] 2.1 Add the re-read and conditional version-control rule to `AGENTS.md.template` permission boundaries and the write step of `tustaruma-workspace`; verify the phrasing does not make version control a requirement.
- [x] 2.2 Add the fact-sweep rule to `AGENTS.md.template` writing and maintenance, `tustaruma-workspace` and `tustaruma-session-audit`; verify it keeps sweep hits inside the proposal and preserves log history.
- [x] 2.3 Add a short single-rules-home section to `AGENTS.md.template`, the rationale to `GUIDE.md`, and a "save rules in the vault, not only in agent memory" line to `tustaruma-session-audit`; verify the rule names `resources/personal-rules.md` for owner-specific rules.
- [x] 2.4 Walk through synthetic cases: owner edit between turns, unrelated uncommitted changes, plain-folder vault, person-fact correction, count change, divergent host-config copy, new standing rule in session. Record results in `verification.md`.

## 3. Integrated payload check

- [x] 3.1 Run the root README manual verification checklist (inventory, seven skills and adapters unchanged in name, both instruction contexts, links, license equality, isolated copy with hidden files and the three renames); record actual results and limits in `verification.md`.
- [x] 3.2 Run `bun test`, `git diff --check` and `openspec validate add-drafts-and-change-safety --strict`; report actual output and do not describe walkthroughs or spec validation as runtime testing.
