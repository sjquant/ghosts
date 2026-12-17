---
title: "Prepare endpoint test data in the database"
scope: "repository"
repository: "alphasquare-base"
status: "proposed"
confidence: "medium"
candidate_ids: ["candidate-c2c3de95f632e63fa6d4e1ff"]
---

# Prepare endpoint test data in the database

When testing one endpoint, use database fixtures to create the starting state. Aim for one API request per test so a failure in a setup endpoint cannot mask the behavior under test.

- **Partial update** — Seed a record with an existing value. Test omitting the field and explicitly clearing it in separate requests, each with its own fixture.
- **Reordering** — Seed the items in their initial order, then call the reorder endpoint once and verify the resulting order.
