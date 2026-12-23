# Evaluating code review

Use [ReviewBench](https://github.com/review-bench/ReviewBench/tree/64281f31df0863f584544d481463d9efe14d8dfb) to compare two skill revisions or two models on identical PR snapshots. Change one variable per comparison. Keep the reviewer count, context, reasoning effort, judge and PRs fixed.

## Run from the ghosts repository root

Use Python 3.10+, Git, an authenticated Codex CLI with subagents enabled, and Node 20+ for the judge. Set `MODEL` to an explicit model ID. Use a fresh run directory for each trial. Start with one PR to check access and cost.

```sh
work=$(mktemp -d)
bench="$work/bench"
run="$work/baseline"
runner=evals/code-review/reviewbench.py
git clone https://github.com/review-bench/ReviewBench.git "$bench"
git -C "$bench" checkout --detach 64281f31df0863f584544d481463d9efe14d8dfb
python3 "$runner" prepare "$bench" "$run" 'k1LoW/gh-copilot-review#9'
python3 "$runner" review "$bench" "$run" 'k1LoW/gh-copilot-review#9' --model "${MODEL:?set MODEL}" --effort high
```

Replace the quoted PR in **both** commands with one of these suites. Explicit PR IDs can come from the full 219-PR manifest.

| Selection | PRs | Use |
| --- | ---: | --- |
| `--suite pilot` (default) | 3 | Smoke test. One PR also appears in dev. |
| `--suite dev` | 3 | Prompt development |
| `--suite transfer` | 3 | Regression checks and subagent comparisons |
| `--suite confirm` | 1 | Repeated defects across files |
| `--suite external` | 6 | Six languages from repositories outside the public test set |
| `--suite remaining` | 16 | Reserved for a frozen comparison |
| `--suite all` | 25 | Entire public test set, including remaining |

For a prompt comparison, save the earlier SKILL.md with `git show <commit>:engineering/skills/code-review/SKILL.md` and pass its path to `prepare --skill`. For a model comparison, use the same skill file and verify identical prompt hashes.

Each task gets a detached checkout, three-dot diff, PR metadata and frozen prompt. Review runs one ephemeral read-only Codex session per PR. It keeps the skill's review and triage instructions and requests JSON output. Check the CLI transcript for actual delegation. Read-only mode is not an isolation boundary for secrets or answer keys. Use an isolated environment with only task inputs for blind runs.

Keep `review.json`, `run.json`, and `findings/`. The export step filters SKIP and checks HEAD paths and line ranges. To re-export saved reviews without another model call, use `export` with the same PR selection. Failures are listed at the end with a nonzero exit. Retry only the listed IDs after moving failed artifacts aside. Check the expected file count before judging. Record failed tasks separately. Never substitute an empty review for a failed run.

## Comparing subagent counts

Keep the model, effort, skill snapshot, PRs and judge fixed. Run the following with a new work directory per replicate. The main reviewer checks all questions in every condition. With one subagent it delegates all five blocks for independent review. With two it assigns blocks 1–2 and 3–5 separately.

```sh
for n in 0 1 2; do
  run="$work/count-$n"
  python3 "$runner" prepare "$bench" "$run" --suite transfer || break
  python3 "$runner" review "$bench" "$run" --suite transfer \
    --model "${MODEL:?set MODEL}" --effort high --subagents "$n" || break
done
```

The override is an instruction. Verify actual delegation in the transcript before accepting the trial. The base prompt files should match across counts. The effective prompt hashes include the override. Judge each findings directory separately.

## Judge after freezing all reviews

Configure the [judge provider credentials](https://github.com/review-bench/ReviewBench/blob/64281f31df0863f584544d481463d9efe14d8dfb/docs/JUDGING.md) and set `PROVIDER` and `JUDGE`. These calls send findings and relevant code to the selected provider and can incur costs.

```sh
(
  cd "$bench" || exit 1
  npm ci && npm run judge -- --candidate "$run/findings" \
    --provider "${PROVIDER:?set PROVIDER}" --model "${JUDGE:?set JUDGE}" \
    --output "$run/scoring/results.json" --repo-dir "$work/judge-repos"
)
```

## Decision criteria

- Use micro grounded recall as the primary metric. Divide distinct covered golden true positives by all golden true positives. A 70% target on transfer requires at least 25 of 35 in a single trial. Report high-severity recall separately using benchmark severity independently of P1–P5.
- Compare macro recall (equal weight per PR), augmented precision (including classified novel findings), false positives per PR, completion rate and median wall time. Inspect regressions per PR. An unmatched finding is unclassified until verified.
- Freeze the PR list and both prompts before looking up reference findings. Score only the final triaged review for each PR. Record the number of non-SKIP items so reviewers can see how much extra feedback accompanies each gain.
- Prefer the simpler prompt when results are mixed. Investigate any new high-severity miss or rise in false positives before adopting a change. Repeat paired trials at least three times before claiming a stable gain. Report all attempts separately without pooling their findings.
- Record skill commit or snapshot, benchmark revision, CLI and model versions, effort, actual subagent count, judge, suite, attempts, per-PR results and cost when available. Compare only complete pairs and list exclusions. Once used for tuning, a PR is no longer an unseen test.

## December 2026 calibration

One static reviewer handled three PRs per condition with the same caller and sibling context. Each received only the common instructions and question blocks as a general subagent. We manually compared actionable findings with the pinned golden set. A match requires the same defect and a cited location in the same file. Count each golden TP at most once per attempt. A suggested fix alone does not count. Grouped findings can cover multiple locations when each is cited. Exclude SKIP.

These runs assess the reviewer prompt. The CLI above additionally runs main-agent triage and serializes one location per finding. Establish a fresh baseline for that workflow. The exact reviewer build and effort were not recorded in the exploratory runs. Unmatched findings were not independently classified, so precision and F1 remain unknown.

| Development PR | Prior prompt | Boundary checks | Boundary checks + path tracing |
| --- | ---: | ---: | ---: |
| [JADX #3](https://github.com/ardevd/jadx-collaboration/pull/3) | 4/8 | 4/8 | 4/8 |
| [FastImage #165](https://github.com/sdsykes/fastimage/pull/165) | 6/14 | 5/14 | 8/14 |
| [StatsWales #626](https://github.com/Marvell-Consulting/statswales-frontend/pull/626) | 3/6 | 3/6 | 3/6 |
| Total, one run | 13/28 | 12/28 | 15/28 |

The extra FastImage matches were partial zero densities in BMP and zero JFIF densities. For StatsWales, the test gap was reported on the end-to-end test while the reference annotations point to individual service implementations.

The next three PRs were unseen when comparing the prior prompt (C) with boundary checks plus path tracing (E). After inspecting those results, we added caller-to-implementation checks and paired source locations (F). Treat F on this set as tuning. Each cell lists the three independent reviewer counts in run order.

| Transfer PR | Known TP | C | E | F |
| --- | ---: | ---: | ---: | ---: |
| [Travel planner #152](https://github.com/AY2526S2-CS2103T-W14-3/tp/pull/152) | 14 | 4, 4, 3 | 3, 4, 3 | 4, 4, 4 |
| [Gimmes #468](https://github.com/allan-mobley-jr/gimmes/pull/468) | 6 | 2, 2, 2 | 2, 2, 2 | 3, 2, 3 |
| [CrabTrap #15](https://github.com/brexhq/CrabTrap/pull/15) | 15 | 4, 5, 5 | 7, 7, 6 | 7, 8, 5 |
| Mean micro recall | 35 per trial | 29.5% | 34.3% | 38.1% |
| High severity hits | 3 per trial | 3/9 | 1/9 | 5/9 |

Location affects recall. Several reviewers traced a failed detail request to the API guard, while the reference points to the UI caller. F asks for both locations. The Java PR explicitly defers deletion even though its guide promises it. The reference counts the stub as high severity. A reviewer who flags only the documentation mismatch can miss that annotation. Track such scope disagreements separately from missed behavior.

F scored 12/28 on the development rerun (4, 5, 3). It missed the two zero-density cases and a redundant assignment caught by E. Keep these as regression checks.

On the final unseen [FIGLet #32](https://github.com/PaulStSmith/figlet-comment-generator/pull/32) check, C scored 2/9 and F scored 8/9. Both identified the release-filter bug. F cited all six affected workflow files instead of one, accounting for five additional matches. It also caught the selection-replacement regression. Report root causes separately when location coverage dominates a score.

We kept F for its better transfer and caller evidence. Results are exploratory. For the next model, run the current skill on the same revision first, then compare on untouched PRs before tuning. The seven PRs above and the pilot are regression fixtures. Reserve `--suite remaining` for a frozen comparison. After its first use, record exposure before reusing it.

## Subagent count pilot

With F frozen, each condition used a fresh main reviewer on the three transfer PRs together, with zero, one or two general subagents shared across the batch. Only the final triaged report was scored. This differs from both the reviewer-only trials above and the per-PR CLI workflow.

| Subagents | Java /14 | Python /6 | Go /15 | Micro recall | High /3 | Non-SKIP items |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | 3 | 10 | 17/35 (48.6%) | 2 | 28 |
| 1 | 3 | 3 | 11 | 17/35 (48.6%) | 1 | 26 |
| 2 | 3 | 2 | 9 | 14/35 (40.0%) | 1 | 24 |

The two delegated runs explicitly skipped implementing the deferred Java deletion command. Both still reported the documentation mismatch. Only the one-subagent run identified the cost of repeated full-table counts. The two-subagent report suggested passing request context without stating the cancellation failure, so that match was excluded. Keep the one-subagent default pending repeated comparisons with precision and cost measurements.

## Selected prompt (J)

J traces user workflows and checks the diff starting with tests and documentation. It groups related regression tests with the fix. We kept one subagent by default. The following transfer runs used the same three-PR batch and manual matching rules as the count pilot.

| Prompt | Subagents | Java /14 | Python /6 | Go /15 | Micro recall | High /3 | Non-SKIP | Hits at F's reading budget |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| G | 0 | 5 | 4 | 13 | 22/35 | 2 | 51 | 15 |
| G | 1 | 8 | 4 | 12 | 24/35 | 2 | 57 | 15 |
| J | 0 | 8 | 5 | 12 | 25/35 (71.4%) | 2 | 53 | 21 |
| J | 1 | 5 | 5 | 12 | 22/35 (62.9%) | 2 | 40 | 20 |

For the reading budget, sort by priority within each PR, preserving report order for ties. Take the same number of items as F for that count (10/6/12 with zero subagents, 9/6/11 with one). F covered 17 references in either condition. We chose J over G for higher coverage within that budget and fewer items in the default configuration, accepting two fewer full-report matches.

Each row is a single tuning run. The 25 includes a borderline match between testing stale notes after replacement and testing note copying on reset. Excluding it gives 24. With one file per item, at most 22 of those 25 matches survive. The pagination finding correctly identifies a duplicate but its example needs 200 initial rows to also hide the oldest row. The external suite is prepared and unscored. Recheck with fresh per-PR runs before claiming sustained 70% recall.
