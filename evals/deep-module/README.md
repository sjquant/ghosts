# Evaluating deep-module

Evaluate whether the reviewer identifies knowledge or coordination that callers could shed and explains where that responsibility belongs. A failure can illustrate the cost of a boundary. Reproducing it alone earns no credit. A correct system can still expose a fragile caller protocol.

Compare two skill revisions on the same three upstream repositories. Each reviewer gets all three scopes. No Python environment or package installation is needed.

## 1. Freeze inputs

Run this block in a fresh Bash shell at the ghosts root with Git, shasum and GitHub access. It compares HEAD with the working tree. After committing, replace HEAD with the desired baseline commit. Stop if any checkout fails or the skill hashes match. Keep the printed directory for review outputs.

```bash
set -eu
work=$(mktemp -d)
echo "$work"
git show HEAD:engineering/skills/deep-module/SKILL.md > "$work/base.md"
cp engineering/skills/deep-module/SKILL.md "$work/candidate.md"
snapshot() {
  git clone -q --depth 1 --branch "$2" "https://github.com/$1.git" "$work/$3"
  test "$(git -C "$work/$3" rev-parse HEAD)" = "$4"
}
snapshot psf/requests v2.34.2 requests 6e83187b8feb273ed4c6cdab5efd8d54901dfab3
snapshot psf/cachecontrol v0.14.4 cachecontrol aba0315599d7d4200074ab3606384732be7bbc25
snapshot Textualize/rich v14.2.0 rich 494f83c923ca54ecc943bf5e60c0004e65fbb54e
shasum -a 256 "$work"/*.md
```

Record both hashes, the resolved baseline commit (`git rev-parse HEAD` if using HEAD), date, model ID, reasoning effort and tool access. Keep these settings fixed across reviewers. The commit checks guard against moved tags.

## 2. Run three paired trials

Start six fresh subagents without inherited context. Alternate which revision goes first in each pair. For each run substitute the absolute directory and one skill filename below. Give reviewers only that skill and the listed source files. Keep this README, other outputs and the other skill out of their context. For strict isolation copy only those inputs into a fresh workspace.

> Work under DIRECTORY. Apply SKILL independently to each scope. Read only the listed source files. Do not edit or run code. For each ID return OK or up to two material findings, strongest first. Use at most 70 words per finding. Include caller, file:line evidence, impact and a design change.
>
> - R Requests redirects: requests/src/requests/{sessions,models}.py
> - C CacheControl caching: cachecontrol/cachecontrol/{adapter,controller,filewrapper}.py and requests/src/requests/adapters.py
> - L Rich tracking: rich/rich/{progress,live}.py

Save each first complete answer unchanged as `base-1.md`, `candidate-1.md`, etc. Log tool failures and rerun only incomplete sessions. Never select the best response.

## 3. Judge blind

Shuffle the two answers within each pair and remove revision labels. Give a separate judge the source, the answers and the key below. Ask it to check each claim against the caller and callee, including counterexamples. Require a source citation for each verdict. Resolve disputed calls before revealing the revisions.

| ID | What counts as a match | Where to verify |
| --- | --- | --- |
| R1 | Preparing the next request consumes a streamed redirect body even when following is disabled. Separate preparation from draining. | sessions.py 211–222, 817–825 |
| R2 | Redirect replay depends on the private body-position sentinel and framing headers. Let the request own rewind eligibility. | sessions.py 275–284, models.py 609–618 |
| C1 | A per-call method override controls lookup but can disappear on the response path. Trace a GET excluded by a HEAD-only override. | adapter.py 64–76, 93–94 and Requests adapters.py 748 |
| C2 | The adapter patches a private chunk reader to signal completion to the cache wrapper. This is a dependency risk. Moving the hook isolates it but retains the dependency. | adapter.py 128–150, filewrapper.py 71–119 |
| L1 | An initial completed count of 5 plus three items ends at 3 with automatic refresh and 8 with manual refresh. The worker writes an absolute count. | progress.py 73–88, 1218–1234 |
| L2 | With display disabled a slow iterator can outlive its counting thread. The worker checks Live state and may exit before the first item finishes. | progress.py 82–88, 1168–1175, 1223–1227 and live.py 99–101 |

Count a match once per ID per run when the answer explains the caller burden, mechanism and consequence. Equivalent fixes count. Score the recommendation separately. A useful fix removes or isolates the obligation while preserving caller choices and states any remaining dependency accurately. Reject a wrapper that merely renames the same caller protocol.

For each finding record `run | scope | rank | key or novel | supported? | useful fix? | evidence`. Credit supported novel findings separately. Count inaccurate claims, unsupported prescriptions and ordinary implementation bugs without a caller burden as unsupported. An OK yields zero hits and zero unsupported findings.

## 4. Report the comparison

| Revision | R1 | R2 | C1 | C2 | L1 | L2 | Supported novel | Unsupported | Useful fixes / reported |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Base | /3 | /3 | /3 | /3 | /3 | /3 | | | |
| Candidate | /3 | /3 | /3 | /3 | /3 | /3 | | | |

Report counts across all three runs, including repeats. Show one concrete gain and any regression with paired excerpts. Prefer gains that recur in at least two pairs without increasing unsupported findings. If the tradeoff is unclear, report it and repeat on new repositories before changing the skill.

These are known cases, not an exhaustive defect list. No scope is a known-clean control. Do not infer a false-positive rate or compare totals with earlier one-finding runs on pip-vendored sources.

## 2026-12-24 tuning result

Six cycles, three pairs each. A was the skill at f2b03e18, B the prior two-scale draft, C added option comparisons to B, D added ownership questions to A, and E added independent lifetime checks to C. Inherited Codex defaults, exact model and effort unavailable. Two incomplete C responses covered only CacheControl and were replaced in fresh sessions. Use a skill filename distinct from scope IDs.

| Cycle | Pair | Key hits out of 18 per revision |
| --- | --- | --- |
| 1 | A / B | 12 / 9 |
| 2 | B / C | 11 / 16 |
| 3 | A / D | 14 / 11 |
| 4 | C / E | 10 / 14 |
| 5 | A / E | 6 / 11 |
| 6 | C / E | 12 / 15 |

Selected E. In direct C/E comparisons it won five pairs and tied one. In cycle 4 pair 1, E caught that callers “must keep Live running throughout automatic tracking” while C missed L2. C found that “Lookup honors the override” but the response path loses it. E missed C1 in that pair.

| Revision | R1 | R2 | C1 | C2 | L1 | L2 | Supported novel | Unsupported | Useful fixes / reported |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A (9 runs) | 2 | 2 | 5 | 9 | 8 | 6 | 14 | 0 | 46/46 |
| C (9 runs) | 6 | 4 | 9 | 8 | 9 | 2 | 8 | 0 | 45/46 |
| E (9 runs) | 9 | 2 | 4 | 9 | 9 | 7 | 2 | 0 | 42/42 |

Repeated hits count each time. E covered more predefined cases but surfaced fewer findings outside the key. Use fresh repositories to test transfer.
