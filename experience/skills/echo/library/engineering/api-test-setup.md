---
title: "Prepare endpoint test data in the database"
scope: "repository"
repository: "alphasquare-base"
status: "proposed"
confidence: "high"
candidate_ids: ["candidate-c2c3de95f632e63fa6d4e1ff"]
---

# Prepare endpoint test data in the database

In Given, create the starting state with database fixtures, factories, or a database setup helper. Calling another endpoint for setup can mask the behavior under test.

In When, show the HTTP method and literal route in the test body. A path constant or request helper makes the reader look elsewhere to identify the endpoint. Keep different routes in separate tests. Parameterize inputs on the same route when useful.

Aim for one request per test. Use multiple requests when the sequence itself is the behavior under test.

- **Partial update** — Seed a record with an existing value. Test omitting the field and explicitly clearing it in separate requests, each with its own fixture.
- **Reordering** — Seed the items in their initial order, then call the reorder endpoint once and verify the resulting order.

## Clearing a list

These async fragments use an authenticated client, a profile attached to the test database session, and a nonempty list of links. The test checks whether an explicit empty list clears stored links.

### Before

```python
saved = await client.patch(f"/profiles/{profile.id}", json={"links": links})
assert saved.status_code == 200

response = await client.patch(f"/profiles/{profile.id}", json={"links": []})
assert response.status_code == 200
assert response.json()["links"] == []
```

### After

```python
profile.links = links
await session.flush()

response = await client.patch(f"/profiles/{profile.id}", json={"links": []})
assert response.status_code == 200
assert response.json()["links"] == []
await session.refresh(profile)
assert profile.links == []
```
