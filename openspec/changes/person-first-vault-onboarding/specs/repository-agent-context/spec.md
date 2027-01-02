# Spec Delta

## ADDED Requirements

### Requirement: Maintained entry points agree on onboarding authorization

The maintained private-vault rules SHALL explicitly permit the bounded onboarding capture defined in `vault-onboarding` and retain the normal exact-change approval rule outside that scope, including the existing specific-edit authorization route. Maintained prompts, documentation and adapters MUST NOT contradict the canonical procedure or grant additional permissions.

#### Scenario: An in-scope onboarding write is authorized
- **WHEN** an owner explicitly opts into bounded incremental capture in the active private vault and the host and applicable owner rules permit the write
- **THEN** the canonical root rules, onboarding skill and maintained setup prompts agree that separate exact-text approval is not needed for that write
- **AND** the same routes require the normal approval process for writes outside scope and honor stricter host or owner requirements

#### Scenario: Ordinary work and session audit retain their permissions
- **WHEN** the owner leaves onboarding for an ordinary task or explicitly requests a session audit
- **THEN** onboarding consent does not authorize either workflow's writes
- **AND** an audit follows its canonical exact-proposal and explicit-approval process regardless of the onboarding choice

#### Scenario: A local instruction is stricter or unavailable
- **WHEN** the installed root rules and skill do not both support the grant, a relevant owner rules file cannot be checked, or a pasted host instruction expressly requires exact review
- **THEN** the agent does not use incremental consent to write
- **AND** it uses exact review only when applicable rules are known and the rules and host permit it; an unreadable applicable rule means no write until clarified
- **AND** a setup prompt, adapter, blank seed or positive completion flag never supplies missing authority
