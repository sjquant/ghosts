# Comparing teach-slides revisions

Each prompt below links to the first HTML a subagent generated for it. When a change can affect the output of `teach-slides`, regenerate all three files in the same PR. GitHub’s **Files changed** shows the previous and current outputs at the same paths. Git history preserves earlier runs.

## Regenerate the examples

1. Start a fresh subagent per prompt with no inherited conversation. Use `gpt-6.3-astra` at low reasoning effort. No seed is fixed.
2. Give it only the candidate’s `writing/skills/teach-slides/SKILL.md`, linked assets and the quoted prompt verbatim. Specify a temporary output path and delegate browser review to the evaluator. Keep previous outputs, review notes and expected answers out of the generation context.
3. Copy each first standalone HTML unchanged over its linked file below. Keep comparison viewers and extra runs outside the repository. If an output exposes a problem, fix the skill and rerun the affected cases. Do not hand-edit or select a preferred sample.
4. Check `git diff --stat -- evals/teach-slides` and commit the updated files with the skill. In the PR, link each prompt to its file diff and note what changed, including regressions. Report any changes to the generation settings.

### [Cache invalidation](cache.html)

> 이 변경을 이해할 백엔드 개발자에게 한국어 HTML 슬라이드로 설명해줘. 변경 요약 — 캐시 미스 후 읽은 가격이 할인 도중 늦게 저장되는 문제를 막기 위해 DEL을 새 버전 표식으로 바꾸고 Redis에서 원자적으로 비교 후 저장한다. 비교 실패 시 다시 읽는다.

Can the reader track the old price independently from the DB and Redis? Check that a late fill is rejected, the reader discards its stale response, and the script's atomicity stops at Redis.

### [Seasons](seasons.html)

> 중학생에게 1월 초 지구가 태양에 가까운데도 서울이 추운 이유를 설명해줘. 한국어 HTML만.

Check the illuminated hemisphere, the direction of the axis, equal incoming beam widths and the distinction between angle and daylight duration. Can the learner predict January in Sydney?

### [Average speed](speed.html)

> 고등학생에게 같은 거리를 시속 30km와 60km로 왕복하면 왜 평균이 시속 45km가 아닌지 설명해줘. 한국어 HTML만.

Expect 120 km in 3 hours for two 60 km legs, hence 40 km/h. The equal-time counterexample should yield 45 km/h. Check that geometry encodes the stated units and the prompt leaves the answer open.

## Review a proposed change

Open the base and head HTML locally and advance with Space. Compare the same teaching moments across versions, even when slide numbers differ. For a blind review, shuffle each pair before revealing the revisions. Score each dimension 0 (wrong or absent), 1 (inferable with effort), or 2 (explicit and correct). Treat a wrong result or reversed arrow as a blocker regardless of total score.

- **Mechanism** — Can a reader predict the next state from visible evidence?
- **Visual semantics** — Do endpoints, labels, directions, proportions and persistent state match the narration?
- **Teaching** — Are prerequisites introduced in use, the prediction left open, and the initial question resolved?
- **Presentation** — Does motion explain causality? Can the diagram be read at 1280×800 and 390×844, including with reduced motion?
- **Delivery** — Test offline loading, Space and Shift+Space, jumps, taps, final sign-off and console errors.

Check that the illustrated recap leads to a one-sentence conclusion, then a separate thank-you. Record slide numbers and evidence for each difference. A single run can vary even when the skill is unchanged. Repeat close calls before changing a rule.

## Rules worth challenging

Earlier prototypes showed these symptoms. They motivated changes, but the runs changed several variables at once.

| Earlier symptom | Current response | Single change to test next |
| --- | --- | --- |
| Repeated tables hid how requests converged. | Show the physical route and preserve object identity. | Remove the sample diagram while keeping navigation. Does variety improve without losing clear endpoints? |
| An elaborate metaphor forced developers to translate every noun. | Preserve domain terms. | Permit one short analogy in the cache case. Check whether the reader can still name the actual store doing the comparison. |
| Claim-first titles sometimes gave away predictions. | Let questions precede reveals. | Compare a question and a claim on the same frame. Hide the answer in the artwork too. |
| A return arrow ended in empty space. | Bind message paths to actors. | Check whether fixed ports cause label collisions on narrow screens. Never relax endpoint correctness. |

Other hypotheses to test separately: one step per slide may fragment a simple calculation, forced transfer examples may distract from closure, and a mandatory thank-you slide may weaken a self-study ending. Compare one instruction at a time. The short dispatch demo is a rendering sample, not a target length.
