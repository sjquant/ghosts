---
name: ghosts:work-breakdown
description: Design-only work breakdown of a destination into coarse execution tracks and ordered commit milestones with interfaces, dependencies, and execution order.
disable-model-invocation: true
---

Given a destination (and any locked API or schema contracts), decompose it contract-first into execution tracks and ordered logical commit milestones. Do not implement; the only deliverable is the confirmed work breakdown.

- Default to a single execution track with ordered milestones when the work fits in one coherent thread. Split into multiple tracks only when a large goal has genuinely independent axes separated by a locked contract (such as separate domains or backend vs. UI).
- Size milestones as clean implementation checkpoints that compile and pass relevant checks, not as artificial `<= 500 LOC` PRs; PR splitting happens after implementation.
- Design outside-in: first describe the destination like hypothetical release notes—what callers or users will be able to do through public interfaces—then derive contracts, ownership, and milestones. Distinguish planned behavior from existing capabilities; include compatibility changes and required caller actions when relevant.
- Show a minimal example of current and planned usage for each materially changed public interface, including concrete inputs or actions and observable results. For additions or removals, show the supported usage and explain what will become available or will no longer be supported.
- Put code and text-based requests and responses in fenced code blocks, not inline fragments. For UI changes, show the interaction and resulting state.
- Prefer milestones that build up end-to-end behavior cleanly (thin happy path first, then edge cases and polish) where practical.
- Do not split documentation into a separate milestone. Include explicitly requested documentation in the relevant implementation milestone.
- Stop when every milestone has a clear scope, verifiable outcome, and clean boundary. Finer decomposition is not inherently better; weigh its benefit against coordination overhead.
- Inspect relevant existing code and policies first. Surface any conflict with existing architecture or policy using concrete file/symbol references and current behavior so the user can verify it and settle the direction (align, migrate, or scope an exception) before finalizing milestones.
- Include only must-have work in execution tracks and milestones. List nice-to-have improvements under follow-up candidates and offer to create separate issues (via `ghosts:github-issue`) after confirmation.
- Use `ghosts:grill-me` to resolve requirements, direction conflicts, and material implementation direction before committing to boundaries: architecture, technology choices, responsibility boundaries, interfaces, and trade-offs that would belong in an ADR. Investigate facts yourself, explain viable options and their consequences, and preserve decisions already agreed.

For each milestone, lead with its intended observable outcome and scope; for internal-only work, state its purpose and the contract it provides to dependent milestones without inventing user-visible benefits. Capture its dependencies and status:

- `TODO`: not started
- `DOING`: in progress
- `DONE`: implemented and verified

## Output

After confirmation, use this template in the user's language. Group milestones under execution tracks (omit extra track headings when there is only one track), explaining each milestone in 2–3 plain-language bullets. Use the same IDs throughout; replace sample nodes and edges with actual milestones and dependencies.

````markdown
## Intended outcome

<Hypothetical release notes describing planned public-interface behavior, with current/planned usage examples for materially changed interfaces>

## Execution tracks and milestones

### <Track name>

#### A — <Milestone name>

- <Intended observable outcome and scope, or internal purpose and contract provided>
- <Agreed implementation direction and why; omit when no material choice exists>
- <Required earlier milestones and why, or none>; <status>

## Dependency DAG

```mermaid
flowchart LR
    subgraph T1[Track one]
        A[Milestone A]
    end
    subgraph T2[Track two]
        B[Milestone B]
    end
    A --> B
```

- <Non-obvious dependency and what the prerequisite provides>

## Execution order

1. <Milestone IDs that can proceed in parallel> — <Prerequisites, or none>
2. <Next milestone IDs> — <Required completed milestones>

## Direction conflicts (omit when none)

- <Existing code (file/symbol) and current approach> vs. <planned direction> — <agreed resolution>

## Follow-up candidates (omit when none)

- <Nice-to-have improvement and why it is outside this breakdown>
````

Include every milestone in the DAG. An arrow `A → B` means B requires A; grouping alone creates no dependency. Show cross-track dependencies, keep independent nodes unconnected, and resolve cycles. Execution stages must follow the DAG.
