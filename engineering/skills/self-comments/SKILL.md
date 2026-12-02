---
name: ghosts:self-comments
description: Add draft pending review comments summarizing each changed file and explaining non-trivial changes in a GitHub PR diff.
disable-model-invocation: true
---

Add draft pending file-level and inline review comments on a GitHub pull request to explain changes and their rationale for the author and reviewers. Use `gh` for GitHub operations.

## Scope and selection

Use the requested PR; otherwise resolve the current branch's open PR. Ask if the target remains ambiguous. Inspect the complete diff, relevant surrounding code, and existing pending or published PR comments before choosing targets.

Write a file-level summary when it helps reviewers understand the purpose of the change or how related edits fit together. Omit it for self-explanatory diffs under 30 changed lines (additions plus deletions). For larger diffs, base the decision on what the summary would clarify for reviewers. Skip files whose changes consist solely of routine version bumps or generated lockfile updates. Reuse or update an existing summary for the same file.

Add inline comments only on non-trivial changes where the diff alone does not make the intent obvious—such as control-flow ordering, concurrency or race guards, state invariants, external library constraints, or non-obvious tradeoffs. Skip inline comments for renames, formatting, boilerplate, and self-explanatory edits. Avoid repeating the file summary or existing comments on the same change.

## Comment format

Write in the user's language (using `변경점` and `변경이유` in Korean, or `What changed` and `Why` in English). Use plain, everyday language that a reader with no prior context on the task or domain can follow—avoid unexplained jargon, internal abbreviations, or dense prose, and briefly clarify what unfamiliar tables, models, or concepts represent.

Format every comment with standalone bold section headers and flat `-` bullets (one concise point per bullet, no nested bullets or inline prose after the label), using a Before/After table for file-level `**변경점**`:

- **Heading**: `### <concise purpose> (\`<symbol>\`)` — omit the symbol if there is no single symbol (including file-level comments). Leave a blank line after the heading.
- **`**변경점**` (What changed)**: First give enough context on what feature, data, or flow this code belongs to so a reader does not need to open other files. For inline comments, summarize each key change as a short, plain-language bullet at the level of intent rather than narrating the diff line by line. For file-level comments, summarize the changed interfaces, functions, behaviors, or rules in a `Before` / `After` markdown table (e.g., `| 항목 | Before | After |` or `| Before | After |`, using `없음` / `None` for newly added items).
- **`**변경이유**` (Why)**: Explain in separate short bullets what problem, constraint, or limitation prompted the change, and what design goal or scope boundary this step serves.

```markdown
### 제휴 수익을 account의 독립 원장으로 준비 (`AffiliateSale`)

**변경점**
- 제휴 코드 소유자의 수익을 저장할 별도 테이블에 판매금액·수익금·승인 시각·정산 반영 여부를 보존합니다.
- 기존 행 ID는 이관을 되돌릴 때 복원할 수 있도록 별도로 보관합니다.

**변경이유**
- `PartnerSales`는 종목예측 등 파트너 상품의 수익도 담고 있지만, 제휴마케팅에는 파트너 자격이 필요하지 않습니다.
- 수익의 발생 유형을 저장소로 구분하고 당시 금액을 보존하기 위한 준비이며, 이 단계에서는 기존 쓰기를 바꾸거나 과거 데이터를 삭제하지 않습니다.
```

File-level comment example:

```markdown
### 제휴 정산 배치의 대상 조회 및 금액 계산 기준 변경

**변경점**
정산 배치에서 제휴 수익을 집계하는 조회 경로와 수수료 계산 방식을 정리했습니다.

| 항목 | Before | After |
| --- | --- | --- |
| 정산 대상 조회 | `PartnerSales`에서 제휴 코드 건을 함께 조회 | `AffiliateSale` 독립 원장에서 미정산 건만 조회 |
| 수수료 계산 | 결제 시점의 고정 요율 적용 | 승인 시점에 기록된 수익금(`commissionAmount`) 그대로 합산 |
| 이관 추적용 ID | 없음 | `legacyPartnerSaleId`로 기존 행과 매핑 보관 |

**변경이유**
- 파트너 상품과 제휴마케팅의 정산 원장을 분리해 요율 변경이나 소급 정산 시 서로 영향을 주지 않도록 합니다.
- 기존 정산 데이터와의 대조 및 롤백 가능성을 유지하기 위해 이관 추적 ID를 함께 남깁니다.
```

## Publishing and safety

Add comments as **draft pending review comments**. Use file-level review comments (`subject_type: file`) for summaries and anchor inline comments to the relevant diff lines. Do not submit the pending review unless explicitly asked, and do not modify code, commit, push, edit the PR body or title, or resolve existing threads.

When re-running on an updated PR, sync your existing **pending** comments—keep valid ones, update or replace outdated ones, delete obsolete ones, and add only for newly uncovered changes—without modifying **published** or other reviewers' comments (report outdated published self-comments instead).

Report the PR link, synced pending comments with their file and symbol locations, any outdated published comments, and major skipped areas.
