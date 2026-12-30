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

- **File-level summaries** (`subject_type: file`): Add when it helps reviewers understand the purpose of the change or how related edits fit together. Omit for self-explanatory diffs under 30 changed lines (additions plus deletions) unless selected to host a screenshot, and skip routine version bumps or generated lockfile updates.
- **Inline comments**: Add only on non-trivial changes where the diff alone does not make intent obvious—such as control-flow ordering, concurrency/race guards, state invariants, external library constraints, or non-obvious tradeoffs. Skip renames, formatting, boilerplate, and self-explanatory edits, and do not repeat the file summary.
- **UI screenshots (when applicable)**: Decide from the diff and implementation (not just file type) whether a changed file alters rendered UI or user interaction (including stores, composables, APIs, or config with concrete visible effects). Check all affected apps/screens for shared components or logic. Skip browser and server work entirely if no files have meaningful visible UI changes.

## 3. UI observation and screenshot capture

For each distinct visible change across the PR:
- **Choose one file-level comment**: Prefer the changed component that most directly renders the result. If that component is unchanged or absent, choose the changed file that best explains the visible behavior (e.g., a store or composable). Attach each screenshot or sequence only once, even if several files contribute. Apply the usual summary criteria to the other files and explain their contributions in text.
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

Start directly with a sentence that **bolds the concrete responsibility** of this file in the affected workflow. In a broad utility or a test file, focus on the changed helper or behavior under test. Skip a separate title and fixed labels like “Role / Why / Changes”.

Explain the change from the caller’s perspective in natural prose. Show who relies on this code and when, what problem or requirement prompted the edit, and how this file addresses it. When several files interact, distinguish their responsibilities so each comment explains why its own file changed.

- When the change hinges on how an API is called, show a short fenced usage snippet with the triggering options or inputs. Preserve conditions that make the example true.
- When comparing multiple inputs or responsibilities, prefer a compact table over listing cases in prose. Explain the consequence without repeating rows. For complex flows use descriptive subheadings or a diagram where useful. A small supporting edit may need just two sentences.
- Put constraints beside the decision they explain. Verify callers, examples and outcomes against the base and head code and PR context. If motivation is unclear, describe the observable need without guessing.

Before adding or keeping a comment, check that a reviewer can tell what this file contributes, why it changed and what changes for its callers. Revise even an accurate diff summary if it misses that context.

File-level comment example:

````markdown
**결제 시작부터 완료 화면을 닫을 때까지 진입 정보를 관리하는 composable**입니다.

두 곳에서 사용합니다.

- 데스크톱 `PaymentStoreSlideLayout.vue`
- 모바일 `SubscriptionUpgradeSlideLayout.vue`

```ts
const { rememberPayment, beginClose } = useMembershipReturn();
```

| 함수 | 역할 |
| --- | --- |
| `rememberPayment` | 결제 시작 시 사용자, 상품, 진입 기능을 기억 |
| `beginClose` | 중복 닫기를 방지하고 결제 결과를 검증해 복귀 목적지를 반환 |

공통 `payment.ts`가 **어떤 주문에 복귀를 허용할지** 판단한다면, 이 composable은 **언제 기록하고 언제 사용할지** 관리합니다.

모바일 일반 결제는 외부 페이지로 이동하면서 컴포넌트가 사라질 수 있어 진입 정보를 `sessionStorage`에도 저장합니다.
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
