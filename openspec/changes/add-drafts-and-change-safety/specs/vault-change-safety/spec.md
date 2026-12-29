# Spec Delta

## Purpose

Keep a long-lived private vault consistent while several agents and the owner edit it: preserve the owner's edits, propagate approved fact corrections, and keep one canonical home for vault rules.

## ADDED Requirements

### Requirement: Owner edits are preserved

Before editing an existing file, an agent SHALL re-read its current content and build on it, rather than writing from a version it read earlier in the session. When the vault uses version control, the agent SHALL check the file's uncommitted changes first, stage only the files it changed and record one change per approved batch. The payload MUST NOT require version control.

#### Scenario: Owner edited a file between turns
- **WHEN** the owner changes a file in an editor after the agent last read it, and then approves another edit
- **THEN** the agent applies the approved edit on top of the owner's current wording
- **AND** does not revert the owner's changes to match its earlier version

#### Scenario: Vault under version control has unrelated uncommitted work
- **WHEN** the agent records an approved batch and other files have uncommitted owner changes
- **THEN** the agent records only the files it changed and leaves the others untouched

#### Scenario: Vault without version control
- **WHEN** the private vault is a plain folder
- **THEN** the re-read rule still applies and no version-control step is suggested as required

### Requirement: Approved fact corrections are swept

After an approved correction to a fact, the agent SHALL search the vault for other occurrences of the old fact and for counts or enumerations the change affects, and SHALL include them in its proposal. Clear duplicates are fixed within the approved scope; occurrences that may legitimately differ are flagged, not edited. Historical log entries are not rewritten.

#### Scenario: A person's detail changes
- **WHEN** the owner approves correcting a fact about a person on their page
- **THEN** the agent finds the same fact in the profile, index, MEMORY logs and other pages and proposes the matching fixes
- **AND** leaves dated log entries as written, appending a correction where useful

#### Scenario: A count changes
- **WHEN** a change turns an enumerated list of three items into four
- **THEN** the agent searches for the count word and the list and flags each hit as fix or leave

### Requirement: One canonical home for vault rules

Vault rules SHALL live in the private vault (`AGENTS.md`, scoped `AGENTS.md`, `resources/personal-rules.md` and the canonical skills). Agent-specific configuration, host skills or system prompts SHOULD reference those files instead of copying them. When a copy is unavoidable, the agent SHALL compare it with the vault source before relying on it and propose aligning the copy rather than editing it piecemeal.

#### Scenario: Agent config duplicates a rule
- **WHEN** an agent finds a vault rule repeated in its own host configuration with different wording
- **THEN** it treats the vault file as authoritative, reports the divergence and proposes aligning or replacing the copy with a reference

#### Scenario: Owner states a new standing rule
- **WHEN** the owner states a rule during a session
- **THEN** the agent proposes saving it in the relevant vault rules file, not only in agent-specific memory
