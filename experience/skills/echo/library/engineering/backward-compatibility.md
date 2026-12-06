---
title: "Skip backward compatibility when no live traffic or legacy data exists"
scope: "global"
repository: null
status: "proposed"
confidence: "high"
candidate_ids: ["candidate-a18545919bf0af59ea76ceb1"]
---

# Skip backward compatibility when no live traffic or legacy data exists

> Confirm whether live production traffic or persisted legacy data exists before adding compatibility shims, dual-write fallbacks, or phased rollouts.

## When
Designing schema migrations, API splits, or deployment plans for new or unlaunched features.

## Example
A new endpoint or table has no live traffic or existing rows yet, so a direct change replaces multi-phase compatibility scaffolding.

### Before

```python
# Unlaunched endpoint keeping legacy response union and two-phase migration
class ReportResponse(BaseModel):
    summary: SummaryOut | None = None
    details: list[DetailOut] | None = None
```

### After

```python
# Direct split into separate endpoints with no compatibility shim
@router.get("/summary", response_model=SummaryOut)
async def get_summary() -> SummaryOut: ...

@router.get("/details", response_model=list[DetailOut])
async def get_details() -> list[DetailOut]: ...
```

## Limits
When existing users already have persisted data in production (such as saved client preferences from an earlier release), preserve backward-compatible handling for those stored values.
