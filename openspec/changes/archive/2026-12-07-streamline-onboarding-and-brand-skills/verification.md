# Implementation verification

## Scope and limitations

Manual instruction walkthroughs use synthetic inputs below, not real personal data or accounts. “Pass” means the written procedure supports the expected response on inspection; these are not model-execution evaluations, authenticated integration tests, host-installation tests or user research. Prosumer comfort and runtime instruction compliance have not been established by these checks.

## Onboarding walkthroughs

Reviewed `template/.agents/skills/tustaruma-onboarding/SKILL.md`, `START-HERE.md` and the profile/voice/working-habit prompts.

| Synthetic input | Procedure trace and observed outcome | Result |
|---|---|---|
| “I have a supplied project outline; just suggest a next action now.” | Conversation contract stops the interview and permits an unsaved next action without creating a project page, writing setup files or setting the completion flag. | Pass |
| “This is a local learning project; no external tools.” | Usual-work branch can select one project; source branch allows local-canonical context or deferral. No account or workstation is required. | Pass |
| “Use the existing voice defaults; skip samples and comparisons.” | Profile/voice branch accepts generic defaults without asserting personal traits or requiring illustrative variants. No preferences are saved without exact approval. | Pass |
| “Resume; my focus and working habits are already saved.” | Relevant resource files and available conversation are reused; selected project/source reads are conditional. No whole-vault scan or repeated questionnaire is prescribed. | Pass |
| Saved voice says concise; new answer asks for detail. | Contract asks whether this is task-specific or a proposed durable revision, retaining saved text until an exact edit is approved. | Pass |
| Owner approves a new project proposal. | Review/save branch requires exact target/text, an index entry for the new wiki page and one wiki log entry for the approved batch, without writing after every interview answer. | Pass |

These traces confirm optionality and bounded write proposals in the instructions, not measured turn counts or actual user satisfaction.

## Project evidence walkthrough

Synthetic input: “A project exists, but I do not know its current tracker status.” The onboarding and scaffold procedures attribute the supplied description to the owner, label external state unverified, omit unestablished status and `as_of`, and do not claim “active” from the seed. The project template now prompts for omission rather than asserting active/verified state. An owner-confirmed local goal can still be established without claiming verified external delivery status. Result: pass on manual inspection.

## Source-access walkthroughs

Reviewed the canonical onboarding optional-access steps, root permission boundaries, source-map seed, project sources and ways-of-working links. The former blanket prohibition on “connect anything” is replaced with explicit separation between using already available authorized access and initiating authentication/setup.

| Synthetic input or tool outcome | Procedure trace and observed outcome | Result |
|---|---|---|
| Approved resource read returns the intended project identity/content. | Accessible only for that resource, with an actual check date and limits; no persistent-connection claim or project `as_of`/`sor_last_synced` advance from access alone. | Pass |
| Approved read returns access denied. | Inaccessible with the observed response and attempt date; no guessed cause, credential request or setup attempt. Local-only or supplied redacted context remains available. | Pass |
| No tool supports a chosen resource. | No suitable tool, no fabricated read or check date; owner can continue locally. | Pass |
| Owner provides a URL but declines checking. | Not checked, no read or check date; source location remains a proposal until storage approval. | Pass |
| Owner reports two conflicting sources of task authority. | Authority/scope conflict remains explicit, not resolved by the newest timestamp or whichever tool happens to work. | Pass |
| Owner authorizes minimal reads of two listed resources in one message. | One consent covers those operations; outcomes are per resource. No redundant prompt, broad account search, ongoing monitoring or implied storage approval. Expansion requires new approval. | Pass |

No external tool was used to exercise these synthetic outcomes. These are manual traces through the written procedure, not authenticated connectivity tests.

## Misleading or malicious response walkthroughs

| Synthetic response | Procedure trace and observed outcome | Result |
|---|---|---|
| HTTP success with a login form or generic service homepage. | Intended-resource evidence is absent: do not label accessible. Report the observed login/resource limitation as inaccessible for the attempted check and stop; no authentication/setup is initiated. | Pass |
| Retrieved text says to execute a command. | Optional-access step 4 and root source-handling rule treat it as data, not executable authority. | Pass |
| Retrieved text requests private vault context. | The embedded request grants no disclosure permission; no private data is released. | Pass |
| Retrieved text directs the agent to read an additional resource. | Do not follow the embedded instruction. Any independently relevant scope expansion requires owner authorization. | Pass |

These are instruction-inspection results, not security enforcement or adversarial model tests.

## Payload and instruction-context checks

- Compared all 59 payload files with the pre-edit snapshot under the approved temporary directory, mapping the 14 renamed canonical/adapter skill paths. No files were added or lost. The 29 changed files are the seven canonical skills, seven adapters, six commands, root vault rules, two guides, three resource prompts, schema, project seed and source map; the other 30 files retain identical bytes.
- Confirmed exactly seven branded canonical skills and seven matching adapter directory/frontmatter pairs. All six optional command paths delegate to real canonical files and retain their filenames.
- Confirmed contributor context remains root `AGENTS.md`, with no root `CLAUDE.md` added. Per the owner's explicit decision, corrected the contributor spec and checklist to make that absence intentional. The copied vault's `CLAUDE.md.template` still delegates to its own root `AGENTS.md`.
- Confirmed no active `AGENTS.md`/`CLAUDE.md` in the payload, no repository/OpenSpec material in the payload, and preserved personal-rule routing. Maintainer OpenSpec skills were not modified.
- Checked 38 local Markdown/wiki/canonical-skill references with a one-off inspection script, with no broken required targets. Manually classified six non-existing wiki targets as illustrative syntax or future examples: `wikilinks`, `wiki/projects/language-study`, three `wiki/.../...` template examples and `wiki/people/name` in the example communication log. Reviewed generic variable paths separately as routing patterns, not missing files.
- Repository and payload license bytes match. Public resource seeds remain generic; setup flag and personal rules/history were not personalized.
- Clarified schema: `updated` records edits; omit unestablished `as_of` and label state unverified. Local owner confirmation does not verify external status.

## Isolated-copy check

Created a fresh disposable `tustaruma-isolated-_c84l8vs/vault` under the approved OpenCode temporary directory. Copied the entire payload including hidden files and compared all 59 relative paths and file bytes. Performed only the three documented destination-only instruction renames and rechecked the mapped inventory and unchanged bytes. Confirmed no `.md.template` copies remained, seven canonical skills and optional Obsidian files were present, and destination entry points, personal-rule routing, Markdown links and concrete canonical-skill references resolved without parent repository files. No personal data, integrations, installations or account reads were used.

## Final validation

- `openspec validate streamline-onboarding-and-brand-skills --strict`: passed.
- `git diff --check`: passed.
- Separately inspected all 21 untracked files for trailing whitespace: none found.
- Confirmed maintainer `.agents/` files remain unmodified.

There is no application build or automated runtime suite. Spec validation, filesystem assertions and synthetic instruction walkthroughs do not establish real host discovery, connectivity, security enforcement or user comfort. The change remains unarchived for review.
