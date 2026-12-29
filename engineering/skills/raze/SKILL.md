---
name: ghosts:raze
description: Implement a task, independently review it, fix findings and simplify the result. Run once by default or repeat in auto mode.
disable-model-invocation: true
---

Work in the current session. Read and follow each skill as its stage starts. Pause for blockers that require user input.

Apply $ghosts:coding and verify its checklist. For a multi-milestone spec or `work-breakdown`, implement, verify and commit each milestone in order.

Choose one of two modes. Default to one cycle (`x1`). Use `auto` when named or when asked to repeat until review is clear.

1. Run $ghosts:code-review with independent reviewer subagents on the full change, including earlier fixes and cleanup.
2. Check each requested outcome against current evidence, including paths outside the diff. Reuse valid checks. Count confirmed omissions within scope as findings. In `auto`, stop here if there are no findings.
3. Fix and verify applicable findings. If a failure recurs or fixes alternate, identify the faulty assumption and test it against both outcomes before editing again.
4. Run $ghosts:slop-shaking, apply useful cleanups and recheck affected behavior.

Only `auto` repeats this cycle, at most five times including the first review. If cycle five has findings, finish fixes and cleanup and report the limit. Always disclose unresolved or unverified outcomes and edits since the last independent review.
