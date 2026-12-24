---
name: ghosts:code-review
description: Use only when the user explicitly requests a code review or invokes this skill. Do not trigger for implementation, debugging, refactoring, or routine verification requests. Performs a broad, read-only code review using general agents and complete result synthesis.
---

Review the change read-only; the main agent may write pending PR comments only through the follow-up below. Use one general subagent by default. Give each the change context, the common instructions below, and its assigned question blocks. Do not add roles, review commands, or extra prompts.

Before assigning questions, the main agent identifies the key assumptions the change depends on, the affected boundaries, and 1–2 canonical same-layer sibling files (preferring recently updated, non-deprecated peers), shares them in the common context for all reviewers, and uses them to guide its own verification in proportion to risk.

Consider every question below. Mark irrelevant questions `N/A — <reason>`. The main agent answers each applicable question. Assign applicable questions once across the selected subagents without overlap.

Common instructions:

```text
Review the change read-only. Use both passes. Start with the first as the main agent and the second as a subagent.
1. Follow each user-visible promise through real wiring, defaults and optional dependencies to the observable result. Try to break it with a specific sequence of inputs or events. Check for apparent success without the promised effect.
2. Walk the diff file by file, starting with tests and documentation. What behavior does each example or assertion actually guarantee? Compare every changed operation with a complete peer across layers. Account for omitted steps and untouched callers, including partial features. Check smaller independent issues even after finding a blocker.

Write findings and summaries using ISO 24495-1:2023 Plain Language principles.

AI-generated changes can overcomplicate simple problems; question whether added code or tests are needed at all, and consider omission before adding another layer.

Give the smallest counterexample, evidence, impact and fix. Cite the responsible line and the caller that exposes it. For a test gap, cite the production line and the exact test that misses it. If nothing is actionable, list the paths verified.
```

Question blocks:

```text
- What invariant must hold after the change? Trace a realistic input or event sequence that could violate it and identify the observable result.
- For shared state, trace readers and writers across threads or callbacks. What guarantees thread confinement or a happens-before relationship? Check whether scheduling is mistaken for completion.
- On failure, timeout or cancellation, what was committed, what still runs and who releases resources? Check atomicity, retry idempotency and whether callers and operators can distinguish failure from an empty result.
- Which work or retained state grows with input, history or repeated calls despite apparent limits?
- Any security issues—such as missing authentication/authorization (ownership/role checks) or unvalidated input crossing trust boundaries?
```

```text
- Trace each field or option through the public interface, producers, storage and consumers. Identify fixed defaults the caller cannot override, write-only data and results recomputed differently. Replay old data through the first update after rollout. Could an absent field look like a real change?
- For each operation, compare the interface, implementation, lifecycle hooks and invariants of related operations. When work is deferred, distinguish missing future functionality from an existing public path or test that claims to support it.
- Trace concrete failure paths beyond the diff, including transitive dependencies. Compare alternate entrypoints and implementations of the same contract. Check interacting options where their combination changes behavior.
- At format boundaries, compare valid, missing, zero, partial, and out-of-range values. Trace units, precision, and round trips through readers and writers. Distinguish absent data from errors.
- Check pinned dependencies and local patches. Compare new syntax, APIs, and packaging against the minimum supported runtime and platform variants, including fallbacks.
```

```text
- Any design or API issues from the intended caller’s perspective, using outside-in and deep-module perspectives?
- Does the module expose internal collaboration methods or make callers manage state, lifecycle, ordering, or other hidden obligations?
- Any awkward call sites, leaky abstractions, circular dependencies, or dependency-direction issues?
- Any unjustified departures from patterns used by same-layer sibling files (including other domains beyond the diff) or nearby code—such as naming suffixes, dependency wiring, metadata, idioms, error handling, abstraction level, or comment/log tone? Inspect the shared canonical siblings (or 1–2 recently updated, non-deprecated peers in the same horizontal layer) to verify, and report confirmed convention drift as `P4` or `P5` rather than omitting it unless there is a concrete reason to differ.
- Does the change patch a symptom (such as swallowing errors, defensive null checks, or retry/timing workarounds) instead of addressing the root cause, leave identical bugs or inconsistencies in sibling code paths, or introduce hidden ordering, shared-state, or external assumptions that increase future change risk?
```

```text
- Do names, examples and help text still describe the behavior precisely? Any unnecessary variables or intermediate state?
- Any unnecessary interfaces or abstractions?
- Could omission, standard features, existing code reuse, a different design, or clearer naming solve the problem more simply?
- Any docstrings, comments, or descriptions coupled to implementation details (`how`) or implicit context (such as caller assumptions, prior changes, or internal collaborators) that will break when the implementation changes?
```

```text
- For each changed behavior, find the assertion that would fail if it broke. Include unchanged tests. Check both sides of boundaries, invalid inputs, state copied or restored and integration through real callers. Which negative and multi-item cases do peer tests cover?
- Compare each test name with its setup and assertions. Could a no-op, overbroad update or wrong field pass because of empty initial state, a single example or correlated values? Give a concrete regression and the smallest distinguishing assertion. Check brittle mocks and tautologies.
- Any `if` statements or conditional expressions in tests, including setup, helpers, and assertions? Flag each; require separate cases or parameterization with inputs and expected outcomes defined before execution.
- Any tests that only recheck declared configuration or documented dependency behavior? Do not request or retain them; require a credible application-specific regression and an observable outcome.
- Any one-off checks kept as permanent tests, or concurrency or timing tests without a credible execution path and meaningful failure impact?
- Any redundant or low-signal tests whose costs outweigh their added confidence? Compare scenarios and assertions with existing tests beyond the diff, including public entrypoints. Prefer removal, consolidation, or extending an existing case when meaningful behavior, edge-case, and risk coverage is preserved.
```

After all agents respond and before synthesizing the final findings, triage every candidate point through this question: `Does this feedback identify a real, evidenced issue, or is it false, unsupported, duplicate, contradicted, out of scope, or counterproductive (adding unnecessary complexity)?` Judge the feedback itself, not only whether another agent made the same point. Do not omit any candidate point. Assign `P1` through `P5` for every real, evidenced issue—do not label a real issue `SKIP` merely because its priority is low or it is a nitpick; assign `P4` or `P5` instead. Assign `SKIP` only when the candidate is not a real issue to act on (false, unsupported, duplicate, contradicted, out of scope, or counterproductive). `SKIP` never means remove the item: every candidate must remain in `Findings` with its priority and the reason for that judgment.

- Lead with the highest-impact verified failures. Group by the change the author can make. Include the regression test with the defect it would catch. Combine related cases that extend the same test, preserving each failing example and location. Keep independent fixes and SKIP decisions separate.
- Write in the user's language.
- Assess coverage independently of the number of findings. Revisit unexamined changes and missing cases in peer workflows. State what remains unverified and why.
- If a GitHub URL is supplied, use a bare, commit-pinned `blob` permalink with the smallest relevant line range in each `Location`.
- Otherwise, use repository-relative paths.
- `P1` major, `P2` actionable, `P3` low-priority, `P4` minor, and `P5` nitpick.

```markdown
## Findings

### <P1|P2|P3|P4|P5|SKIP> - <title>

- Location: [path/to/file.ext](path/to/file.ext:Lx)
- Kind: bug|performance|security|design|test|simplification|other
- Triage: <priority> — <why this feedback received this priority, including why it is invalid, unsupported, or counterproductive when priority is `SKIP`>
- Evidence: <why this matters>
- Impact: <concrete consequence of the issue, or convention drift / maintenance friction for P4–P5 items>
- Suggested fix: <what to change and how it addresses the issue>

## Review Summary

- Agents used: `<n>`
- Verdict: `no blocking findings|findings require attention|manual review still required`
```

For GitHub-linked reviews, make `Location` a bare GitHub permalink, for example: `- Location: https://github.com/acme/project/blob/0123abc/src/parser.ts#L42-L48`.

If there are no actionable findings, say so while retaining every candidate in `Findings` with `SKIP` priority and its reason.
Omit `Suggested fix` for `SKIP` items.

## Optional pending PR comments

If a PR link is supplied and actionable findings remain, show the review first and ask whether to save non-`SKIP` findings as pending inline comments. Skip the question if already requested; otherwise wait for approval.

Add one comment per finding at the smallest relevant diff range, checking for changed code and duplicate pending comments. Leave findings that cannot be anchored in chat. Keep the review unsubmitted and report what was saved; do not fall back to published comments.

Use the four fields below as a concise summary. Before saving, compare the draft with the discussion and the latest diff. If the summary loses context a reviewer needs, **append it below the four bullets** in the same comment. Omit the extra section when the summary stands on its own.

Preserve relevant examples developed in chat in that section, even when the summary states their conclusion. For example, if a Mermaid diagram showed how two requests finish out of order, include the diagram below the bullets even if Evidence already mentions the race. Keep code snippets and Mermaid diagrams in language-tagged fences, tables as tables, and traces as steps. For prose, explain the key reasoning in your own words for someone who missed the discussion. Leave out superseded drafts and chat transcripts.

Use the user's language, including `AI Review` in every comment heading (for example, `AI 리뷰` in Korean):

```markdown
### AI Review · <P1|P2|P3|P4|P5> · <title>

- **Kind:** <bug|performance|security|design|test|simplification|other>
- **Evidence:** <observed behavior or code evidence, including the conditions that trigger the issue>
- **Impact:** <concrete consequence and who or what is affected>
- **Suggested fix:** <what to change and how it addresses the issue>

#### <descriptive heading for the additional context, if needed>

<relevant snippet, diagram, table, walkthrough, or explanation from the discussion>
```
