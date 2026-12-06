---
name: ghosts:self-comments
description: Add or sync draft pending PR review comments summarizing changed files, explaining non-trivial diff lines, and attaching real browser screenshots for visible UI changes.
disable-model-invocation: true
---

Add and sync draft **pending** file-level and inline review comments on a GitHub pull request to explain changes, rationale, and visible UI behavior for the author and reviewers. Use `gh` for GitHub operations.

## 1. Inspect PR and existing comments

Use the requested PR; otherwise resolve the current branch's open PR. Ask if the target remains ambiguous.

Before choosing or editing targets, inspect:
1. The complete current PR diff (`gh pr diff`) and relevant surrounding code.
2. **Existing pending review comments** for the authenticated user—`gh pr view --comments` and `pulls/{pr}/comments` only return published comments, so list reviews via `gh api repos/{owner}/{repo}/pulls/{pr}/reviews` to find any `state: "PENDING"` review by the current user, then fetch its comments via `gh api repos/{owner}/{repo}/pulls/{pr}/reviews/{review_id}/comments`.
3. **Published comments** (`pulls/{pr}/comments` and issue comments) to avoid duplicating existing coverage and to spot outdated published self-comments.

## 2. Scope and selection

- **File-level summaries** (`subject_type: file`): Add when it helps reviewers understand the purpose of the change or how related edits fit together. Omit for self-explanatory diffs under 30 changed lines (additions plus deletions) unless a UI screenshot is needed, and skip routine version bumps or generated lockfile updates.
- **Inline comments**: Add only on non-trivial changes where the diff alone does not make intent obvious—such as control-flow ordering, concurrency/race guards, state invariants, external library constraints, or non-obvious tradeoffs. Skip renames, formatting, boilerplate, and self-explanatory edits, and do not repeat the file summary.
- **UI screenshots (when applicable)**: Decide from the diff and implementation (not just file type) whether a changed file alters rendered UI or user interaction (including stores, composables, APIs, or config with concrete visible effects). Cover every eligible changed file on that file itself rather than moving coverage to unchanged consumers; for shared components or logic, check all affected apps/screens and reuse captured screenshots where appropriate while explaining each file's own change. Skip browser and server work entirely if no files have meaningful visible UI changes.

## 3. UI observation and screenshot capture

For every changed file that alters rendered UI or user interaction:
- **Verify target code**: Confirm the preview or local server runs the PR's head/working code (via deployment SHA or local server). Start a server with established project commands if needed, without modifying app code, configuration, or lockfiles, and without resetting or stashing user work.
- **Observe safely**: Use the available browser skill. Navigate through real menus and buttons using exact interface labels; do not bypass permissions/flags or trigger destructive or mutating actions (delete, payment, sharing, invitations)—use safe test data, cancel, or temporary isolated MSW mocks (removed after capture).
- **Capture and annotate**: Capture the real browser viewport with navigation context and minimize personal data. Keep the original; use deterministic image postprocessing on a separate copy to add thin red rectangles around changed regions without altering the DOM. Inspect the annotated copy for readable text and accurate highlights, and upload that copy.
- **Choose captures**: Default to 1 screenshot of the changed behavior. Use a Before/After pair when seeing the previous state helps explain the visual difference—capture the PR's base and head with matching data, viewport, and interaction state after verifying both code versions (omit Before if a comparable base state cannot be reproduced). Capture desktop + mobile only when layout or element visibility differs across viewports, or 2–4 numbered steps when action order matters. Leave out screenshots only when the related screen is unreachable.
- **Upload without leaving stray comments**: Upload with `gh pr comment --attach <file>#<alt text>` (upgrading `gh` first if `--attach` is unavailable), copy the resulting image URL(s) into the pending file-level comment, and immediately delete the temporary general comment. Do not edit the PR body to host images.

## 4. Comment format

Write in the user's language (`변경점` / `변경이유` in Korean, or `What changed` / `Why` in English). Use plain, everyday language that a reader without prior task context can follow—briefly clarify unfamiliar tables, models, or concepts.

Format every comment with standalone bold section headers and flat `-` bullets (one concise point per bullet, no nested bullets or inline prose after the label), using a Before/After table for file-level `**변경점**`:

- **Heading**: `### <concise purpose> (\`<symbol>\`)` — omit the symbol if there is no single symbol (including file-level comments). Leave a blank line after the heading.
- **Screenshots (UI file-level comments, when captured)**: Place the screenshot (or labeled Before/After pair) right below the heading, or place numbered screenshots under their corresponding steps when showing a multi-step flow. Add a brief `- **경로**` / `**Navigation**` line (`메뉴 → 버튼`) or numbered user-visible steps only when needed to explain how users reach and see the change.
- **High-level Mermaid diagram (optional, file-level comments)**: When a single file's control flow, lock ordering, or state transitions changed substantially (not simple CRUD or config edits), optionally place one compact 4–6 node `mermaid` block (`flowchart LR` or `sequenceDiagram`, quoting labels with `()`, `:`, or `/`) above `**변경점**` to show the coarse-grained flow. Leave cross-file architecture diagrams to the PR body.
- **`**변경점**` (What changed)**: Give brief context on what feature, data, or flow this code belongs to. For inline comments, summarize intent in short bullets rather than narrating lines. For file-level comments, use a `Before` / `After` markdown table (e.g., `| 항목 | Before | After |`, using `없음` / `None` for newly added items).
- **`**변경이유**` (Why)**: Explain in separate short bullets what problem, constraint, or limitation prompted the change, and what design goal or scope boundary it serves.

Inline comment example:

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

| 항목 | Before | After |
| --- | --- | --- |
| 정산 대상 조회 | `PartnerSales`에서 제휴 코드 건을 함께 조회 | `AffiliateSale` 독립 원장에서 미정산 건만 조회 |
| 수수료 계산 | 결제 시점의 고정 요율 적용 | 승인 시점에 기록된 수익금(`commissionAmount`) 그대로 합산 |
| 이관 추적용 ID | 없음 | `legacyPartnerSaleId`로 기존 행과 매핑 보관 |

**변경이유**
- 파트너 상품과 제휴마케팅의 정산 원장을 분리해 요율 변경이나 소급 정산 시 서로 영향을 주지 않도록 합니다.
- 기존 정산 데이터와의 대조 및 롤백 가능성을 유지하기 위해 이관 추적 ID를 함께 남깁니다.
```

## 5. Syncing outdated comments and safety

GitHub allows only one `PENDING` review per user per PR—always reuse the existing pending review when one exists rather than creating a second one.

When re-running on an updated PR, **audit every existing pending comment against the latest diff and current code**—never skip a file or comment solely because one already exists:
- **Keep** pending comments whose table rows, bullets, symbols, line anchors, and attached screenshots still accurately match the current diff.
- **Update in place** (`PATCH /repos/{owner}/{repo}/pulls/comments/{comment_id}`) when the anchored file/line is still valid, but the summary table, rationale, or screenshot needs updating to match new commits.
- **Delete and recreate** (`DELETE /repos/{owner}/{repo}/pulls/comments/{comment_id}`, then add to the pending review) when an inline comment's target line shifted (`position: null` or moved hunk), because `PATCH` cannot re-anchor `line` or `commit_id`.
- **Delete** pending comments that are now obsolete (code reverted, file dropped from PR, or diff shrank to self-explanatory <30 lines without UI changes).
- **Add** pending comments only for newly uncovered files or non-trivial hunks.
- **Do not modify** published comments or other reviewers' comments; if your own published comments are now outdated, list them in the final report instead.

Do not submit the pending review unless explicitly asked, and do not modify code/tests, commit, push, edit the PR body or title, or resolve existing threads.

Report the PR link, synced pending comments (kept / updated / recreated / deleted / added) with file and symbol locations, any attached screenshots, any outdated published self-comments, and major skipped areas.
