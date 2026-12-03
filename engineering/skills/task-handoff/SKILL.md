---
name: ghosts:task-handoff
description: Use when the user asks to prepare handoff text for independent implementation tasks or chained single-session runs without dispatching agents.
disable-model-invocation: true
---

Generate concise English handoffs for all eligible independent implementation tasks by default. If the invocation specifies a positive maximum N, cap the output at N. Output each handoff in a code block; do not create a handoff document, dispatch agents, update task status, or change Git state.

Read relevant entries in the configured project-notes and task-tracker system. If the source is unclear, ask which one to use.

Select tasks that can proceed in parallel with their prerequisites satisfied. Exclude tasks already in progress, awaiting review, or complete. Treat tasks with merged PRs as complete and implemented but unmerged tasks as awaiting review. When invoked from an active PR branch (or current unmerged PR context), treat that PR as satisfied so tasks stacked directly behind it are eligible—noting the prerequisite PR in those handoffs. Choose the eligible set (up to N if specified) that minimizes overlap in files or modules they are likely to modify.

With `--chain` (default cap 5 tasks per chain; `--chain K` overrides it) or when the user targets a parent issue or execution track to bundle for one session, start from each eligible entry task (up to N chains if specified) and bundle its downstream chain into one ordered handoff. Include follow-up tasks whose only remaining prerequisites are earlier tasks in the same chain, up to the cap; stop earlier at the end of a coherent scope (such as the current parent issue or track) or before any task that is in progress, awaiting review, blocked externally, or waiting on a human decision, and note that boundary as excluded scope. Explicitly instruct in each chained handoff to keep all bundled tasks together rather than splitting them into separate PRs per issue—if a PR is opened, submit the whole chain in a single PR, and do not open a PR unless requested. Minimize file or module overlap across multiple chains.

If all tracked tasks are complete, report that. If no tasks are immediately ready, check whether unmerged PRs unblock follow-up tasks when stacked: if so, list those PRs and candidate tasks and ask the user whether to generate stacked handoffs behind them; otherwise report the blockers instead of creating handoffs.

Precede each code block with a 1-line summary in the user's language so the user can tell what each task or chain is without looking up the issue number. Prefer Markdown with bullets inside each code block. Follow ISO 24495-1:2023 Plain Language principles so the recipient can find, understand, and use the information they need. Use direct sentences, explicit actions, and consistent terms. Omit rhetorical flourishes. Include only what the recipient needs:

- References to issues, PRs, or existing threads (in execution order for `--chain`).
- Goals, completion criteria, confirmed decisions, constraints, and excluded scope missing from those references.
- Skills the user requested.

Do not restate referenced content, reminders to read root instructions, general development or testing guidance, or skill-internal procedures and report formats. Do not omit important decisions or constraints for brevity. Do not include branch or worktree details.
