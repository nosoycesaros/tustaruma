# Proposal

## Why

Onboarding currently leads with goals and file completion rather than a quick useful result, risking an administrative interview for prosumers. External source locations have a home in the vault, but onboarding does not explicitly map their authority or distinguish recorded locations from validated access.

## What Changes

- Introduce progressive, task-first onboarding: minimal profile and voice, recurring projects and working habits, and one selected project, with optional source discovery. Default to one focused question per turn, reuse answers, and support skipping, existing defaults and pause/resume.
- Offer an unsaved useful result as soon as context permits, without gating it on file writes, source checks or completion. Voice examples are optional illustrations, not inferred personal preferences.
- Record relevant source locations and information ownership; offer explicitly authorized, narrowly scoped read-access checks using already available access, with enumerated batch authorization, honest resource-level results and local-only fallback.
- Distinguish owner-reported context, verified content and access checks; handle login pages, untrusted source instructions and conflicting existing preferences without manufacturing confidence or expanding access.
- Preserve approval before durable writes, optional fields, explicit onboarding confirmation, privacy boundaries and integration-free use.
- **BREAKING**: Standardize all seven distributed skill names with a `tustaruma-` prefix, updating canonical directories, frontmatter, adapters, commands and maintained references. Old skill paths are not retained as duplicate procedures.
- Explain manual adoption of renamed skills in existing private vaults; do not modify any external vault or introduce migration tooling.

## Capabilities

### New Capabilities

- `vault-onboarding`: Adaptive private-vault personalization, recurring-work discovery, source authority mapping and scoped access validation.

### Modified Capabilities

- `template-distribution`: Replace the seven old skill names with branded canonical names and align optional adapter delegation and documentation.

## Impact

- Payload onboarding instructions, `START-HERE.md`, `GUIDE.md`, resource seeds, systems-of-record seed and relevant project/source guidance.
- All seven canonical skill directories/frontmatter and optional adapter skill directories/frontmatter; skill references in commands and other maintained documentation, including the root verification checklist.
- Existing consumers of old skill paths must manually reconcile references after backing up their private vaults. Maintainer OpenSpec skills and historical archived changes are outside the rename scope.
- No executable CLI, connector implementation, account setup, automatic synchronization, scheduling or dependency additions. Source access checks are agent instructions, not a technical access-control mechanism.
