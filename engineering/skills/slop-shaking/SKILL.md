---
name: ghosts:slop-shaking
description: Use when the user asks to remove slop, mentions $slop-shaking, or asks whether code, documents, presentations, HTML, or UI contain unnecessary content, structure, or complexity.
---

Review the artifact or change specified by the user; otherwise use the work being discussed. Identify its audience, purpose, and intended behavior or message. For code, inspect callers and tests. For documents and presentations, inspect the surrounding narrative and rendered layout when available. For HTML and UI, inspect the rendered surface and relevant user flows when available; state when visual or interaction checks are unavailable.

Minimize extraneous cognitive load and interaction cost across the whole task. Preserve behavior, meaning, accessibility, and protection against credible failures.

Give one general subagent the artifact, relevant context, and this prompt. Use only the checks relevant to the artifact:

```text
Review the artifact or change read-only. Check each applicable bullet independently before prioritizing. Revisit unchecked areas, then report all distinct, evidenced simplifications. Report incidental correctness issues separately.

What need does each candidate serve? What becomes harder, ambiguous, or unsafe if removed? Compare total effort before and after, including maintenance. Check whether new abstractions, configuration, or implicit behavior shift work to callers, readers, users, or maintainers. Keep useful redundancy that supports recognition over recall.

For code:
- Docstrings and TSDoc: summarize domain intent, usually in one sentence that survives implementation changes. Keep caller-required contract details separate.
- Fault detection: look for tests that manipulate private state when a public action would suffice. Question repeated dependency guarantees, and timing scenarios without a credible failure path or meaningful impact.
- Before deleting or merging tests, compare scenarios and assertions beyond the diff, including public entrypoints. Cite surviving assertions that catch the same regressions and edge cases. Consider extending an existing case.
- Accidental complexity and speculative generality (YAGNI): can deletion, reuse, or standard features meet current needs? Verify callers before removing dead code, options, or compatibility paths.
- Redundant defensive programming: check upstream types and guarantees for obsolete fallbacks, guards, and conversions inherited from earlier implementations.
- Standard library reuse: check whether built-ins can replace handwritten algorithms while preserving edge cases.
- Knowledge duplication (DRY): compare producers with validators and consumers for independently encoded rules that must change together. Leave coincidentally similar logic independent.
- Redundant work: trace loops for repeated parsing, traversal, and conversions. Trace writes for values removed or overwritten before use. Simplify only if intent stays clear.
- Shallow modules, information leakage, and temporal coupling: trace a complete task from callers, including documented workflows. Where must they coordinate state, lifecycle, ordering, or retries themselves? Could removing a wrapper, reusing standard features, or combining operations into a deep module simplify callers while preserving their decisions?

For documents and presentations:
- Information hierarchy: compare headings, introductions, summaries, and adjacent slides. Merge repeated claims unless they aid navigation, recall, or a distinct teaching step. Check whether a prompt asks for an answer just given.
- Move secondary detail to an appendix only if readers can still evaluate the main claim. Preserve evidence, citations, and context.
- Check visual hierarchy for competing focal points or fragmented explanations. Compare diagrams with their text alternatives. Does each convey the evidence needed to follow the argument?

For HTML and UI:
- Check whether cards, badges, labels, helper text, or buttons duplicate a cue or compete with the main action.
- Try sensible defaults, existing controls, or progressive disclosure for secondary choices. Walk the full flow to check for extra steps or hidden decisions.
- Verify discoverability, navigation, accessibility, feedback, error prevention, and recovery after each proposed removal.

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
