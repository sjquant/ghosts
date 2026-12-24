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
