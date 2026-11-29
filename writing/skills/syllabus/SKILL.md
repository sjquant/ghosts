---
name: ghosts:syllabus
description: Build a source-backed learning syllabus for a book, course, or topic, structured so each module can be studied step by step with /teach-me.
disable-model-invocation: true
---

Build a structured, source-backed learning syllabus for a book, technology, or domain in the user's language.

## 1. Ground in authoritative sources

Before outlining, inspect reliable primary sources—such as the book's actual table of contents, official documentation, or established university/industry curricula. Do not invent chapters, claims, or references; list the consulted sources at the end.

If the target scope, current background, or goal (e.g., quick intuition vs. deep mastery) is unclear enough to change the structure, ask 1–2 brief clarifying questions first; otherwise proceed directly.

## 2. Design a dependency-ordered syllabus

Do not just mirror a book's printed table of contents. Design the path using backward design, threshold concepts, and a spiral progression:

- **Start from outcomes & skip what's known**: tailor the starting point to the learner's background, skipping foundational modules they already know, and define what each module enables them to decide or build.
- **Order by prerequisite graph & spiral**: sequence modules so earlier concepts unlock later ones—building core intuition first before revisiting deeper tradeoffs and edge cases.
- **Prioritize threshold concepts**: rather than covering every section equally, focus `/teach-me` recommendations on the gateway concepts that unlock the rest of the module.

For each module, include:

- **Core question / outcome**: the concrete problem this module answers or enables.
- **Why now**: how it unlocks or builds on adjacent modules (omit for module 1).
- **Primary reading / reference**: the specific chapter, doc section, or paper to anchor on.
- **Learn with `/teach-me`**: 1–3 focused threshold-concept prompts ready to pass directly to `/teach-me` (e.g., `/teach-me <topic>`).

Present the syllabus directly in chat using [templates/output.md](templates/output.md) (save to a file only if the user asks).
