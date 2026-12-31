---
name: ghosts:raze
description: Implement a task, independently review it, fix findings and simplify the result. Run once by default or repeat in auto mode.
disable-model-invocation: true
---

Work in the current session. Read and follow each skill as its stage starts. Pause for blockers that require user input.

During implementation and review, reconsider the design before adding a workaround, reversing a fix, breaking another requirement or duplicating a decision across callers. If a failure recurs, challenge the assumption behind the previous fix before retrying.

Trace the failing case alongside one that must keep working. Test the assumption against both. Compare a local correction with letting one existing owner make the decision. Choose the simplest in-scope fix and remove superseded workarounds. If no in-scope fix is possible, finish independent work and report the blocker and decision needed.

Apply $ghosts:coding and verify its checklist. For a multi-milestone spec or `work-breakdown`, implement, verify and commit each milestone in order.

Default to one cycle (`x1`). Use `auto` when named (including `-auto`) or when asked to repeat until review is clear.

1. Run $ghosts:code-review with fresh independent reviewers. Every cycle, give each reviewer the resolved baseline and require them to inspect the full cumulative change from there through the current working tree (all commits, earlier fixes and cleanup, staged and unstaged edits), plus relevant untracked files separately. Never substitute the last commit or latest fixes. Respect any narrower user scope.
   Use the merge-base of HEAD and the PR’s actual base branch, including for stacked PRs. Without a PR, use the intended target’s merge-base or the known pre-task revision. If unclear, state a supported assumption or ask when the choice affects scope.
2. Check each requested outcome against current evidence, including paths outside the diff. Reuse valid checks. Count confirmed omissions as defects. In `auto`, stop here before cleanup unless there is a concrete defect you can address within scope. Optional polish and speculation do not count.
3. Fix and verify applicable findings, including behavior that must be preserved.
4. Run $ghosts:slop-shaking, apply useful cleanups and recheck affected behavior.

Only `auto` repeats this cycle, at most five times including the first review. Reconsidering the design never resets the count. If cycle five has findings, finish fixes and cleanup and report the limit. Always disclose unresolved or unverified outcomes and edits since the last independent review.
