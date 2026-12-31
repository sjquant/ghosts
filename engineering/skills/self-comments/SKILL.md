---
name: ghosts:self-comments
description: Add or sync draft pending PR review comments walking reviewers through file-level changes, explaining non-trivial diff lines, and attaching real browser screenshots for visible UI changes.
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

- **File-level walkthroughs** (`subject_type: file`): Add when it helps reviewers understand the purpose of the change or how related edits fit together. Omit for self-explanatory diffs under 30 changed lines (additions plus deletions) unless selected to host a screenshot, and skip routine version bumps or generated lockfile updates.
- **Inline comments**: Add only on non-trivial changes where the diff alone does not make intent obvious—such as control-flow ordering, concurrency/race guards, state invariants, external library constraints, or non-obvious tradeoffs. Skip renames, formatting, boilerplate, and self-explanatory edits, and do not repeat the file walkthrough.
- **UI screenshots (when applicable)**: Decide from the diff and implementation (not just file type) whether a changed file alters rendered UI or user interaction (including stores, composables, APIs, or config with concrete visible effects). Check all affected apps/screens for shared components or logic. Skip browser and server work entirely if no files have meaningful visible UI changes.

## 3. UI observation and screenshot capture

For each distinct visible change across the PR:
- **Choose one file-level comment**: Prefer the changed component that most directly renders the result. If that component is unchanged or absent, choose the changed file that best explains the visible behavior (e.g., a store or composable). Attach each screenshot or sequence only once, even if several files contribute. Apply the usual selection criteria to the other files and explain their contributions in text.
- **Verify target code**: Confirm the preview or local server runs the PR's head/working code (via deployment SHA or local server). Start a server with established project commands if needed, without modifying app code, configuration, or lockfiles, and without resetting or stashing user work.
- **Observe safely**: Use the available browser skill. Navigate through real menus and buttons using exact interface labels; do not bypass permissions/flags or trigger destructive or mutating actions (delete, payment, sharing, invitations)—use safe test data, cancel, or temporary isolated MSW mocks (removed after capture).
- **Capture and annotate**: Capture the real browser viewport with navigation context and minimize personal data. Keep the original; use deterministic image postprocessing on a separate copy to add thin red rectangles around changed regions without altering the DOM. Inspect the annotated copy for readable text and accurate highlights. Use that copy for any authorized upload.
- **Choose captures**: Default to 1 screenshot of the changed behavior. Use a Before/After pair when seeing the previous state helps explain the visual difference—capture the PR's base and head with matching data, viewport, and interaction state after verifying both code versions (omit Before if a comparable base state cannot be reproduced). Capture desktop + mobile only when layout or element visibility differs across viewports, or 2–4 numbered steps when action order matters. Leave out screenshots only when the related screen is unreachable.
- **Upload**: A temporary comment is public even if deleted. Unless the user authorized that publication, keep the screenshot local, continue the pending text review and report the missing attachment. When authorized, upload with `gh pr comment --attach <file>#<alt text>` (upgrading `gh` first if `--attach` is unavailable), copy the resulting image URL(s) into the pending file-level comment, and immediately delete the temporary general comment. Do not edit the PR body to host images.

## 4. Comment format

Use plain, everyday language that a reader without prior task context can follow—briefly clarify unfamiliar tables, models, or concepts.

### Headings and screenshots

- **Inline heading**: `### <concise purpose> (\`<symbol>\`)` — omit the symbol if there is no single symbol. Leave a blank line after the heading.
- **Screenshots (UI file-level comments, when captured)**: Place the screenshot (or labeled Before/After pair) right below the opening role sentence, or place numbered screenshots under their corresponding steps when showing a multi-step flow. Add a brief `- **경로**` / `**Navigation**` line (`메뉴 → 버튼`) or numbered user-visible steps only when needed to explain how users reach and see the change.

### File-level comments

Open with the filename in backticks and **bold what it does for its callers**. For broad utilities or tests, focus on the changed helper or behavior. Skip a standalone title.

Use this structure when reviewers need to distinguish multiple decisions, call paths or outcomes, even within one function.

1. Group related hunks under numbered `### 1. …` headings naming each decision. After the opening and any screenshot, go straight to the first heading unless a one-sentence overview adds context across sections.
2. Lead each section with the problem or decision. Connect the previous behavior to the practical effect before showing implementation details.
3. Show changed API usage in a short fenced excerpt, usually 2–6 lines. Keep decisive inputs and guards. Leave out setup or unrelated branches. Compare parallel outcomes or responsibilities in a compact table. Follow it only with consequences the rows don't already explain.
4. Close with **who owns what now**, especially what stays here. Fold this into the last section if a recap would repeat it. Include line counts only when useful and verified.

For one straightforward change, a few sentences covering role, reason and effect suffice. Skip headings and tables.

Check every example, caller and condition against base and head. Distinguish moved code from changed behavior. For a new file, show how callers use it without guessing at history. Revise even accurate pending comments in place if they merely list current operations and miss the change or its purpose.

Example for a multi-part change (derive the sections from the diff):

````markdown
`SubscriptionPayment.vue`는 PC에서 **정기결제를 요청하고 결제 결과에 따라 화면을 전환하는 컴포넌트**입니다.

이번 PR에서는 크게 세 가지가 바뀌었습니다.

### 1. 결제 결과 추적을 모바일과 공유

기존에는 이 컴포넌트가 소켓 이벤트 4개를 직접 구독하고 현재 주문의 알림인지 판단했습니다.

이제 모바일에서도 쓰는 `usePaymentResult`에 주문을 맡기고, 확인된 결과를 `handleResult`로 받습니다.

```ts
const { trackPayment, trackPopup, isCharging, stopTracking } = usePaymentResult({
  socket,
  onResult: handleResult,
});
```

| 함수·상태 | 역할 |
| --- | --- |
| `trackPayment` | 등록된 결제수단의 주문을 추적하고 알림이 누락되면 결제 ID로 재조회 |
| `trackPopup` | 외부 등록 팝업에서 시작한 주문을 추적 |
| `isCharging` | 등록 결제 처리 중 중복 요청을 막는 데 사용 |
| `stopTracking` | 이전 주문 추적 종료 |

### 2. 팝업 결제는 주문 번호로 대조

| 상황 | Before | After |
| --- | --- | --- |
| 팝업 결제 알림 수신 | 사용자·상품·결제수단·생성 시각으로 주문 추정 | 서버가 발급한 `order_id`와 사용자 확인 |
| 완료된 주문의 알림 | 완료 ID 목록으로 중복 제외 | 현재 추적 중인 주문과 일치할 때만 반영 |

같은 상품을 연달아 결제해도 이전 팝업의 알림으로 현재 주문이 완료 처리되지 않습니다.

### 3. 결제 결과로 표시할 화면 결정

기존에는 `currentStep`과 `payment`를 따로 관리했습니다. 이제 결제 결과 하나로 화면을 결정합니다.

```ts
result.value = payment.status === 'cancel' ? undefined : payment;
if (payment.status !== 'success') return;
```

취소하면 주문서로 돌아갑니다. `retry_pending`이면 지연 화면을, `failed`이면 실패 화면을 표시합니다. 성공했을 때만 완료 화면으로 전환하고 부모에게 완료 이벤트를 보냅니다.

---

**결제 결과 확인은 `usePaymentResult`가, 결과에 따른 화면 전환은 `SubscriptionPayment.vue`가 담당합니다.** 결제 요청과 팝업 열기·닫힘 감지는 계속 이 컴포넌트에서 처리합니다.
````

### Inline comments

Use standalone bold section headers, a Before/After table and flat bullets (one concise point per bullet).

- **`**변경점**` (What changed)**: Use a `Before` / `After` markdown table (e.g., `| 항목 | Before | After |`, using `없음` / `None` for newly added items) with brief context on what feature, data, or flow this code belongs to. For inline comments, summarize behavioral or intent differences rather than narrating syntax line by line; for tricky ordering, branching, or concurrency changes, add a one-line concrete trace (`상황 → 경로 → 결과`) below the table when it clarifies behavior faster than prose.
- **`**변경이유**` (Why)**: Explain in separate short bullets: what problem, constraint, or limitation prompted the change; why simpler or obvious alternatives were not chosen when non-obvious; and what existing behavior or data remains unchanged (blast-radius boundary), stating any external caller or table fact the rationale relies on.

Inline comment example:

```markdown
### 정산 취소 검증 순서를 마감 시각보다 앞당김 (`cancel_settlement`)

**변경점**

| 항목 | Before | After |
| --- | --- | --- |
| 검증 순서 | 마감 시각 확인 → 상태·이관 여부 확인 | 상태·이관 여부 확인 → 마감 시각 확인 |
| 마감 이후 이미 취소된 건 | 마감 오류(`DeadlinePassed`) 반환 | 이미 취소됨(`AlreadyCancelled`) 또는 이관됨(`AlreadyMigrated`) 반환 |

- 예시 흐름: `마감 이후 + 이미 이관된 건 취소 요청 → 이관 여부 먼저 확인 → AlreadyMigrated 반환`

**변경이유**
- 마감 시각을 먼저 검사하면 이미 처리되거나 이관된 건도 마감 오류로 덮여, 운영자·호출자가 실제 상태를 알 수 없습니다.
- 오류 메시지를 합치지 않고 순서를 바꾼 이유는 호출부가 `AlreadyMigrated` 코드로 이관 완료 화면을 분기하기 때문입니다.
- 정산 신청 경로(`request_settlement`)의 검증 순서와 기존 마감 시각 정책은 변경하지 않았습니다.
```

## 5. Syncing outdated comments and safety

GitHub allows only one `PENDING` review per user per PR—always reuse the existing pending review when one exists rather than creating a second one.

When re-running on an updated PR, **audit every existing pending comment against the latest diff and current code**—never skip a file or comment solely because one already exists:
- **Keep** pending comments whose explanations, examples, tables, symbols, line anchors, and attached screenshots still accurately match the current diff and meet the applicable section 4 requirements, including file context and screenshot placement.
- **Remove duplicate screenshots** from other pending comments, keeping useful text. Reuse an accurate image URL in the selected comment. If a published self-comment already shows the same result, omit the duplicate from pending comments.
- **Update in place** (`PATCH /repos/{owner}/{repo}/pulls/comments/{comment_id}`) when the anchored file/line is still valid, but the explanation, example, table, rationale, or screenshot needs updating to match new commits.
- **Delete and recreate** (`DELETE /repos/{owner}/{repo}/pulls/comments/{comment_id}`, then add to the pending review) when an inline comment's target line shifted (`position: null` or moved hunk), because `PATCH` cannot re-anchor `line` or `commit_id`.
- **Delete** pending comments that are now obsolete (code reverted, file dropped from PR, or diff shrank to self-explanatory <30 lines without a selected screenshot).
- **Add** pending comments only for newly uncovered files or non-trivial hunks.
- **Do not modify** published comments or other reviewers' comments; if your own published comments are now outdated, list them in the final report instead.

Do not submit the pending review unless explicitly asked, and do not modify code/tests, commit, push, edit the PR body or title, or resolve existing threads.

Report the PR link, synced pending comments (kept / updated / recreated / deleted / added) with file and symbol locations, any attached screenshots, any outdated published self-comments, and major skipped areas.
