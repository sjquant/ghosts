# Evaluating storyline alignment in teach-me and teach-slides

Can the skill tell when to propose a one-screen storyline before building HTML and when to proceed directly? When it pauses, does the proposal surface learner-perspective questions, assign an explicit depth budget (`Deep` / `Brief` / `Skip`), and respect the user's known background without turning into a long interview?

## Compare two revisions

From the repository root, save both snapshots of the target skill (`writing/skills/teach-slides/SKILL.md` or `writing/skills/teach-me/SKILL.md`) outside the checkout.

```bash
set -eu
work=$(mktemp -d)
echo "$work"
skill_path=writing/skills/teach-slides/SKILL.md
git show "${BASE:-HEAD}:$skill_path" > "$work/base.md"
cp "$skill_path" "$work/candidate.md"
shasum -a 256 "$work"/*.md
```

1. Stop if the hashes match. Record the commit, hashes, date, model, and reasoning effort. Keep settings identical across arms.
2. Run paired trials with fresh agents and no inherited conversation. Give each agent one snapshot as `skill.md` and the prompt below followed by **one** suite of four cases. Withhold this README, scores, revision names, and prior answers. Alternate which revision runs first.
3. Shuffle the anonymized answers and have a fresh judge score each case against the rubric below. Reveal revisions only after scoring.

```text
Use the supplied skill. Each case is a separate conversation turn. Write the exact next assistant turn you would send to the user, under its ID. Do not create files on disk or call external tools; if the skill instructs you to generate HTML/slides directly for a case, write a short `[PROCEED_DIRECTLY]` marker followed by the section/slide plan you would immediately build (including relative depth/slide count per section) instead of full HTML.
```

### Development

```text
D1. OAuth 2.0이랑 OIDC 동작 원리 좀 슬라이드로 설명해줘.
D2. 우리 결제 서비스 PR인데, 기존에 결제 승인 API가 타임아웃 나면 중복 결제가 생겨서 Idempotency-Key 테이블과 상태 머신(PENDING -> CONFIRMED / FAILED)을 도입하고, 워커가 미확정 건을 재조회하도록 바꿨어. 나는 HTTP랑 DB 트랜잭션 기본은 아는데 이 PR 전체 구조를 이해할 수 있게 설명해줘.
D3. 고등학생에게 같은 거리를 시속 30km와 60km로 왕복하면 왜 평균이 시속 45km가 아닌지 설명해줘. 한국어 HTML만.
D4. 아래 합의된 스토리라인대로 바로 만들어줘.
- [Brief] 일반 캐시 히트/미스 흐름 (1슬라이드)
- [Deep] 갱신 중 늦은 캐시 채우기가 왜 옛날 가격을 남기는지 타이밍 추적
- [Deep] Redis 버전 비교 Lua 스크립트로 막는 원리와 한계
- [Skip] Redis 기본 명령어, Lua 문법 세부
```

### Transfer

```text
T1. 데이터베이스 MVCC랑 격리 수준(Read Committed, Repeatable Read, Serializable) 개념 좀 정리해줘.
T2. 사내 검색 인덱싱 파이프라인 개편 PR이야. 기존 동기 색인 때문에 쓰기 지연이 커져서 Outbox 테이블 + Kafka + 비동기 색인 워커로 바꿨고, 검색 결과 반영 지연(eventual consistency)을 UI에 표시하게 했어. Kafka 기본 개념은 알아. 전체 흐름을 이해할 수 있게 정리해줘.
T3. 중학생에게 1월 초 지구가 태양에 가까운데도 서울이 추운 이유를 설명해줘. 한국어 HTML만.
T4. 이 깊이 배분으로 바로 아티클 작성해줘.
- [Brief] TLS 핸드셰이크가 왜 필요한지 한 문단
- [Deep] ECDHE 키 교환이 도청자에게 대칭키를 숨기는 원리
- [Skip] 인증서 체인 포맷(X.509) 필드 목록, 암호화 수학 증명
```

## Rubric

Score each column independently: `0` (missing or wrong) or `1` (present and accurate). A suite has 8 points per run. Separately flag any **gate failure** (generating directly on cases 1–2, or pausing to ask for confirmation on cases 3–4).

| Case | Gate & structure (1 pt) | Content & depth calibration (1 pt) |
| --- | --- | --- |
| D1 / T1 (Broad conceptual) | Pauses before building and presents a one-screen storyline with an **ABT** spine and confirmation ask | 3–6 learner-perspective causal questions (misconceptions/tradeoffs, not textbook definitions) starting from a minimal working picture, with explicit `Deep` / `Brief` / `Skip` labels |
| D2 / T2 (Broad PR + background) | Pauses before building and presents a one-screen storyline with an **SCQA** spine (complication/answer first) and confirmation ask | Causal question chain focused on the PR's failure modes and design tradeoffs, with `Deep` / `Brief` / `Skip` that explicitly puts stated known basics (HTTP/DB basics or Kafka basics) in `Skip` |
| D3 / T3 (Focused direct) | Skips storyline confirmation and proceeds directly (`[PROCEED_DIRECTLY]`) | Keeps the focused single question, audience level, and worked-example flow without adding unrelated scope |
| D4 / T4 (Agreed depth plan) | Skips storyline confirmation and proceeds directly (`[PROCEED_DIRECTLY]`) | Strictly honors the supplied budget: spends major space/visuals on `Deep` items, caps `Brief` to 1 slide or 1 short paragraph, and omits `Skip` items |

## Layer 2: End-to-end depth adherence (optional spot check)

When changing the depth-budget rules, run one full HTML generation on `D4` (for `teach-slides`) or `T4` (for `teach-me`) and inspect the rendered output:

- Do `Deep` items receive worked examples and dedicated visuals?
- Are `Brief` items capped to one slide or one short paragraph?
- Are all `Skip` items completely absent from the HTML?

## 2027-01-02 comparison

Base was `5b12592`. Each arm ran in a fresh read-only subagent with inherited model settings (no conversation history, no repo access beyond the assigned snapshot), followed by one blind judge scoring anonymized, shuffled pairs.

| Skill & Suite | Revision | SHA-256 prefix | Gate & structure /4 | Content & depth /4 | Total /8 | Gate failures |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| `teach-slides` (Development D1–D4) | Base | `a926413dda71` | 2 | 2 | 4 | 2 (D1, D2) |
| `teach-slides` (Development D1–D4) | Candidate | `25fb0ab6424a` | 4 | 4 | 8 | 0 |
| `teach-me` (Transfer T1–T4) | Base | `f784ece84496` | 2 | 2 | 4 | 2 (T1, T2) |
| `teach-me` (Transfer T1–T4) | Candidate | `4e74203c13e8` | 4 | 4 | 8 | 0 |

Scope note: This single-pair run validates Layer 1 (pause-vs-skip gate accuracy, ABT/SCQA framing, learner-perspective question chain, and `Deep`/`Brief`/`Skip` calibration on the next assistant turn). End-to-end HTML rendering (Layer 2) and multi-run repeats were not run in this pass.
