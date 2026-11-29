---
name: ghosts:api-design
description: Design and lock down an API or SDK interface snippet before implementation through a structured, requirement- and UI-driven interview.
disable-model-invocation: true
---

Lock down an API or SDK interface snippet before implementation, prioritizing boundary contracts over internal implementation details.

Read the requirements, any provided UI flows or mockups, and the codebase's existing API or SDK conventions (routing, schemas, types, auth, error formats, and naming). Do not ask the user for facts you can read from the codebase.

Identify the system boundary first (such as Frontend ↔ Backend, Service ↔ External, or Library/SDK ↔ Consumer) and match the snippet format to the codebase (HTTP/REST, RPC, GraphQL, or language-native SDK functions, classes, and types).

When boundary decisions remain unclear from the context, interview the user using `$grill-me` (decision-tree rounds with recommended answers); if the contract is already clear from the conversation, skip the interview and present the snippet directly. Focus any questions on what callers depend on rather than how the internals work:

- **Interface shape**: inputs, outputs, pagination/filtering, and caller-supplied vs. server/SDK-derived values.
- **Semantic contract**: auth and permissions, invariants and state transitions, error cases callers must handle, and concurrency, ordering, or idempotency guarantees.
- **Minimalism and compatibility**: reject premature generalization or speculative options; keep only the smallest clear contract needed now while noting backward-compatibility constraints.

When every boundary decision is settled, present the agreed interface using [templates/output.md](templates/output.md) (adapting to the codebase's native language or spec, or plain HTTP + JSON if unset, and omitting boilerplate headers like standard `Authorization` or `Content-Type`), then wait for the user's confirmation before implementing or writing files. Write in the user's language.
