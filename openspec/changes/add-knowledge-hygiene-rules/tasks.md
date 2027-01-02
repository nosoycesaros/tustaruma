# Tasks

## 1. Templates and schema

- [x] 1.1 Add a "Sources of truth" line to `wiki/areas/_template.md` and `wiki/projects/_template.md` and the matching rule to `wiki/SCHEMA.md`; verify the wording says "only what the owner names, otherwise TBC".
- [x] 1.2 Add the accountability/influence distinction to the `SCHEMA.md` areas row, an optional ownership table to `wiki/tech/_template.md`, and an influence section to `wiki/role/responsibilities.md`; verify no decision rights are seeded and confirmation is required.
- [x] 1.3 Add optional "Also known as" and "Status (left, date)" fields to `wiki/people/_template.md`; verify placeholders stay generic and optional.
- [x] 1.4 Add partial-answer guidance to `wiki/_review/_template.md`; verify unanswered items remain open by default.

## 2. Skills and rules

- [x] 2.1 Update `tustaruma-workspace` and `tustaruma-meeting-notes-ingest` with the name-variant check, departed-person rule and partial-answer rule; verify each still proposes before writing.
- [x] 2.2 Add the section-rename checklist and sources-of-truth step to `tustaruma-scaffold`; verify the checklist ends with a reported link check and leaves log history unchanged.
- [x] 2.3 Add loose-file triage and departed-person checks to `tustaruma-wiki-refresh` and `tustaruma-session-audit` as report-only items; verify they remain read-only by default.
- [x] 2.4 Add one line per rule to `AGENTS.md.template` where a root-level reminder is needed, pointing to the skill or template that holds detail; verify the file stays scannable and has no duplicated procedures.
- [x] 2.5 Add the optional scheduled-refresh contract to `GUIDE.md`, clearly marked as owner-adopted and not a default; verify no skill or rule enables scheduling.
- [x] 2.6 Walk through synthetic cases for each requirement in `specs/vault-knowledge-hygiene/spec.md` and record pass or fail in `verification.md`.

## 3. Integrated payload check

- [x] 3.1 Run the root README manual verification checklist and record actual results and limits in `verification.md`.
- [x] 3.2 Run `bun test`, `git diff --check` and `openspec validate add-knowledge-hygiene-rules --strict`; report actual output.
