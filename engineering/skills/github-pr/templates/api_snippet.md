# API and SDK examples for pull requests

Use the final diff and the base branch to show what changes at the caller boundary. Keep the same operation and comparable inputs in the before and after examples so the reviewer can see what changed. For an addition, show the new usage. For a removal, show the retired usage and any supported replacement.

Match the project's protocol or language and use concrete values from its contract. Include changed inputs, defaults, success results, and errors that callers need to handle when they change. Below the snippet, explain any changed guarantee the example cannot show, such as permissions, idempotency, or a required migration step. Omit unchanged boilerplate and details that do not affect the caller.

## HTTP API

Example of adding cursor pagination. The previous endpoint returns a limited list. The new endpoint also returns `nextCursor`, which callers pass as `cursor` to fetch the next page.

**Before**

```http
GET /api/projects?status=active&limit=1

-> 200 OK
[{"id":"p1"}]
```

**After**

```http
GET /api/projects?status=active&limit=1

-> 200 OK
{"items":[{"id":"p1"}],"nextCursor":"c1"}

GET /api/projects?status=active&limit=1&cursor=c1

-> 200 OK
{"items":[{"id":"p2"}],"nextCursor":null}
```

## SDK or library

Example of adding a caller-visible error. Use the SDK's native error representation and show what the caller needs to handle.

**Before**

```ts
await projects.rename("p1", { name: "Atlas" });
// Resolves with { id: "p1", name: "Atlas" }, even if another project uses the name.
```

**After**

```ts
await projects.rename("p1", { name: "Atlas" });
// Resolves with { id: "p1", name: "Atlas" } when the name is available.
// Rejects with ProjectNameConflictError when another project uses the name.
```
