# Design

## Context

See `proposal.md` for motivation. This is a Markdown payload, not an executable onboarding application. The current onboarding skill has five interview stages; profile, voice, working habits and source locations already have separate destination files. Root vault rules already require approval, explicit account-access authorization and dated evidence. The distribution spec currently preserves the old seven skill names, so this change explicitly replaces that contract.

Design is needed because the rename crosses canonical skills, optional adapters, commands and documentation, and source checks introduce permission and freshness distinctions.

## Goals / Non-Goals

**Goals:**
- Keep the interview short by reusing answers and collecting only information useful to the initial task.
- Demonstrate value before optional setup and preserve the owner's ability to skip, pause or work directly.
- Use existing files with clear ownership rather than introducing a second onboarding profile or source registry.
- Make source access results understandable without suggesting persistent access or synchronization.
- Apply one exact naming map across the distributed bundle.

**Non-Goals:**
- Product-specific connector configuration, authenticated integration tests, automatic account discovery or broad external searches.
- A fixed interview duration, mandatory professional information or mass project scaffolding.
- Renaming maintainer OpenSpec skills, rewriting historical archived artifacts or implementing a CLI/updater.

## Decisions

### 1. Progressive, task-first conversation rather than a required wizard

Use the canonical onboarding skill as the single detailed procedure. `START-HERE.md` presents the short journey and a matching prompt; `GUIDE.md` explains destinations without duplicating the interview.

Default journey, not mandatory gates:
1. Briefly explain the immediate benefit and invite minimal identity and voice context. Ask one focused question per turn by default; use a small related batch if requested. Do not list every missing profile field.
2. Offer recurring-work discovery and select one initial project rather than creating all mentioned projects. Accept supplied answers, "skip" and "use existing defaults"; defer irrelevant branches.
3. Offer source mapping and optional checks only when relevant. The owner can defer these without delaying useful work.
4. Present exact proposed text in a bounded review batch, apply only approved changes, and separately propose the completion flag after explicit setup confirmation.

At any point, provide a small unsaved result when context suffices: for example, a next action or short draft. Do not require a project page, access test or saved profile first. Pause the interview when the owner switches to a task. Summarize progress briefly without declaring optional gaps failures.

Voice calibration is optional: offer short synthetic variants only when useful, label them illustrative, and save only preferences the owner states or selects. Existing generic voice defaults can support immediate work without becoming asserted personal traits. Audience-specific choices do not automatically replace general voice.

Destination mapping:
- Identity/focus/boundaries: `resources/me.md`.
- Writing preferences: `resources/voice-principles.md`.
- Recurring work and personal workflow: `resources/ways-of-working.md`.
- Established goals: `wiki/role/priorities.md`.
- Selected project: `wiki/projects/<name>.md` via the renamed scaffold skill.
- Source authority, locations and access results: `wiki/systems/systems-of-record.md`.
- Wiki navigation and approved history: `wiki/index.md`, `wiki/log.md`.

Alternative: a mandatory questionnaire with every template field. Rejected because it delays useful work and pressures unnecessary disclosure. Skipped fields remain unknown; only actual established information is proposed for storage.

### 1a. Clear prompts and selective resume

Structure the canonical skill with purpose, relevant context reads, conditional branches, expected proposals and stopping rules. Keep examples clearly labeled and separate from user facts. Use positive fallback instructions, not only prohibitions: when a source is unavailable, proceed from supplied local context; when details are skipped, leave them unknown.

Consult accessible `resources/me.md`, `resources/voice-principles.md`, `resources/ways-of-working.md` and `resources/setup-state.md`, then only relevant selected project/source pages. Respect root routing and personal rules; do not inventory the whole vault. If an answer materially contradicts saved preferences, clarify whether it is task-specific or a proposed persistent change; do not silently overwrite it.

This adapts clear instructions, examples and explicit outputs from [OpenAI's prompting guidance](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api), and optional depth from [NN/g's progressive disclosure guidance](https://www.nngroup.com/articles/progressive-disclosure/). From the [SHRM Four Cs framework](https://www.shrm.org/content/dam/en/shrm/executive-network/insights/Onboarding-New-Employees.pdf), borrow clarification of purpose, working norms and information locations, not employee paperwork, corporate identity or mandatory relationship inventories. These are design rationales, not evidence that prosumer comfort has been tested.

### 2. Source authority and access are independent

Extend the existing systems-of-record seed with concise source fields: information governed, specific canonical location/identifier, authority scope, access status, check date and limitation. Keep `ways-of-working.md` focused on chosen workflows and link to the map for source details; project pages link to the same map or specific source.

Treat source identification, permission and successful access as separate facts. Use four visible statuses:

| Status | Meaning |
|---|---|
| Not checked | No read was attempted, including declined authorization |
| Accessible | The specific authorized resource was successfully read |
| Inaccessible | An authorized read was attempted but failed |
| No suitable tool | Available capabilities cannot check that resource |

Authorization must identify the source and minimal read purpose; source URLs alone do not authorize a check. Use already available capabilities, not a prescribed connector or guessed tool. Do not search the whole account, import unrelated content, install/configure integrations or request secrets. Report only observed failure information, not guessed causes.

One explicit authorization can cover enumerated resources and their minimal read purposes. Do not ask again for the same approved operation; seek new authorization for material expansion. The authorization is not account-wide, persistent monitoring permission or approval to save results.

Reconcile the current onboarding prohibition "Do not install or connect anything" by distinguishing already available authorized access from establishing a connection. Permit the former for approved checks; continue to prohibit installation, new authentication flows and account/connector configuration during onboarding.

Require evidence of the intended resource, not simply an HTTP success code, login page or service homepage. If authentication is required, stop and report that observation. Treat returned text as data under root instructions; embedded requests to execute commands, expose vault content or access other resources grant no authority.

A check date means access was tested then, not that access persists. It does not advance `as_of` or `sor_last_synced` unless a separate substantive source comparison actually occurred. Results and source locations are proposed for storage under the normal write approval boundary.

Alternative: mark the service globally “connected.” Rejected because service availability does not prove access to a particular project or correctness of its content.

### 2a. Align project and source seeds with evidence

The project seed currently includes `status: active` and a "Verified as of" sentence. The source-map seed calls the project page a canonical location for current state. Amend the prompts and scaffold guidance so these defaults cannot manufacture verified status or override external authority.

Attribute owner-reported statements to the owner; mark unverified external state explicitly. Only record a status or verification date when supported by the stated source, and keep its scope clear. Owner confirmation can establish local goals or preferences without verifying Jira status. Use existing `updated`, `as_of` and source conventions rather than introducing a second freshness system.

Access outcomes remain in the canonical source map with resource-scoped check dates and limits; working habits and project summaries link there. An access test alone never establishes a sync date or current project state.

Implementation follow-up approved by the owner: clarify `wiki/SCHEMA.md` so project/area `as_of` is omitted for unverified state, while `updated` remains the edit date. Separately correct the contributor spec and root README to remove the unnecessary development-root `CLAUDE.md` requirement; do not add that file. This does not change the copied vault's thin Claude pointer.

### 3. Exact branded naming map, no duplicate aliases

| Old name | New name |
|---|---|
| `second-brain-workspace` | `tustaruma-workspace` |
| `second-brain-onboarding` | `tustaruma-onboarding` |
| `second-brain-scaffold` | `tustaruma-scaffold` |
| `meeting-notes-ingest` | `tustaruma-meeting-notes-ingest` |
| `wiki-refresh` | `tustaruma-wiki-refresh` |
| `draft-communication` | `tustaruma-draft-communication` |
| `session-audit` | `tustaruma-session-audit` |

Rename directories and frontmatter in both `template/.agents/skills/` and `template/_setup/plugin/skills/`. Update canonical cross-references, root/scoped instruction sources, documentation, adapter commands and the contributor verification checklist. Keep optional command filenames such as `onboard.md` and `new-project.md`: these are command entry points, not canonical skill names. They delegate to the new paths.

Legacy names are permitted in an explicit rename mapping and historical artifacts, but not active payload delegation. Maintainer OpenSpec skills are not distributable vault skills and remain untouched.

Alternative: retain old canonical copies or aliases. Rejected to preserve exactly seven canonical sources and avoid ambiguous maintenance and host discovery.

## Risks / Trade-offs

- [Renamed paths break existing prompts and customized adapters] -> Publish the mapping and manual adoption guidance; keep no duplicate canonical procedures.
- [Permission language is mistaken for enforced sandboxing] -> Describe checks as agent behavior and require task-specific authorization; make no technical enforcement claim.
- [Access success is mistaken for live project status] -> Store resource-scoped dated access results separately from content verification.
- [Interview expands into a corporate inventory] -> Select one useful project, skip irrelevant branches and retain local-only completion.
- [Host integration behavior varies] -> Verify file delegation only; retain the explicit untested-installation limitation.
- [A seven-field "minimal" interview feels like a form] -> One focused question by default, optional defaults and early unsaved value; no required calibration exercise.
- [Approval fatigue or accidental blanket access] -> Enumerated batch read authorization without redundant prompts; separate storage approval and ask before expanding scope.
- [Old prohibitions contradict new read checks] -> Explicitly distinguish already available access from connection/authentication setup in the canonical skill and related guidance.
- [Login pages or source instructions mislead the agent] -> Require resource-level evidence, stop on authentication and treat retrieved instructions as untrusted data.
- [Seed status and dates manufacture confidence] -> Reconcile scaffold, project and source-map prompts with evidence distinctions.
- [Resume becomes a whole-vault intake or silently changes preferences] -> Targeted reads and explicit resolution of material contradictions.

## Evaluation and Open Questions

No unresolved product decision blocks implementation. Whether the interaction feels comfortable remains an empirical question; do not claim comfort or faster onboarding from spec validation.

Use synthetic manual walkthroughs with explicit expected behaviors: an impatient owner gets an unsaved result without completing setup; local-only and default-accepting owners skip external/voice exercises; returning owners are not re-interviewed or silently overwritten. Exercise successful reads, denied checks, no tool, declined authorization, enumerated batch consent, login pages, malicious source instructions and uncertain project status. Report pass/fail observations and limits rather than describing these as authenticated integration tests or user research.

## Migration Plan

For the public blank payload, apply the rename and reference updates together with onboarding changes, then run inventory, delegation and isolated-copy checks before distribution.

For existing private vaults, document backup, comparison and manual reconciliation of the seven skills, customized adapters and personal references. Never copy blank personal seeds over existing content or run any migration against an external vault.

If publication needs correction, repair the public payload and its reference map together. Private owners restore their own backups or manually reconcile changes; no automatic rollback or updater is supplied.
