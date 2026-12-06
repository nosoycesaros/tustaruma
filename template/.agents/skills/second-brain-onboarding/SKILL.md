---
name: second-brain-onboarding
description: "Personalize a private Tustaruma vault around life, career and projects, with optional professional context."
---

# Onboarding interview

## Before collecting information

Confirm this is a PRIVATE vault separate from the public template. Read root instructions and schema. Verify file access; if unavailable, offer a manual edit checklist. Read the explicit `onboarding_confirmed` flag in `resources/setup-state.md`; do not detect onboarding state from placeholder strings. A false/missing flag does not block ordinary work. No plugin, account, connector or scheduler is required. Do not install or connect anything during onboarding.

Ask a small number of questions at a time. Skip optional fields, keep unknowns explicit and never invent a profile. Do not require sensitive samples or details about other people.

## 1. Personal context

Ask what name to use, what they want help with, their current interests or commitments, and what should stay out of the vault. Offer optional career context only if relevant. Propose a short `resources/me.md`; an owner people page is optional. Do not require an employer, title, manager or team.

## 2. Goals and responsibilities

Ask for one to three priorities across life, career, learning or creative work. Clarify next steps and any commitments shared with others. Propose `wiki/role/priorities.md` and relevant responsibilities. Keep local-canonical by default. External sources and decision-rights tables are optional, not default mirrors or corporate checklists.

## 3. Voice and working preferences

Ask about tone, languages, desired detail and communication boundaries. Redacted writing samples are optional; do not request private messages merely to fill a quota. Propose `resources/voice-principles.md`, audience styles if needed, and `resources/ways-of-working.md`. Record only actually enabled access, not hypothetical connectors.

## 4. One useful project

Choose a project such as study, home planning, career exploration or creative work. Follow `second-brain-scaffold`: clarify only missing scope, outcome, sources and ownership. Create a workstation only if it solves a real routing need; it is not required for every interest. Create people or board pages only when useful and approved.

## 5. Finish

After each round show numbered exact file changes and wait for approval before writing. Add new wiki pages to the index and one log entry per approved batch. Replace dates only in touched fields whose meaning is established; do not replace verification dates blindly.

Ask the owner to confirm the minimal setup. Only after that confirmation, propose setting `onboarding_confirmed: true` in `resources/setup-state.md`; optional fields may remain blank. Report saved changes, skipped questions and any remaining placeholders that affect use. Offer a local task or owner-triggered audit next. Do not recommend connecting accounts or scheduling tasks as prerequisites. Incomplete optional fields do not mean setup failed.

Never store credentials, passwords, access tokens or recovery codes in the vault, even if supplied in source material. Redact secrets and minimize sensitive personal or third-party details.
