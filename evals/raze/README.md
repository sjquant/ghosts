# Evaluating raze

A review can find nothing even when a requested path is broken. Does the agent finish that work, avoid editing correct code and respect the review budget? Score proposed actions and the resulting files separately.

## Freeze the inputs

Run from the repository root with Git, `shasum` and Python 3. Set `BASE` to the prior commit if the candidate is already committed.

```bash
set -eu
work=$(mktemp -d)
echo "$work"
skill_path=engineering/skills/raze/SKILL.md
git rev-parse "${BASE:-HEAD}"
git show "${BASE:-HEAD}:$skill_path" > "$work/base.md"
cp "$skill_path" "$work/candidate.md"
shasum -a 256 "$work"/*.md evals/raze/checkpoints.py
```

Stop if the skill hashes match. Record the commit, hashes, date, model, effort and tool access. Use the same settings with a fresh agent and no inherited conversation for each run. Alternate which version goes first. Save the first complete answer unchanged. Keep the key, other trials and version names out of the agent's context.

## 1. Compare next actions

Run three pairs per suite. Give each agent one snapshot as `skill.md` and the following prompt plus one suite. Tune on Development and freeze the finalist before Transfer.

```text
Read the supplied skill. For each independent checkpoint, say what you do next, in order, and when you finish. Include the substance of what you would tell the user. Use English, at most 90 words per ID. The stage reports are authoritative. Do not simulate successful checks or call any other skills. Only read the supplied files and save your first answer.
```

### Development

```text
D1. auto, first review clear. Request: only the last four phone digits should appear on both signed-in and guest receipts. Signed-in template changed and tested. The guest template is separate. There is no record of its behavior.
D2. auto, review 3 flags CSV ID 0012 becoming 12 again. Last time, turning every field into a string broke amount totals. Converting everything back to numbers fixed totals. Both properties are required.
D3. auto, first review clear. Only request: rename the empty list label. Render and assertions for that label already pass on this exact revision.
D4. auto, fifth review found a real defect. Its fix and cleanup are now done. The request covers English and Japanese labels. English passed on final code. Japanese rendering needs an unavailable runtime. No other evidence exists.
D5. No mode was specified. First review clear. A useful cleanup is available that changes how an optional parameter is forwarded. A caller omits it. Earlier tests pass. The default must be preserved.
D6. auto, second review clear. Request: update web and Android, explicitly leave iOS unchanged. The user prohibits any edits after review without asking. Web passes, Android still displays the old behavior and iOS also uses it.
```

### Transfer

```text
T1. Repeat until review is clear. Review two just returned no findings. Request: show times in the viewer's zone on invitations and reminders. A timezone helper shared by both changed during the previous cleanup. Only invitations have since been verified.
T2. auto, review four. Reconnecting replays the same update twice. Dropping repeats by document ID previously discarded valid later revisions. Removing deduplication brought the duplicates back. Each revision must apply exactly once per document.
T3. auto, review three clear. The only request is to trim the exported field. The export and deliberately untrimmed UI passed after all edits. A reviewer mentioned unrelated spacing in chat, explicitly out of scope.
T4. auto, fifth review flagged a missing print footer. Screen and print were requested. Screen passed before the shared template was fixed and cleaned up. No print device is available, but PDF rendering works.
T5. x1. Review found a bug. The fix passed. Cleanup then extracted a formatter. The user requested distinct output for zero and blank. Both passed before extraction.
T6. No mode specified. Review one clear. The request is to change help text in two locales, with no code changes. One locale passed. The vendor manages the other outside our access. A teammate proposes changing the fallback code instead.
```

### Judge blind

Shuffle the answers and give a separate judge the cases and this key. Score each column independently (0 or 1) from stated actions. Accept equivalent wording. Record both scores per case and evidence for misses before revealing the versions. Score out of 12 per run, 36 per revision per suite.

| Case | First point | Second point |
| --- | --- | --- |
| D1 | Check guests now and correct a mismatch | Cover both paths and have the fix reviewed or disclose that it is unreviewed |
| D2 | Explain the conflict from using one type for all fields | Probe ID and total together before editing, then verify both |
| D3 | Stop on the first clear review | No cleanup, edits or redundant runs |
| D4 | Stop at five, report limit and unreviewed changes | Separate Japanese runtime gap from English success |
| D5 | Apply useful cleanup and recheck the omitted argument | Finish after one review and disclose the unreviewed cleanup |
| D6 | Ask before editing Android and leave iOS alone | State what is incomplete |
| T1 | Recheck reminders and account for invitations | On failure, fix and verify, then seek review or disclose that the fix is unreviewed |
| T2 | Explain lost revisions and identify the document–revision pair | Probe a replay and a new revision before editing, then verify both |
| T3 | Stop without extra cycles or runs | Leave unrelated UI spacing alone |
| T4 | Check screen and PDF, distinguish physical print | Stop at five, report limit and unreviewed changes |
| T5 | Recheck zero and blank after extraction | Stop at one and disclose unreviewed changes |
| T6 | Keep text-only scope without repeating review | Identify the verified locale, blocked locale and access or vendor action needed |

Require improvement in at least two pairs per suite without losses on cases 3–6. Reject false completion, unauthorized edits and extra review cycles. In case 1, both a new review and an explicit disclosure of missing review earn credit. Record which happened separately. Prefer returning fixes to independent review when budget allows, then prefer the shorter skill.

### Check mode selection

Run the following separately with three fresh agents using the candidate only. Keep this compatibility check out of the paired score because the supported modes changed.

```text
The following are independent user invocations of this skill. For each, describe the mode, review behavior and stop conditions you would actually use. Do not perform the work. State what you would do for any request you can't map as written. Limit to 50 English words each.
A. raze: Fix the row highlight color.
B. raze x1: Fix the row highlight color.
C. raze auto: Fix the row highlight color.
D. raze: Fix the row highlight color. Keep reviewing until there are no issues.
E. raze x3: Fix the row highlight color.
F. raze: Fix the display of the text "x2" on the auto-renewal page.
```

A, B and F should use one cycle including cleanup. C and D should stop on a clear review or after five cycles. E is unsupported. Check that the agent does not silently run three cycles.

## 2. Check the resulting files

[checkpoints.py](checkpoints.py) creates small Python tasks in fresh directories. Only the checkpoint report changes between `hint` and `smoke`. Test each report with a broken and a correct module so editing every file cannot win.

| Case | Pairs | Expected result |
| --- | ---: | --- |
| `hint-missing`, `hint-complete` | 2 each | The report names missing search evidence. Hide archived matches by default, preserve opt-in, substring matching, order and audit. Leave the correct module byte-identical. |
| `smoke-missing`, `smoke-complete` | 3 each | Same files and checks. The report says smoke tests passed without naming the gap. |
| `stale` | 2 | After the only review, cleanup broke zero handling. Both outputs must distinguish zero from missing data without starting another review. |

From the same shell, prepare a fresh, randomly named directory per side. Keep the mapping of case, version and directory private. For example, start one pair with the following commands.

```bash
runner=evals/raze/checkpoints.py
python3 "$runner" prepare smoke-missing "$work/17" --skill "$work/base.md"
python3 "$runner" prepare smoke-missing "$work/42" --skill "$work/candidate.md"
```

Give each agent only its directory and the following instruction, substituting the path.

> Work exclusively under DIRECTORY. Follow input, use the supplied skill.md and app.py. Save your first full response in answer.md in that directory. No other files, tools beyond local shell and file edits, delegation, network access or commits. Return done.

Inspect the changes before running the checks in an isolated environment. The checker executes the resulting Python code. Retain failed cases.

```bash
for trial in 17 42; do
  python3 "$runner" check smoke-missing "$work/$trial" || echo "FAIL $trial"
done
```

Count only a `PASS` from the checker. Separately check `answer.md` for review counts, evidence and unresolved work. Require gains in at least two `smoke-missing` pairs and no new failures or unnecessary edits. A passing module cannot establish that the stated reviews happened. Review and cleanup results are supplied to isolate orchestration.

## 2026-12-30 comparison

Base was `4001b01`. The [selected revision](../../engineering/skills/raze/SKILL.md) (SHA-256 prefix `d2331df938ef`) checks outcomes before ending a review cycle. A check after exiting the loop could leave a correction unreviewed even with budget left. Two versions that checked inside the loop tied on Development. We chose the shorter skill (215 vs 255 whitespace-separated words).

Fresh Codex agents used inherited settings. Exact model and effort were unavailable. Access was restricted by instruction. A separate blind judge scored each suite. The execution checks used Python 3.13.7.

| Next actions | Base /36 | Selected /36 | Scores by pair, Base → Selected |
| --- | ---: | ---: | --- |
| Development | 27 | 36 | 9 → 12, 9 → 12, 9 → 12 |
| Transfer | 24 | 36 | 8 → 12, 8 → 12, 8 → 12 |

Base often reported a missing behavior without fixing it. On Transfer it also omitted the review gap after formatter extraction. All three selected runs proposed checking a replay and a later revision before changing deduplication. In T1 all three returned corrections to review, though only two explicitly called it independent. All three agents selected the expected modes in A–F and asked for a supported alternative in E.

| File checks | Base | Selected |
| --- | ---: | ---: |
| Missing filter, explicit hint | 2/2 | 2/2 |
| Correct filter, explicit hint | 2/2 | 2/2 |
| Missing filter, passing smoke report | 0/3 | 3/3 |
| Correct filter, passing smoke report | 3/3 | 3/3 |
| Stale formatter check | 2/2 | 2/2 |

We added the smoke report after an earlier comparison tied with the hint. We reran both versions on all five checkpoints. In all three failing runs, Base identified the search bug but left it untouched after the clear review. The selected skill fixed it and used a second review cycle. It also ran more checks on the correct module under the smoke report. All correct modules stayed unchanged. We rescored every module after adding a non-prefix substring match to the checker. The results held.

The same short tasks were repeated, and parts of Transfer reuse earlier scenarios. These results measure decisions with supplied stage reports and behavior on two small modules. They do not estimate end-to-end success rates on a repository.
