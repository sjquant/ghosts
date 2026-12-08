---
name: ghosts:code-review
description: Use only when the user explicitly requests a code review or invokes this skill. Do not trigger for implementation, debugging, refactoring, or routine verification requests. Performs a broad, read-only code review using general agents and complete result synthesis.
---

Review the change read-only; the main agent may write pending PR comments only through the follow-up below. Use two general subagents by default. Give each the change context, the common instructions below, and its assigned question blocks. Do not add roles, review commands, or extra prompts.

Before assigning questions, the main agent identifies the key assumptions the change depends on, the affected boundaries, and 1–2 canonical same-layer sibling files (preferring recently updated, non-deprecated peers), shares them in the common context for all reviewers, and uses them to guide its own verification in proportion to risk.

Consider every question below. Mark irrelevant questions `N/A — <reason>`. The main agent answers each applicable question. Assign applicable questions once across the selected subagents without overlap.

Common instructions:

```text
Review the change read-only:

Write findings and summaries using ISO 24495-1:2023 Plain Language principles.

AI-generated changes can overcomplicate simple problems; question whether added code or tests are needed at all, and consider omission before adding another layer.

Report findings with locations, evidence, and impact. For each actionable finding, briefly suggest what to change and how it would address the issue. When no actionable issue is found, say so and list the files, callers, or paths inspected to verify it.
```

Question blocks:

```text
- Any correctness risks, including bugs or unhandled edge cases?
- Any race conditions, partial-failure/atomicity bugs, non-idempotent retries, resource leaks, or lifecycle ordering risks?
- Any performance bottlenecks or scalability concerns?
- Any security issues—such as missing authentication/authorization (ownership/role checks) or unvalidated input crossing trust boundaries?
```

```text
- Any downstream contract breaks affecting callers, persisted data, wire formats, cross-language consumers, or feature flags?
- Trace concrete failure paths beyond the diff, including transitive dependencies.
- Check pinned dependency versions and local patches where behavior depends on them.
```

```text
- Any design or API issues from the intended caller’s perspective, using outside-in and deep-module perspectives?
- Does the module expose internal collaboration methods or make callers manage state, lifecycle, ordering, or other hidden obligations?
- Any awkward call sites, leaky abstractions, circular dependencies, or dependency-direction issues?
- Any unjustified departures from patterns used by same-layer sibling files (including other domains beyond the diff) or nearby code—such as naming suffixes, dependency wiring, metadata, idioms, error handling, abstraction level, or comment/log tone? Inspect the shared canonical siblings (or 1–2 recently updated, non-deprecated peers in the same horizontal layer) to verify, and report confirmed convention drift as `P4` or `P5` rather than omitting it unless there is a concrete reason to differ.
- Does the change patch a symptom (such as swallowing errors, defensive null checks, or retry/timing workarounds) instead of addressing the root cause, leave identical bugs or inconsistencies in sibling code paths, or introduce hidden ordering, shared-state, or external assumptions that increase future change risk?
```

```text
- Any unnecessary variables or intermediate state?
- Any unnecessary interfaces or abstractions?
- Could omission, standard features, existing code reuse, a different design, or clearer naming solve the problem more simply?
- Any docstrings, comments, or descriptions coupled to implementation details (`how`) or implicit context (such as caller assumptions, prior changes, or internal collaborators) that will break when the implementation changes?
```

```text
- Any brittle or implementation-coupled tests, over-mocking, unclear intent, or tautological assertions that repeat the implementation or only verify mock setup?
- Any missing negative-path coverage or surviving mutants that reveal meaningful gaps?
- Any `if` statements or conditional expressions in tests, including setup, helpers, and assertions? Flag each; require separate cases or parameterization with inputs and expected outcomes defined before execution.
- Any tests that only recheck declared configuration or documented dependency behavior? Do not request or retain them; require a credible application-specific regression and an observable outcome.
- Any one-off checks kept as permanent tests, or concurrency or timing tests without a credible execution path and meaningful failure impact?
- Any redundant or low-signal tests whose costs outweigh their added confidence? Compare scenarios and assertions with existing tests beyond the diff, including public entrypoints. Prefer removal, consolidation, or extending an existing case when meaningful behavior, edge-case, and risk coverage is preserved.
```

After all agents respond and before synthesizing the final findings, triage every candidate point through this question: `Does this feedback identify a real, evidenced issue, or is it false, unsupported, duplicate, contradicted, out of scope, or counterproductive (adding unnecessary complexity)?` Judge the feedback itself, not only whether another agent made the same point. Do not omit any candidate point. Assign `P1` through `P5` for every real, evidenced issue—do not label a real issue `SKIP` merely because its priority is low or it is a nitpick; assign `P4` or `P5` instead. Assign `SKIP` only when the candidate is not a real issue to act on (false, unsupported, duplicate, contradicted, out of scope, or counterproductive). `SKIP` never means remove the item: every candidate must remain in `Findings` with its priority and the reason for that judgment.

- Write in the user's language.
- The main agent assesses finding validity and review coverage separately; close material coverage gaps before concluding, or state what remains unverified and why. Absence of findings is not evidence of sufficient coverage.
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

Use this format in the user's language, including `AI Review` in every comment heading (for example, `AI 리뷰` in Korean):

```markdown
### AI Review · <P1|P2|P3|P4|P5> · <title>

- **Kind:** <bug|performance|security|design|test|simplification|other>
- **Evidence:** <observed behavior or code evidence, including the conditions that trigger the issue>
- **Impact:** <concrete consequence and who or what is affected>
- **Suggested fix:** <what to change and how it addresses the issue>
```
