# Proposal

## Why

First-run testing exposed an unclear filesystem prerequisite, repeated private-vault confirmation, a setup conversation that drifted into project advice, and useful context that was never saved. Onboarding should help the owner establish just enough personal context to get started, with a clear choice about what is saved and when to stop.

## What Changes

- Explain the file-capable agent path and the independent Markdown/text-editor path before users choose one. Present host names as examples, not compatibility claims.
- Reuse evidence of an already verified private destination and active instruction context. Stop or ask a focused question when the boundary is not established.
- Make initial setup an adaptive introduction to the person, with projects and integrations optional. Answer configuration questions directly and let the owner skip, pause or switch to ordinary work.
- Offer explicit scoped consent for incremental capture of ordinary personal context, or review-first and no-capture alternatives. Preserve host approvals, sensitive-data controls and separate permissions for other writes and actions.
- Keep the latest bootstrap compatible with older and mixed destination instructions without enabling newer permissions, rewriting old releases or bypassing local rules.
- Finish on the owner's terms without a minimum profile or project. Report what actually persisted, offer to record completion using the existing flag, and explain how to request a session audit without starting one.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `template-distribution`: Clearly distinguish the guided and manual paths and align the verified creation handoff with the onboarding consent model.
- `repository-agent-context`: Make the maintained private-vault rules explicitly support the same bounded onboarding authorization as the skill, without changing contributor context or ordinary write rules.
- `vault-onboarding`: Define a person-first conversation, private-context checks, incremental capture and its limits, configuration answers, and owner-controlled completion.

## Impact

Affects the repository README and bootstrap prompt, the canonical vault rules and onboarding skill, voice/working-habit seed guidance, setup-state guidance, and vault-facing docs and prompts. Update the existing bootstrap walkthrough. Verify thin adapters, ordinary workflows and session audit for consistency; do not broaden them. No new runtime, dependency, installer, CLI, state key or integration. Existing private vault updates stay manual. This change applies only to blank-template guidance; it does not modify or validate behavior in a private vault or authorize publication.
