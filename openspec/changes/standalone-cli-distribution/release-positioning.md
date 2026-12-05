# Proposed release positioning

Status: strategic recommendation and draft copy, not an approved launch or a claim that the standalone CLI is shipped. Prepared 2026-12-05. See [proposal.md](proposal.md), [design.md](design.md), and [tasks.md](tasks.md). This note is supporting context, not a fourth product capability.

## Recommendation

Position Tustaruma as **a personal knowledge workspace for the AI tools you already use**, not a new AI assistant or a more intelligent search engine. The product is the maintainable working relationship between a person, their knowledge, and their chosen agents. The CLI makes that workspace easier to create and evolve; it is not the reason users should care.

Primary first-beta audience: technically comfortable people already using file-capable agents and Markdown, who need continuity across projects or agents and are willing to maintain an explicit workspace. This is a proposed initial segment, not validated demand. Avoid pitching a terminal-first beta to everyone who wants effortless note-taking.

## What the repository supports versus what is planned

Existing template direction: readable Markdown, separate rules/current knowledge/event history, scoped workstations, portable workflow procedures, source/verification-date conventions, and explicit approval instructions. These are inspectable conventions, not a secure sandbox, a retrieval guarantee, or proof that arbitrary agents follow them.

Planned, not shipped: runtime-free CLI installation, release discovery, independent executable updates, packaged diagnostics, and a fully verified safe upgrade/recovery path. The first-commit foundation addresses the two known defects with regression tests; beta-wide validation and independent-review acceptance remain separate gates. Do not describe the beta as ready or upgrades as loss-proof before its acceptance gates pass.

## Comparison and honest advantages

| Offering/category | What its official material establishes | Tustaruma's plausible advantage or complementary role | Where not to claim superiority |
| --- | --- | --- | --- |
| Obsidian | Local Markdown vaults, other-editor access, linked knowledge, and optional additional capabilities. | An opinionated starting structure and procedures for agents: what to read, where facts and history belong, what requires approval, and how to maintain sources. It can live inside Obsidian rather than replace it. | Local files, ownership, portability, and linking are not unique to Tustaruma; Obsidian offers a mature editing experience. |
| Basic Memory | File-first Markdown, MCP-based AI read/write access, a secondary search/semantic graph index, local operation, and CLI tools. | A lighter procedural layer when an agent already has filesystem tools: no required MCP server or indexing service; stronger opinionation about life/project workstations, approval, and fact-versus-history maintenance. It could complement Basic Memory rather than displace it. | This is the closest overlap. Portable cross-agent memory and user-owned Markdown are already offered. Do not claim unique ownership, superior search, or that Basic Memory requires cloud hosting. |
| Khoj | A personal AI application with document/web answers, semantic retrieval, agents and automations, with cloud and self-hosted routes. | A smaller, inspectable workspace used through an existing agent rather than adopting another assistant service. Suitable when conventions and continuity matter more than an all-in-one application. | Khoj offers retrieval and application functionality this template does not. Do not claim feature parity, a better conversational experience, or universally greater privacy. |
| DIY folders and agent instruction files | A category, not an exhaustively audited competitor set. | Curated defaults, maintained procedures, onboarding, diagnostics, and eventually tested non-destructive template upgrades reduce ongoing design/maintenance effort. | Users with a good existing setup may not need Tustaruma. Templates and a CLI alone are easy to reproduce. |

These comparisons are architectural judgments, not benchmark results, exhaustive feature audits, evidence of absent competitor features, or legal/privacy certifications. A competing product can adopt similar conventions.

## The strongest credible differentiation

1. **Useful structure, not merely remembered text.** Distinguish rules, current facts, evidence freshness, and dated decisions. Show why the distinction improves a concrete task.
2. **Your existing agent, your readable workspace.** Reuse the same knowledge and procedures across compatible tools without requiring a new assistant application. Actual interoperability must be tested, not inferred from Markdown alone.
3. **Deliberate maintenance.** Explicit capture, source-aware answers, scoped context loading, and reviewed changes. Governance is an instructed workflow, not enforced authorization.
4. **An evolving system without treating personal knowledge as disposable.** Safe template updates are a meaningful future promise only after preservation and recovery are demonstrated.

None of these is a durable moat by itself. The early advantage must come from the quality of the integrated defaults and a maintained working experience. CLI packaging is expected distribution hygiene, not a differentiator.

## Narrative

**Problem:** Useful context accumulates in chats and notes, but agents still need repeated explanations of goals, decisions, sources, and how they should work. Adding another chat surface does not by itself establish a maintainable context practice.

**Point of view:** Keep the context separate from the assistant. Make both the knowledge and the rules for maintaining it readable and portable.

**Product:** Tustaruma is an opinionated Markdown workspace plus procedures for maintaining it with a chosen file-capable agent. It combines personal context, current knowledge, decision history, and scoped working rules.

**Promise:** Spend less effort re-establishing working context while retaining the ability to inspect and change what is recorded. This is a value hypothesis to test, not a quantified result.

**Boundary:** No magic memory, autonomous life management, guaranteed compliance, universal agent compatibility, or privacy independent of the selected agent and its data handling. No automatic ingestion of everything.

## Draft launch copy

Use only after release gates pass and edit claims to match the shipped beta:

> Most of the setup around an AI assistant is really about context: what matters to you, what you have already decided, where the reliable information lives, and how you want the work done.
>
> Tustaruma keeps that context in a workspace you can read and maintain. It separates current knowledge from decision history and gives a file-capable agent clear procedures for finding, capturing, and updating information.
>
> It is not another assistant. It is a Markdown-based starting point for working with the tools you already use, across personal projects, learning, and everyday decisions.
>
> The first beta is for people comfortable with local files and AI agents. Try it on one real project, inspect what it records, and tell me where it adds value or gets in the way.

After CLI acceptance, add a short installation demonstration. Do not lead with the installer or claim safe automated upgrades before they are verified.

## Release demonstration and smallest useful beta test

Demonstrate one real loop in a synthetic/public-safe workspace: initialize, capture a project decision with a source/date, resume in a fresh session or second tested agent, answer with the relevant evidence, draft without sending, then preview and resolve an upstream template conflict without altering personal notes. Show the resulting files, not only a polished conversation.

Proposed first cohort: five technically comfortable users, one active project each, one week. This is a recommendation, not an agreed recruitment commitment or schedule. Before starting, define success as: users can initialize without maintainer intervention; a later session uses useful recorded context without re-explanation; maintenance feels worth its effort; and customization survives the demonstrated upgrade/recovery exercise. Record failures and support burden rather than relying on signups or GitHub stars. If users value only the folder structure, simplify the product instead of expanding infrastructure.

## Sources and review limits

Official indexed documentation checked on 2026-12-05:

- OpenSpec installation: https://openspec.dev/docs/installation
- Obsidian data storage: https://obsidian.md/help/data-storage
- Basic Memory overview: https://docs.basicmemory.com/start-here/what-is-basic-memory
- Basic Memory architecture: https://docs.basicmemory.com/technical/technical-information
- Khoj overview: https://docs.khoj.dev/
- Khoj official repository: https://github.com/khoj-ai/khoj

Full-page extraction was unavailable through the configured backend; direct host retrieval failed DNS. Research used publisher-domain search results with substantive indexed documentation, not full-page or product runtime tests. No pricing, exhaustive comparative feature absence, or security guarantees were verified. Tustaruma assertions come from local README/rules/skills and the unimplemented change contract. Refresh external comparisons before publishing them.
