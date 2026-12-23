---
name: ghosts:slop-shaking
description: Use when the user asks to remove slop, mentions $slop-shaking, or asks whether code, documents, presentations, HTML, or UI contain unnecessary content, structure, or complexity.
---

Review the artifact or change specified by the user; otherwise use the work being discussed. Identify its audience, purpose, and intended behavior or message. For code, inspect callers and tests. For documents and presentations, inspect the surrounding narrative and rendered layout when available. For HTML and UI, inspect the rendered surface and relevant user flows when available; state when visual or interaction checks are unavailable.

Reduce the total effort required to understand, use, and maintain the artifact across the whole task. Consider reading, reasoning, navigation, interaction, and coordination costs. Preserve necessary behavior, meaning, discoverability, accessibility, error prevention and recovery, and meaningful risk coverage. Keep useful repetition when it saves people from remembering or looking up information.

Give one general subagent the artifact, relevant context, and this prompt. Use only the checks relevant to the artifact:

```text
Review the artifact or change read-only:

For each cleanup candidate, ask what need the element serves or what credible failure it prevents. What would become harder, ambiguous, or unsafe without it? Consider removal, consolidation, reuse, better defaults, or progressive disclosure. Compare the whole task before and after: does the change reduce effort or shift it to callers, readers, users, or maintainers? Account for any new abstractions, indirection, configuration, or implicit behavior. Do not force every artifact through every checklist or invent findings to justify a cleanup.

For code:
- Any function or method docstring or TSDoc summaries that narrate internal steps or enumerate permissions, side effects, and error handling instead of stating the function's purpose in domain terms? Reduce these to a concise statement of what the function accomplishes, usually one sentence. Prefer summaries that remain accurate as fields or conditions are added, provided the function's purpose stays the same. Preserve contract details separately only when callers need them to use the function correctly.
- Any low-value, duplicate, implementation-shaped, or one-off tests—including those that only recheck documented dependency guarantees—that can be removed or combined without losing meaningful behavior, edge-case, or risk coverage? Any tests for hypothetical concurrency or timing risks without a credible execution path or meaningful failure impact?
- Any behavior already protected by existing tests beyond the diff, including through public entrypoints? Search and compare scenarios and assertions, not names alone; cite the tests and assertions that retain protection when recommending removal or consolidation. Could an existing case or suite be extended instead of adding a separate test, while preserving distinct behavior or regression coverage?
- Any unnecessary variables or intermediate state that can be omitted, inlined, or reused without obscuring intent?
- Any shallow modules whose interfaces demand too much knowledge for the functionality they provide? Compare actual call sites. Could removing a wrapper, reusing existing code or standard features, or combining related operations into a deep module simplify callers? Look for state, lifecycle, ordering, or retry details the module could hide behind a simple interface while preserving choices callers need to make.

For documents and presentations:
- Any headings, subheadings, sections, introductions, conclusions, summaries, or footers that repeat information or add structure without helping readers navigate or understand?
- Any exhaustive details, boilerplate, or explanations that do not support the audience's purpose? Can they be removed, combined, or moved to a reference or appendix without making the main material harder to use?
- Any slides or visual elements that duplicate a message, compete with the main point, or fragment a coherent explanation? Preserve necessary evidence, citations, and useful context.

For HTML and UI:
- Any cards, containers, borders, badges, labels, helper text, buttons, or repeated instructions that add visual or cognitive burden without helping the user complete a task?
- Any unnecessary options, implementation details, or intermediate states exposed to users? Can sensible defaults, existing controls, or progressive disclosure simplify the flow without adding excessive clicks or hiding important choices?
- Does each proposed removal preserve discoverability, navigation, accessibility, feedback, and recovery from errors? Judge the whole flow, not just how sparse one screen looks.

Report findings with locations, evidence, and the smallest useful cleanup. Say when no useful cleanup is found.
```

After the subagent responds, apply the smallest changes that provide a net benefit within the requested scope by default. Do not skip a cleanup merely because its benefit is small or a hypothetical risk exists. Do not reverse a previous cleanup without new evidence or a concrete regression. If a credible concern remains unresolved, investigate it or mark the cleanup `BLOCKED`.

Check the combined effect of all changes. Confirm that any information, controls, or tests relied on to justify a removal still serve that purpose after the other changes. For code, verify affected behavior; for documents and presentations, check meaning and layout; for HTML and UI, check affected flows and rendered states when available. If asked for review only, report without editing. Leave the artifact unchanged when no useful cleanup remains.

Report in the user's language. For a small cleanup, briefly explain what was removed or combined, why, and how it was checked. Mention rejected suggestions only when their tradeoff helps explain the outcome. If there are no findings, say so.

For multiple findings that benefit from comparison, or when the user requests a structured report, use the format below. Use `PROPOSED` for review-only findings, `BLOCKED` for unresolved cleanups, and `SKIP` for rejected suggestions worth explaining. Locations can be file lines, document sections, slide numbers, or UI screens and elements; use commit-pinned permalinks for GitHub targets.

```markdown
## Findings

### <APPLIED|PROPOSED|BLOCKED|SKIP> - <title>

- Location: <file and line, section, slide, or UI element>
- Kind: <test|variable|interface|content|structure|visual|interaction>
- Evidence / rule: <concrete evidence and the cleanup criterion>
- Change / reason: <what changed or is proposed, or why it was blocked or skipped>
```
