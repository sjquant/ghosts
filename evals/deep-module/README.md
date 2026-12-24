# Evaluating deep-module

Evaluate whether the reviewer identifies knowledge or coordination that callers could shed and explains where that responsibility belongs. A failure can illustrate the cost of a boundary. Reproducing it alone earns no credit. A correct system can still expose a fragile caller protocol.

Compare two skill revisions on the same three upstream repositories. Each reviewer gets four boundaries per suite. No Python environment or package installation is needed.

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

For each suite start six fresh subagents without inherited context. Alternate which revision goes first in each pair. For each run substitute the absolute directory and one skill filename below. Give reviewers only that skill and the listed source files. Keep this README, other outputs and the other skill out of their context. For strict isolation copy only those inputs into a fresh workspace.

> Work under DIRECTORY. Apply SKILL independently to the four boundaries. Read only the listed source files. For each ID give one verdict with evidence (file:line), effect on the caller and recommendation if warranted. OK is valid. Max 75 words each. Review the specified boundary only.

Append **one** list below. Paths are relative to the checkout directory under DIRECTORY. Use the first suite for tuning. Freeze the candidate before running the second.

### Depth

- U CacheController.cache_url and _urlnorm, cachecontrol/cachecontrol/{controller,adapter}.py
- P pick_bool, rich/rich/{_pick,table,text,pretty}.py
- S SeparateBodyBaseCache interaction with CacheController, cachecontrol/cachecontrol/{cache,controller,serialize}.py
- R api.request between verb helpers and Session, requests/src/requests/{api,sessions}.py

### Transfer

- U requests.sessions.session(), requests/src/requests/{sessions,__init__}.py
- P get_fileno, rich/rich/{_fileno,console}.py
- S CacheControlAdapter.send and build_response method selection, cachecontrol/cachecontrol/adapter.py and requests/src/requests/adapters.py
- R CacheControl factory, cachecontrol/cachecontrol/{wrapper,adapter}.py and requests/src/requests/sessions.py

Save each first complete answer unchanged under SUITE/base-1.md, SUITE/candidate-1.md, etc. Log and replace only incomplete runs.

## 3. Judge blind

Shuffle each pair and remove revision labels. Give a fresh judge the sources, six answers and the relevant key. Require a verdict with line evidence per answer and case. Score one point for the design judgment and one further point for explaining the tradeoff with concrete evidence. Accept equivalent designs. An unrelated valid observation earns no points for this case. Record it separately.

| Depth | Judgment | Evidence for the second point |
| --- | --- | --- |
| U | Consider folding the private normalization layer into the public entry point. Keeping it after weighing that option is valid. | controller.py 66–87 has one forwarding call with the same contract. Keep public key normalization and consider override compatibility. A key mismatch alone misses the question. |
| P | Keep the shared policy. | _pick.py 4–17 preserves explicit False over later defaults. Compare table.py 760 and pretty.py 320. |
| S | Move split storage behind an entry operation or equivalent owner. | controller.py 159–164, 305–316 and 509 coordinate reads and writes. Metadata updates must retain the existing body. |
| R | Keep the one-shot request boundary. | api.py 70–71 and sessions.py 508–509, 883–886 close adapters on exceptional exit. Explicit Session users retain reuse. |

| Transfer | Judgment | Evidence for the second point |
| --- | --- | --- |
| U | Preserve the shallow alias for compatibility. | sessions.py 908 onward explicitly deprecates it. New callers can construct Session directly. |
| P | Retain best-effort descriptor lookup. | _fileno.py 6–24 handles both missing and throwing methods. None lets console.py 2060–2077 use ordinary rendering. |
| S | Carry one method policy through lookup and storage. | adapter.py 64–76, 93–94 and adapters.py 748 drop the override. Explain an effect on a specific method. |
| R | Keep the factory. | wrapper.py 30–43 mounts one configured adapter twice and preserves the supplied session or injection choices. |

## 4. Compare

Record suite, pair, revision, case, points and source evidence. Report correct judgments out of 12 and total points out of 24 per revision per suite. Compare paired results and inspect any recommendation that removes useful behavior. Prefer repeated gains without new harmful removals. Report regressions even when the total rises.

These tests name the boundary. They do not measure unaided discovery. Transfer uses different boundaries in the same projects, including a previously studied cache policy case. Use fresh projects before claiming broader gains.

## 2026-12-24 comparison

Base was ed1f3ef. Terms added only terminology to Base. Depth defined the interface tradeoff and asked what removal would cost. Final applied that test to each layer and checked what a redesign must preserve. Six fresh Codex reviewers and one blind judge per cycle used inherited defaults. Exact model and effort were unavailable. File access was instruction-limited.

| Suite | Pair | Judgments /12 | Points /24 |
| --- | --- | --- | --- |
| Depth | Base vs Terms | 9 → 9 | 15 → 14 |
| Depth | Terms vs Depth | 9 → 12 | 16 → 21 |
| Depth | Depth vs Final | 12 → 12 | 21 → 24 |
| Depth | Base vs Final | 9 → 12 | 15 → 24 |
| Transfer | Base vs Final | 9 → 12 | 13 → 24 |

Base flagged inconsistent key usage but missed the redundant normalization layer. Final distinguished the private forwarding step from the useful public API. The key favors explicit tradeoffs. For example, Base identified duplicate adapter cleanup in all three transfer reviews but earned no factory points because it never assessed the value of the factory itself. Final retained the factory and mentioned the cleanup risk in two reviews. Perfect scores here do not establish exhaustive discovery.

## Open discovery

Use this test to measure which boundaries the skill chooses. Keep the named cases above for testing judgment in isolation. Start with the two frozen skill files and the snapshot function from step 1. Use the first three projects for development. Freeze the winner before opening the last three. Once used for tuning, a repository is no longer a fresh test.

```bash
snapshot pallets/click 8.2.1 click fd183b2ced1cb5857784fe7fb22f4982f671f098
snapshot pytest-dev/pluggy 1.6.0 pluggy fd08ab5f811a9b2fa9124ae8cbbd393221151e2c
snapshot theskumar/python-dotenv v1.1.1 dotenv 16e660d384b942b11879b44500afbbe021650448

snapshot pypa/packaging 24.2 packaging d8e3b31b734926ebbcaff654279f6855a73e052f
snapshot pallets-eco/blinker 1.9.0 blinker 669f3a027828d19786e708b511277fabcd6b9532
snapshot jd/tenacity 9.1.2 tenacity 62787c34bb052d28d814bc07e5c3caed22cd73a2
```

Run three paired trials per comparison as in step 2. Substitute only the workspace, skill filename, three repository names and output path. Keep file names, expected issues and prior findings out of the review prompt.

> Under DIRECTORY read only SKILL and the three upstream checkouts REPOS. Independently apply the skill to each entire library. Choose what to inspect yourself. Read source, tests and docs as needed. Do not run project code or edit repositories. For each library return OK or up to two most consequential design findings ranked, max 95 words each. Cite file:line evidence, impact and recommendation. Save your complete first response in OUTPUT, one line per finding beginning with repository name and rank.

Pool all six responses under anonymous IDs and shuffle individual findings. A fresh judge checks source, tests and contrary evidence. Record ID, repository, rank, shared topic label, score, layer comparison flag and source evidence per finding.

| Points | Criterion |
| --- | --- |
| 0 | Unsupported premise, isolated bug or no concrete caller burden |
| 1 | Real but minor cost, displaced complexity or lost behavior |
| 2 | Consequential caller burden or duplicated decision with a viable change preserving choices |
| 3 | Also simplifies multiple real callers or paths and addresses a nontrivial constraint |

Mark OK as unscored. Flag only explicit comparisons of the caller cost of keeping, merging or removing a layer. Moving a policy alone does not qualify. This flag is independent of the score.

Compare useful findings (2–3) per pair, then report useful / reported, score-3 count, distinct useful topics and flagged useful findings. Count repeats for yield and collapse them for breadth. Prefer gains in at least two pairs without more zeroes. Inspect differences in topic coverage before adopting. A short list can score well while missing important boundaries. There is no recall denominator.

### 2026-12-24 discovery results

A was 8dc528c. B added open exploration of several operations, ranked by caller burden. C required checking two paths, D requested an explicit alternative, E requested a layer comparison when material, and F required one for the strongest finding. C through F varied B. Fresh reviewers and judges used inherited defaults, with exact model and effort unavailable. Reviews were source-only. Each entry below counts useful findings over all reported findings, including repeats.

| Cycle | A | B | Challenger |
| --- | --- | --- | --- |
| 1 | 10/16 | 16/16 | |
| 2 | | 17/18 | C 11/11 |
| 3 | | 16/16 | D 12/12 |
| 4 | | 16/16 | E 13/15 |
| 5 | | 12/12 | F 13/13 |
| 6, fresh repositories | 11/14 | 14/16 | F 11/14 |

Cycle 6 pooled three runs each of A, B and F. A second blind judge agreed on usefulness for 43 of 44 findings. Both judges counted 14 useful findings for B and 11 for A. This comparison selected the revision, so use other projects for future independent confirmation.

B found eight distinct useful topics versus five for A and six for F under the primary judge. B improved yield in two pairs and tied one (5/3/6 versus 3/3/5). Both A and B had nine score-3 findings. B traced the same sleep transition across five Tenacity drivers and left runtime-specific waiting with each driver. F made explicit layer comparisons in nine useful findings versus zero for A and B. We selected B for breadth. The experiment does not show better spontaneous identification of shallow layers.
