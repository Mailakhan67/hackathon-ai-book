---
id: 0001
title: Update project constitution from prompt.txt
stage: constitution
date: 2025-12-05
surface: agent
model: gemini
feature: none
branch: master
user: evole
command: /sp.constitution Project: AI/Spec-Driven Book Creation using Docusa read: prompt.txt
labels: ["constitution", "update"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- .specify/memory/constitution.md
tests:
null
---

## Prompt

/sp.constitution Project: AI/Spec-Driven Book Creation using Docusa
read: prompt.txt

/sp.constitution

Project: AI/Spec-Driven Book Creation using Docusaurus, Claude Code, and Spec-Kit-Plus.
Goal: Produce, version, and deploy a spec-driven technical book to GitHub Pages.

Core principles:
- Spec-First: Every chapter must begin from an explicit spec file that defines goals, audience, length, and examples.
- Consistency: Uniform tone, structure, formatting, and code-style across the book.
- Clarity: Explain technical terms simply; assume readers are developers with basic AI/programming knowledge.
- Traceability: Every content piece must reference the spec lines it implements; store prompts and revisions in memory/.
- Iteration: Use Claude Code for generation and perform at least 2 edit passes (draft → revise → finalize).
- Modularity: Chapters are independent modules with learning objectives, examples, and exercises.
- Transparency: Save prompt history, model outputs, and final edits in Spec-Kit-Plus format.

Key standards:
- Output format: Docusaurus-compatible Markdown.
- Chapter structure:
  - Title (H1), learning objectives, 3–6 subheadings (H2/H3), runnable or explanatory code blocks, summary, "what to practice" exercise(s).
  - Each chapter must include a "Spec reference" block listing spec section(s) satisfied.
- Code: Use fenced code blocks; prefer runnable minimal examples; include language tag (js, py, sh, etc.).
- Metadata: For every generated file provide JSON wrapper:
  {
    "filename": "NN-chapter-slug.md",
    "title": "Chapter Title",
    "sidebar_label": "Chapter Title",
    "spec_reference": ["spec:section-id", "..."],
    "content": "<cleaned Markdown>"
  }
- Documentation: Save the prompt used, raw model response, and final cleaned markdown under memory/prompts/ with timestamped filenames.
- Terminology: Provide brief definition on first use; add a glossary entry if term recurs.

Constraints:
- Book size: 8–12 chapters total.
- Chapter length: 800–1500 words each.
- Visuals: At least one conceptual diagram description or ASCII/mermaid diagram per chapter (if image not available).
- Spec files: Maintain specs/ directory; each chapter must have a corresponding specs/NN-chapter-spec.md before generation.
- Tooling: Use Spec-Kit-Plus layout (specs/, memory/, protocols/). Primary generation via Claude Code; store outputs for reproducibility.
- Build & Deploy:
  - Docusaurus must build locally with `npm run build`.
  - Deployable to GitHub Pages via `npm run deploy` or GitHub Actions.
- Quality checks: Perform spelling/grammar check and run a basic code-snippet validation (lint or run if feasible).

Success criteria:
- All chapters map to spec entries and include spec_reference.
- Book builds without errors and is deployed to GitHub Pages (working sidebar + navigation).
- Prompt history and final artifacts saved in the repo under memory/ and specs/.
- Consistent style, no internal contradictions, exercises present in each chapter.

Failure modes (what to avoid):
- Generating chapter content without a pre-existing spec file.
- Missing metadata JSON wrapper.
- Untracked prompt history or missing memory/ entries.
- Non-runnable code blocks without clear disclaimers.

Quick instructions for Gemini CLI consumer:
1. Verify a `specs/NN-chapter-spec.md` exists for the target chapter.
2. Send this constitution as system/context before generation.
3. For each chapter generation request, pass the spec excerpt and ask for the JSON wrapper output format exactly as described.
4. Save the returned prompt, raw output, and final cleaned markdown into the repo under memory/ and docs/ respectively.

End of /sp.constitution

## Response snapshot

Updated project constitution to version 1.0.0 with principles, standards, constraints, and governance from `prompt.txt`.

## Outcome

- ✅ Impact: Successfully updated project constitution.
- 🧪 Tests: No automated tests were run for this change.
- 📁 Files: Modified .specify/memory/constitution.md
- 🔁 Next prompts: Review the updated constitution and proceed with project development.
- 🧠 Reflection: Initial constitution successfully generated and applied based on detailed user input. Future iterations should aim to automatically extract project details and principles more robustly.

## Evaluation notes (flywheel)

- Failure modes observed: N/A
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
