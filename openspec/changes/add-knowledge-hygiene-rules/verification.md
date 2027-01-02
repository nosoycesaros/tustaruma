# Verification

The five change artifacts came from `origin/feat/vault-rules-from-practice` at `ba5c41475340117e1831c45e74d43f7eaa4c9abe`. Implementation started from `origin/main` at `e6d1ad36028aa160f070c01d5f28058749d15e68`.

## Synthetic walkthrough

Exercised these cases in a fresh disposable copy with the three instruction files renamed. The walkthrough applied the written procedures manually with filesystem assertions; it did not run an agent host or test enforcement.

| Scenario | Observed result |
|---|---|
| Owner names one ledger; a nearby candidate also exists | Pass. The area declaration contained only the ledger link, resolved in the copy. The project with no named source retained *TBC*; schema and scaffold direct the agent to ask. Both fields are near the top. |
| Owner advises on a shared index | Pass. The example used a `tech/` ownership table with a different owner and `consults`; no area or seeded decision right. The scaffold requires confirmation before proposing an influence link. |
| Notes say “Sample Li”; the people page says “Sample Lee” | Pass. First-name search found the existing page. Following the confirmation branch in workspace/ingest, the example recorded the confirmed spelling there; no second page was created. |
| A draft still assigns work to Sample Lee after departure | Pass. The original page and draft link still resolved with `Status: left` on the page. Both refresh and audit say to flag it and propose an unknown owner or ask who took over; no draft edit was made. |
| Owner answers two of five questions | Pass. Three open items and their evidence-needed lines remained byte-for-byte unchanged. Workspace, ingest and the review template reject blanket remarks as answers to factual questions. |
| Four loose files, including a stale procedure copy | Pass. The comparison showed revision 1 in the copy versus revision 2 in the canonical fixture. All four files stayed unchanged without approval. The refresh table distinguishes copies, open topics, scratch and other; an inaccessible canonical source rules out proposing removal. |
| Approved rename of a synthetic wiki section | Pass. The checklist covers schema, taxonomy, routes, index and links. The fixture changed the corresponding references; the checked live link resolved, and the historical log prefix was preserved unchanged. |
| Owner asks about a weekly refresh | Pass. The guide provides an optional example bounded to named sections and sources, actual verification dates and report-only findings outside that scope. No schedule was created and the copy's personal rules did not adopt the contract. |

## Integrated payload and maintainer checks

- Root README checklist: **pass**. Matched the pre-change 59-file inventory and checked the bytes of all 45 unchanged files. The disposable copy preserved all file bytes and 39 directories, including hidden entries. All three destination-only renames matched the expected mapping. Maintainer files stayed outside the payload.
- Checked both instruction contexts, the Claude pointer, root and scoped references to personal rules, seven canonical skill and adapter pairs, and six adapter command targets. Checked 104 local link and instruction-reference occurrences, excluding documented examples. No host discovery or plugin installation was exercised.
- `cmp LICENSE template/LICENSE`: exit 0. `git diff --check`: exit 0.
- `bun install --frozen-lockfile` in the isolated task workspace: Bun 1.4.5 installed locked `fflate@0.8.2`. `bun test`: 9 passed, 0 failed, 224 assertions across 6 files.
- `openspec validate add-knowledge-hygiene-rules --strict`: `Change 'add-knowledge-hygiene-rules' is valid`.

No live vault, external source integration, onboarding, scheduler, or release publication was exercised. The checks establish payload structure and document consistency, not live agent compliance.
