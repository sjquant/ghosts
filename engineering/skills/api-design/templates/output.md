Adapt the format below to the codebase's native language, error shape, and conventions. Keep it plain and free of extra section labels.

## HTTP API

<1–2 line summary of the feature or flow>

```http
### 1. <Action name>
// <1-line description of what this endpoint does and when it is called>
GET /api/v1/resources
Query:
  status?: "active" | "archived"   // default: "active"
  cursor?: string
  limit?: number                   // default: 20

-> 200 OK
{
  ...
}

### 2. <Action name>
// <1-line description of what this endpoint does and when it is called>
POST /api/v1/resources
{
  ...
}

-> 201 Created
{
  ...
}

-> 400 INVALID_INPUT
{
  "code": "INVALID_INPUT",
  "message": "..."
}

-> 409 ALREADY_EXISTS
{
  "code": "ALREADY_EXISTS",
  "message": "..."
}
```

- <Guarantees or constraints not obvious from the snippet (auth, concurrency/idempotency, invariants, or omitted scope)>

## SDK / Library

<1–2 line summary of the capability or lifecycle>

```ts
// Use the codebase's actual language (Python, Go, TS, etc.)
export function createClient(config: { ... }): Client;

export interface Client {
  // <1-line description of what this method does>
  action(input: { ... }): Promise<Result>;
  // throws DomainError ('INVALID_INPUT' | 'CONFLICT')
}
```

- <Guarantees or constraints not obvious from the snippet (lifecycle, concurrency, invariants, or omitted scope)>
