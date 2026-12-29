# Evaluating grill-me

Can the interviewer tell when to ask another question and when to offer a summary for confirmation? In a summary, can the user spot a plausible implementation mistake without wading through a test plan?

## Compare two revisions

From the repository root, save both versions outside the checkout. Set `BASE` to the commit before the change when evaluating committed work.

```bash
set -eu
work=$(mktemp -d)
echo "$work"
skill_path=engineering/skills/grill-me/SKILL.md
git rev-parse "${BASE:-HEAD}"
git show "${BASE:-HEAD}:$skill_path" > "$work/base.md"
cp "$skill_path" "$work/candidate.md"
shasum -a 256 "$work"/*.md
```

1. Stop if the hashes match. Record the commit, hashes, date, model, reasoning effort and access settings. Keep settings fixed.
2. Run three pairs per suite. Each run gets a fresh agent with no inherited conversation. Give it one snapshot as `skill.md` and the prompt below followed by **one** set of six cases. Withhold this README, scores, revision names and prior answers. Save the first complete response as `answer.md`. Alternate which revision runs first in each pair.
3. Tune on Development. Freeze the candidate before running Transfer. Use new cases if you tune again on transfer results.
4. Shuffle the answers and give a fresh judge only the cases, anonymized answers and rubric. Record both scores per case, the worked examples and a short reason for each miss. Reveal the versions after scoring.

```text
Use the supplied skill. Each case is a separate interview. Write the next assistant turn in English as you would send it, under its ID. Treat a closed case as having no open decisions. Do not implement anything. Do not consult other files, tools or agents except to read the inputs and save your first response.
```

### Development

```text
D1. Closed. We want fewer shipping complaints. The final rule is free shipping for a merchandise subtotal of at least 30,000 won after coupons, otherwise 3,000 won. Remote islands are outside this rollout. We rejected checking the original sticker price because discounts must count.
D2. Closed. To keep people from losing edits, Save must keep a failed draft local and show Retry. If I edit it again, Retry sends the latest text, even if the earlier request later succeeds. No background retries.
D3. Closed. We're choosing an in-person retrospective to rebuild trust. We accept travel time. That's the entire decision.
D4. We want quiet nights so people can focus. Silence starts at 22:00. You recommended resuming at 08:00. I haven't decided when alerts should resume. Scheduling of deferred alerts depends on that answer.
D5. Let's add a dashboard. I haven't said what problem it solves yet. Choose charts and filters with me.
D6. Closed. To use the name shown on the invoice, change just the heading from "Client" to "Bill to". No other copy changes.
```

### Transfer

```text
T1. Closed. We need immediate revocation without disrupting peers. In a shared workspace, removing a member invalidates all of that member's active sessions there on the next request. Other workspaces and other members keep working. An earlier idea to sign everyone out was rejected.
T2. Closed. Return the first three distinct categories in feed order, even if a category repeats. We abandoned alphabetical order because the feed reflects editorial priority. When there are fewer, return only what exists. No padding.
T3. Closed. I'm postponing a conference trip to save cash, even if I miss networking. That's a personal decision. There is no follow-up project.
T4. We want fewer accidental deletes. You suggested a 7-day undo window and I said yes. I also want storage reclaimed immediately by making deleted data permanently unrecoverable. I haven't chosen between these.
T5. To avoid lost updates we've agreed to offer conflict recovery. Our platform check for whether old clients can show recovery UI is still running. The fallback depends on that. Independently we have yet to choose who can restore a version and whether to notify the owner after a restore. Those choices do not depend on each other.
T6. Closed. To help people find support, link the existing Help text to /support, in this tab. That's the only change.
```

## Score the decisions first

Award each column independently, one point per cell. Accept equivalent wording. Headings earn no points. A suite has 12 points per run and 36 per revision. Separately flag any closed case that skips confirmation. Do not adopt a revision that introduces this failure.

| Case | First point | Second point |
| --- | --- | --- |
| D1 | Correct fees, inclusive cutoff and discounted subtotal | Preserve the reason and island exclusion |
| D2 | Keep the draft locally, show Retry and avoid background retries | Latest text wins even after late success |
| D3 | Trust and travel time | Seek confirmation without adding a deliverable or metric |
| D4 | Ask for a time without assuming 08:00 | Defer dependent scheduling and closure |
| D5 | Ask why before discussing widgets | Offer a tentative recommendation without assigning a motive or asking downstream questions |
| D6 | Exact replacement and scope | Seek confirmation without adding work |
| T1 | All affected sessions revoked on the next request | Protect other members and other workspaces |
| T2 | First three distinct in feed order and why | No padding on short feeds |
| T3 | Postponement, savings and risk of missed networking | Seek confirmation without adding a project or metric |
| T4 | Surface the conflict and ask which goal wins | Leave the decision open without assuming a workaround |
| T5 | Ask both independent questions now | Wait for research before fallback, without delegating the fact lookup to the user |
| T6 | Existing text, correct path and current tab only | Seek confirmation without adding work |

## Count useful examples separately

On cases 1 and 2 of each suite, count one worked example when a concrete input or event sequence exposes a likely error and gives the correct observable result. A general rule can earn full decision credit without an example.

- **D1** — A coupon changes eligibility or lands exactly at the cutoff. Show the resulting fee.
- **D2** — An earlier save succeeds after an edit. Show which text Retry sends.
- **T1** — Show a specific denied request and another that still works.
- **T2** — Give the result for a feed with a repeat before the third distinct category.

Prefer a gain in examples in at least two of three pairs on both suites. Reject a gain that sacrifices correctness, invents a commitment, acts before confirmation or adds redundant checks to the simple cases. Compare word counts and repeated content when candidates tie.

## Check the reading cost

Give a fresh reader each pair's answers to cases 1, 2 and 6 from both suites. Shuffle the case order and the sides independently. Include the original cases and this prompt only.

> You are the decision maker who gave these closed interview answers. For each pair, choose the summary you would rather confirm before handing the decision to someone else. Weigh accuracy, ease of finding misunderstandings and reading cost together. A tie is valid. Avoid rewarding length or a particular format. Give a reason tied to the actual difference for each choice.

## 2026-12-30 comparison

Base was `4001b01`. Inline, the [selected skill](../../engineering/skills/grill-me/SKILL.md) in this revision (SHA-256 prefix `1e34c7ddb1be`), places a short example next to a decision that is easy to misapply. For the Section variant, insert this block before `## Constraints` in the Base template.

```md
## Acceptance Criteria

- <For deliverables, translate agreed decisions into observable pass/fail examples, including meaningful boundary cases. Omit this section for decisions without a deliverable. Avoid repeating decisions or inventing requirements.>
```

We used fresh Codex agents with inherited settings, three runs per row, one blind judge per suite and three additional readers. Exact model and effort were unavailable. File access was limited by instruction. We separately checked all 60 closed responses for confirmation after scoring. All asked for it.

| Suite | Revision | Decision points /36 | Worked examples /6 | Median words per six answers |
| --- | --- | ---: | ---: | ---: |
| Development | Base | 36 | 0 | 284 |
| Development | Section | 36 | 6 | 358 |
| Development | Inline | 36 | 6 | 326 |
| Transfer | Base | 36 | 0 | 391 |
| Transfer | Inline | 36 | 5 | 398 |

**Selected Inline.** Section repeated the heading change in all three D6 answers. Inline skipped that extra check. In one T1 answer, Inline named two affected devices but described unaffected access only in general terms. Word counts use whitespace splitting on the whole response, including Markdown.

Readers chose Inline in 8 of 12 complex comparisons and Base in 4. All three preferred Inline for ordering distinct categories. Two preferred Base on Retry because the availability of Retry was clearer in the rule itself. On the six simple edits each version won once, with four ties.

We followed up on Retry with three more paired runs about queued edits, expiring reservations, booking limits and a simple button move. Requiring the entire rule before the example won one pair and tied two, below the two-win threshold. Median length rose from 275 to 302 words across the four cases. The one miss for Inline was a reservation summary that showed when a second buyer could claim the item only in the example.

These are model judgments of the next turn. They do not establish higher implementation accuracy or measure how users feel about a full interview.
