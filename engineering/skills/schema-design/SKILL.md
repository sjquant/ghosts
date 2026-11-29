---
name: ghosts:schema-design
description: Design and lock down a database schema and migration contract before implementation through a structured interview.
disable-model-invocation: true
---

Lock down a database schema snippet and its data/migration contract before implementation, prioritizing data invariants and compatibility over time.

Read the requirements, any agreed API contracts or access patterns, and the codebase's existing schema, ORM, and migration conventions. Do not ask the user for facts you can read from the codebase.

When schema decisions remain unclear from the context, interview the user using `$grill-me` (decision-tree rounds with recommended answers); if the design is already clear from the conversation, skip the interview and present the snippet directly. Focus any questions on boundary invariants and operational guarantees rather than boilerplate:

- **Schema & constraints**: tables/collections, keys, types, nullability, and database-enforced invariants (`UNIQUE`, `CHECK`, foreign keys).
- **Access patterns & indexing**: primary read/write queries, sorting/filtering paths, and supporting indexes.
- **Concurrency & lifecycle**: atomic updates vs. locks, soft delete vs. hard delete, retention/archival, and backfill needs.
- **Migration & compatibility**: safe rollout order when old application code and the new schema coexist (e.g., expand-and-contract).
- **Minimalism**: include only tables, columns, and indexes needed now; reject speculative fields or premature partitioning.

When every decision is settled, present the agreed schema using [templates/output.md](templates/output.md) (adapting to the codebase's native ORM/migration syntax, or plain SQL DDL if unset; include a relationship-only Mermaid `erDiagram` when 3 or more tables are involved, and order tables parent-to-child), then wait for the user's confirmation before implementing or writing migration files. Write in the user's language.
