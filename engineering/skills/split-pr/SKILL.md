---
name: ghosts:split-pr
description: Split a completed, reviewed branch into an ordered, reviewable stack of pull requests using thin vertical slices or outside-in layers, verified per layer and published with gh stack.
disable-model-invocation: true
---

Split a completed branch's final diff against its base branch into an ordered stack of reviewable pull requests.

Inspect the full diff against the base branch, existing commits, and whether an open PR already exists on the current branch (`gh pr view`). Design the stack from the final diff for reviewer comprehension rather than preserving a 1:1 mapping to implementation commits.

## 1. Propose and confirm the split plan

Choose the clearest reading order for reviewers:

- **Default (thin vertical slices)**: Put the public contract (API/schema types) and the smallest working end-to-end happy path in PR #1 so reviewers see how the feature works from outside to inside right away; layer edge cases, validation, secondary flows, and polish in subsequent PRs.
- **Fallback (interface-first outside-in)**: When vertical slicing does not fit cleanly, put the public contract, entry point, and internal port/interface (with a minimal stub or feature-flagged wiring) in PR #1, then replace the stub in subsequent core-logic and infrastructure PRs.

Present the proposed stack in the user's language—ordered PR titles, scope and files per layer, and whether an existing open PR will be reused as PR #1—and wait for confirmation before rewriting git history or publishing PRs.

## 2. Reconstruct and verify the stack

1. Create a backup ref at the original branch tip (for example, `git branch backup/<branch>-pre-split HEAD`) before rewriting any branch.
2. Check `gh stack --help` and relevant subcommand help before use. Build the stack bottom-to-top from the base branch:
   - If the original branch already has an open PR, rebuild that branch as PR #1 so the existing PR is updated in place instead of closed, then stack PR #2..#N on top with `gh stack`.
   - Otherwise, create fresh stack branches from the base branch with `gh stack init` and `gh stack add`.
3. After building each layer, run its relevant build and test checks before advancing to the next layer. Every PR in the stack must compile and pass checks on its own.
4. Once the top layer is built, verify `git diff backup/<branch>-pre-split HEAD` is empty (aside from any explicitly agreed cleanup).

## 3. Publish

Use `$ghosts:github-pr` to create or update each layer's PR, explicitly targeting its immediate predecessor branch (or the trunk for PR #1). Describe only that layer's final diff and include closing keywords only on the PR that completes the linked issue.

Run `gh stack submit --auto` to publish stack relationships, then verify PR bases, titles, bodies, and issue links. Leave merging to the user.

## Output

Report in the user's language: the stack order with PR links, per-layer verification results, final diff equivalence status, and the backup ref name so the user can delete it once satisfied.
