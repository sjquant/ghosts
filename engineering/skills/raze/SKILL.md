---
name: ghosts:raze
description: Implement a task, then run independent review, fixes, and cleanup for a configurable number of cycles (default one).
disable-model-invocation: true
---

Run these stages in order in the current session. Read and follow each skill when its stage begins:

Default to one cycle. A positive integer such as `x2` or `x3` selects a fixed cycle count. Use `auto` when requested by name or when the user asks to repeat until review finds no issues.

1. Apply $ghosts:coding to implement the task and verify its checklist. When given a multi-milestone spec or `work-breakdown`, work through its milestones in order, verifying and committing each milestone before moving to the next.
2. Repeat the following cycle:
   - Run $ghosts:code-review with independent reviewer subagents against the current change, including any fixes and cleanups from the previous cycle.
   - In `auto` mode, stop immediately if the review reports no findings. Leave the reviewed change untouched.
   - Fix applicable findings and verify the fixes. Skip fixes if there are none.
   - Run $ghosts:slop-shaking and apply useful cleanups.

Continue unless a blocker requires user input or the selected count is reached. In `auto` mode, count the first review as cycle one and stop after at most five cycles. If the fifth review has findings, finish fixes and cleanup, then report that the limit was reached and any final changes have not been independently reviewed. Report any unresolved issues without starting another cycle.
