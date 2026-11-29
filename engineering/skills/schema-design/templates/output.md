Adapt the format below to the codebase's native schema/ORM syntax (e.g., Prisma, Drizzle, SQLAlchemy, or plain SQL DDL). Keep it plain and free of extra section labels.

<1–2 line summary of the data model and primary access pattern>

<!-- Include when 3+ tables are involved; relationships and cardinality only (omit columns) -->
```mermaid
erDiagram
  resources ||--o{ resource_claims : "issues"
  resource_claims ||--o| resource_usages : "applies"
```

```sql
-- 1. <1-line description of parent table>
CREATE TABLE resources (
  id          UUID PRIMARY KEY,
  owner_id    UUID NOT NULL,
  status      TEXT NOT NULL DEFAULT 'active',
  created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),

  UNIQUE (owner_id, status) -- <why this constraint exists>
);

CREATE INDEX idx_resources_owner_created
  ON resources (owner_id, created_at DESC); -- supports <query pattern>
```

- <Migration order / backward compatibility when altering existing tables>
- <Concurrency, locking, lifecycle (soft delete/retention), or omitted scope not obvious from the snippet>
