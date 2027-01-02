# Spec Delta

## ADDED Requirements

### Requirement: Establish private context without repeating confirmation

Before soliciting personal context, the agent SHALL establish the owner's selected vault as distinct from the public source, check access needed for onboarding and use its private instruction context. It MUST reuse sufficient evidence from the current flow or the owner's explicit identification, and MUST NOT treat path text, prior consent or a setup flag alone as proof.

#### Scenario: Creation already verified the destination
- **WHEN** the current creation flow verified the separate destination and the agent can safely operate under its private instructions
- **THEN** the agent uses that evidence without asking the owner to confirm the same private boundary again

#### Scenario: The owner identifies an existing vault
- **WHEN** the owner explicitly identifies an existing private vault and available evidence establishes its separation, access and instruction context
- **THEN** the agent proceeds without a duplicate confirmation and does not copy blank files over it

#### Scenario: Destination or access is ambiguous
- **WHEN** the selected path, its separation, required access or active instruction context is unclear
- **THEN** the agent asks one focused question to resolve the gap before collecting personal context
- **AND** if the required access or instruction context cannot be established, it explains the limitation and offers manual guidance or a new private session without collecting or claiming to save personal context

#### Scenario: Public-source instructions are still active after creation
- **WHEN** creation succeeded but the agent cannot safely adopt the destination's instructions as the active context
- **THEN** it asks the owner to open a new session in the verified private destination and stops before collecting personal context

#### Scenario: The verified vault is readable but not writable
- **WHEN** the private context and applicable instructions are established but the host cannot modify its files
- **THEN** the agent offers a no-write introduction or manual guidance and makes the limitation clear
- **AND** it does not solicit a capture opt-in it cannot honor or treat read access as write authorization

### Requirement: Ordinary onboarding capture requires scoped opt-in

Before writing ordinary personal context incrementally, the agent SHALL explain and obtain explicit consent for the identified vault, eligible information and destination files, with review-first and no-capture alternatives. With valid consent it MUST save relevant in-scope context as it is shared, without repeated exact-text approvals unless stricter rules require them, and report only verified saves and their paths.

#### Scenario: The owner chooses incremental capture
- **WHEN** the owner opts in after seeing the scope for ordinary profile, voice or working preferences and named existing resource files
- **THEN** the agent saves relevant explicitly provided, non-sensitive, non-conflicting facts in the allowed files in small increments, verifies the changes and reports what was saved and where
- **AND** it preserves existing personal content and never treats generic defaults or guesses as facts

#### Scenario: Capture is declined, unclear or review-first
- **WHEN** the owner declines, says nothing definite, or asks to review proposed text first
- **THEN** conversation and ordinary tasks can continue without incremental writes
- **AND** review-first proposals specify destination, section and exact text and are applied only after explicit approval and any host approval
- **AND** no-capture does not create unsolicited save proposals or an end-of-session catch-up write

#### Scenario: Host or owner permissions are stricter
- **WHEN** the host requires per-write approval, denies access, or an applicable owner rule is stricter than the onboarding grant
- **THEN** the agent follows the stricter rule without bypasses or repeated denied attempts
- **AND** it distinguishes verified saves from denied, failed, unverified or unsaved items

#### Scenario: A resource is missing, redirected, or changed since it was read
- **WHEN** a named target is missing, cannot be checked, redirects to a different file or outside the selected vault, or differs materially from the content inspected before the write
- **THEN** the agent does not use incremental consent to create a replacement, follow the redirection, or overwrite unseen content
- **AND** it distinguishes a skipped edit from an attempted but unverified write, verifies any independent successful writes, and avoids blindly retrying or rolling back

### Requirement: Onboarding consent ends at the active setup boundary

Incremental consent SHALL apply only to the scoped files in one verified vault during the active onboarding portion of the current session. It MUST NOT carry across revocation, pausing, a switch to an ordinary task, finish, session end, vault or material scope changes, or loss of reliable consent or private-context evidence. Resuming capture MUST require a fresh opt-in.

#### Scenario: The owner switches to a task and resumes
- **WHEN** the owner switches to a task and later resumes onboarding, even in the same session
- **THEN** the agent reuses relevant saved and available conversational answers without restarting the interview
- **AND** it does not use earlier authorization to save task content or resume incremental writes without a new opt-in
- **AND** previously unsaved information is not silently backfilled; the owner can explicitly choose to include it or review a proposal

#### Scenario: Consent is narrowed or withdrawn
- **WHEN** the owner says to stop saving, requests review-first, or excludes a topic or file
- **THEN** the agent stops affected writes before the next write, honors the narrower boundary and does not undo earlier saves without specific authorization
- **AND** a resumed introduction honors an available earlier no-capture or review-first choice unless the owner changes it

### Requirement: Capture preserves sensitive and conflicting information boundaries

Incremental capture SHALL cover only ordinary user-provided context in scoped existing `resources/me.md`, `resources/voice-principles.md` or `resources/ways-of-working.md`, not new pages, rules, logs, completion or external actions. It MUST minimize sensitive information and third-party details, preserve existing personal content, and never store credentials, passwords, access tokens or recovery codes.

#### Scenario: Sensitive or third-party details appear
- **WHEN** the owner shares a sensitive personal detail or another person's private information while incremental capture is active
- **THEN** the agent leaves it unsaved unless the owner separately approves the minimum exact text and destination and retention is otherwise allowed
- **AND** it omits unnecessary identifying details and never saves secrets even with approval or copies them into proposals or save reports

#### Scenario: A correction conflicts with saved information
- **WHEN** new information materially conflicts with an existing fact or preference, or the owner requests removal
- **THEN** the agent preserves saved text until the owner authorizes a specific revision or removal and host rules permit it
- **AND** it distinguishes a task-specific exception from a durable correction and never silently overwrites or deletes content

#### Scenario: An out-of-scope write or action becomes useful
- **WHEN** the conversation surfaces a possible wiki update, project page, source check, integration, message, publication, account action or schedule
- **THEN** the onboarding grant does not authorize it and the agent uses the applicable separate workflow and permissions if requested
- **AND** approved wiki changes retain the existing required index, log and provenance rules

#### Scenario: A stated preference differs from a generic seed default
- **WHEN** an in-scope, explicitly stated ordinary preference differs from an identifiable generic default, not an established owner preference
- **THEN** the agent may save it as a clearly attributed owner preference in the scoped resource without rewriting the generic guidance
- **AND** it does not use the preference or the capture grant to change instructions, permit retention the owner prohibited, or authorize an unrelated action

### Requirement: Configuration questions get direct factual answers

When asked what remains to configure, the agent SHALL answer from verified context, separate technical prerequisites from optional personalization and integrations, and distinguish persisted information from conversational information or unknowns. It MUST NOT divert into a project interview or call optional fields blockers.

#### Scenario: The owner asks what is left to configure
- **WHEN** the vault is usable, a working preference is saved and another has only been discussed
- **THEN** the agent says what is needed, if anything, for the chosen mode and what is optional
- **AND** it distinguishes the saved preference and its path from the unsaved one, or reports verification limits if applicable

## MODIFIED Requirements

### Requirement: Minimal profile and voice first
Onboarding SHALL begin with the person and adapt to the context the owner chooses to share, without requiring a project, minimum profile or immediate deliverable. It MUST reuse supplied answers, default to one focused question per turn, allow a small related batch when requested, and support skips and generic defaults without requiring private writing samples.

#### Scenario: Establish preferences quickly
- **WHEN** an owner asks to personalize a verified private vault
- **THEN** the agent invites the owner to share what would be useful to know about them, their life or work, and follows relevant roles, interests, priorities, boundaries or preferences as appropriate
- **AND** it leaves name, language, tone, detail and other optional preferences unspecified unless provided, without inferring identity, ownership, commitments or deadlines

#### Scenario: Voice calibration is optional
- **WHEN** the owner wants help choosing a voice
- **THEN** the agent can offer short synthetic variants labeled as illustrations and treats only stated or selected preferences as possible personal context
- **AND** it distinguishes audience-specific choices from general defaults and does not infer a personality or require a comparison exercise

#### Scenario: Use existing defaults
- **WHEN** the owner asks to use existing defaults or skip personalization
- **THEN** the agent can use generic writing defaults without treating them as confirmed personal traits or saving additional personal preferences without applicable consent

#### Scenario: Optional details are skipped
- **WHEN** the owner declines career details, relationships or writing samples
- **THEN** the agent continues with known preferences and explicit unknowns without treating setup as failed

#### Scenario: Public template is the target
- **WHEN** onboarding is requested in the public source rather than a separate private vault
- **THEN** the agent explains private-copy setup and does not solicit or save personal onboarding information there

### Requirement: Recurring work guides initial project setup
Onboarding SHALL treat projects and recurring work as optional context and distinguish finite projects from ongoing areas when useful. It MUST NOT require an initial project, assume external tools or a professional hierarchy, or pivot into planning, problem solving or scaffolding unless the owner requests that work.

#### Scenario: Discover recurring work
- **WHEN** the owner chooses to share work habits or usual project types
- **THEN** the agent follows relevant context and does not invent ownership, schedules or commitments

#### Scenario: The owner mentions a publishing project
- **WHEN** the owner requests setup and volunteers a publishing project without asking for advice on it
- **THEN** the agent can acknowledge it as personal context and continue the introduction or offer to finish
- **AND** it does not initiate a budget, campaign plan or project scaffold

### Requirement: Useful results precede optional setup
Onboarding SHALL explain that a little context helps future assistance, without requiring or promising a project deliverable during setup. Profile completion, source discovery, access checks, durable writes and the completion flag MUST NOT gate ordinary assistance. Owners MUST be able to pause onboarding or switch to a task.

#### Scenario: Owner wants help now
- **WHEN** the owner switches to a task such as drafting or identifying a next action
- **THEN** the agent pauses the interview and helps without requiring a saved profile or project
- **AND** it does not save the result or change onboarding state without separate applicable approval

#### Scenario: Source discovery is deferred
- **WHEN** the owner defers external setup or has only local context
- **THEN** normal local work remains available and deeper personalization and source checks remain optional

### Requirement: Source locations and authority are explicit
If the owner chooses source discovery for a relevant project, onboarding SHALL distinguish where tasks, documentation, planning and decisions are authoritative and propose source locations, identifiers and scope in the systems-of-record map. Recorded locations MUST NOT imply access, synchronization or external authority over unrelated information.

#### Scenario: Multiple systems serve one project
- **WHEN** the owner opts into source discovery and identifies Jira, Notion or Confluence sources for a project
- **THEN** the proposal records the specific supplied project, database, space or page location and what each governs
- **AND** the project links to the source map rather than duplicating source inventories
- **AND** missing locations or conflicting authority remain explicit unknowns until resolved
- **AND** local project summaries do not supersede externally authoritative information

#### Scenario: Project is local-only
- **WHEN** no external source is relevant or the owner skips source discovery
- **THEN** onboarding uses any available local-canonical context and continues without an account or connector

### Requirement: Source access validation is scoped and honest
If the owner chooses source discovery, onboarding SHALL make minimal validation an option for supplied sources and perform it with available tools only after explicit source-specific authorization. It MUST distinguish not checked, accessible, inaccessible and no suitable tool, report actual check dates and limits, and never treat access success as proof of freshness.

#### Scenario: Source is authorized and readable
- **WHEN** the owner explicitly authorizes a read check of a supplied source and a suitable tool is available
- **THEN** the agent performs the smallest useful read against that resource without broad account searches
- **AND** reports accessible only if that specific resource was read successfully
- **AND** proposes a dated result scoped to that resource without advancing project verification or synchronization dates solely from the check

#### Scenario: Authorization has not been granted
- **WHEN** the owner supplies a source location without authorizing access
- **THEN** the agent leaves it unchecked, labels it as such if proposing a source map, and only attempts access after separate authorization
- **AND** mentioning a location during the personal introduction does not itself start source discovery

#### Scenario: Validation cannot succeed
- **WHEN** an authorized check fails or no suitable tool is available
- **THEN** the agent reports inaccessible with the observed limitation or no suitable tool, respectively
- **AND** offers supplied redacted material or a local-only path without installing software, configuring accounts, requesting credentials or implying a mandatory connector

#### Scenario: Successful response is only a login page
- **WHEN** a source check returns a login page, service homepage or other response that does not establish access to the intended resource
- **THEN** the agent does not label the resource accessible merely from a successful transport response
- **AND** reports the observed limitation and stops rather than initiating authentication or connection setup

### Requirement: Approval and completion remain owner-controlled
The agent SHALL suggest finishing once there is a useful starting point, summarize verified saves or their absence, and explain how to request a later session audit. The owner MUST be able to finish or continue without a project or minimum profile. Recording completion in the existing flag MUST be specifically authorized and subject to host rules; ordinary work MUST NOT depend on the flag.

#### Scenario: Offer to finish and explain later capture
- **WHEN** enough context exists to get started
- **THEN** the agent suggests finishing, summarizes only verified saved context or says nothing was confirmed saved, and explains that future conversations can add context
- **AND** it introduces “Audit this session” as a user-triggered review and approval workflow without running or scheduling anything
- **AND** if the owner chooses to continue, it continues without setting the flag

#### Scenario: Review and finish
- **WHEN** the owner chooses to finish with little or no personal context, no project, or capture declined
- **THEN** the agent accepts conversational completion and, if authorized for the explicit `onboarding_confirmed: true` edit in `resources/setup-state.md`, records it and reports the verified outcome
- **AND** any pending review-first proposals remain unapplied unless individually or jointly approved within their exact scope; finishing does not approve them
- **AND** a bare request to finish does not itself authorize the file edit; if approval or access is missing, denied or fails, the agent does not claim the flag was saved
- **AND** true, false or missing state never blocks ordinary tasks or prevents revisiting setup

#### Scenario: Existing private vault is resumed
- **WHEN** onboarding is resumed with existing profile or source information
- **THEN** the agent asks only for relevant gaps, preserves personal content and checks the explicit completion flag rather than detecting placeholder strings
- **AND** neither missing optional information nor unavailable sources blocks unrelated tasks

#### Scenario: Completion state is already true, missing or ambiguous
- **WHEN** the owner finishes and the state file already contains the true marker, is missing or inaccessible, or has a malformed or duplicate marker
- **THEN** a verified true marker needs no write; otherwise the agent reports completion of the conversation separately from the uncertain or unrecorded file state
- **AND** ordinary completion approval does not authorize creating a missing file, normalizing ambiguous markers, or rewriting unrelated content; a safe repair needs a separate exact proposal and approval

#### Scenario: An existing false marker is recorded as true
- **WHEN** the owner authorizes recording completion and the agent can safely edit exactly one valid false marker in the body of `resources/setup-state.md`
- **THEN** the agent changes that marker to true, records the actual resource edit date and leaves unrelated content unchanged
- **AND** it reports the flag as recorded only after verifying the resulting file

### Requirement: Resume uses relevant context and preserves choices
Onboarding SHALL consult accessible existing profile, voice, working-habit and setup files, plus selected project or source context only when relevant. It MUST avoid whole-vault scans, ask about material contradictions rather than silently replacing preferences, and never infer approval to save a conversational correction.

#### Scenario: Existing preferences conflict with a new answer
- **WHEN** an existing voice preference conflicts materially with a new answer
- **THEN** the agent asks whether the new preference is task-specific or a proposed durable change
- **AND** preserves existing saved text until the owner approves an exact revision

#### Scenario: Owner returns after pausing
- **WHEN** the owner resumes onboarding
- **THEN** the agent reuses relevant saved and available conversational answers instead of restarting the questionnaire
- **AND** asks only for relevant gaps without scanning unrelated vault pages and obtains fresh opt-in before resuming incremental writes
