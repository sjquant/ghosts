---
name: ghosts:split-pr
description: Split a completed, reviewed branch into an ordered, reviewable stack of pull requests using thin vertical slices or outside-in layers, verified per layer and published with gh stack.
disable-model-invocation: true
---

Inspect the completed branch's full diff against its base branch, its commits, and whether an open PR exists (`gh pr view`). Re-slice the final diff into an ordered stack of reviewable PRs rather than preserving a 1:1 mapping to implementation commits.

## 1. Propose and confirm the split plan

- **Default (thin vertical slices)**: Put the public contract (API/schema types) and the smallest working end-to-end happy path in the first layer. Add edge cases, validation, secondary flows, and polish in later PRs.
- **Fallback (interface-first outside-in)**: When vertical slicing does not fit cleanly, put the public contract, entry point, and internal port/interface (with a minimal stub or feature-flagged wiring) in the first layer, then replace the stub in subsequent core-logic and infrastructure PRs.
- **Target size**: Aim for roughly `~1,000 LOC` per PR (excluding generated/lock files) as a soft guideline—unless the user specifies another target—and prefer coherent, reviewable boundaries over hitting an exact line count.

Present the proposed stack (ordered PR titles, scope and files per layer, and whether an existing open PR will be reused for the first layer). Use layer numbers for ordering and reserve `#` for actual PR identifiers. Wait for confirmation before rewriting git history or opening PRs.

## 2. Reconstruct and verify

1. Create a backup ref at the original tip (for example, `git branch backup/<branch>-pre-split HEAD`) before rewriting any branch.
2. Check `gh stack --help` and relevant subcommand help before use. Build the stack bottom-to-top from the base branch:
   - **Orca (default when in Orca unless another tool is specified)**: Rebuild the original branch (reusing its worktree and any existing open PR) for the first layer. For subsequent layers, create a child Orca worktree per layer (`orca worktree create --base-branch <prev-branch> --parent-worktree <prev-worktree>`, following `orca-cli`) and build each layer in its own worktree. Once the layers are ready, adopt them bottom-to-top with `gh stack init <branch-1> <branch-2> ... <branch-N>`.
   - **Non-Orca environments**: If the original branch has an open PR, rebuild that branch for the first layer so the PR updates in place instead of closing, then stack subsequent layers on top with `gh stack add`. Otherwise, create fresh stack branches from the base branch with `gh stack init` and `gh stack add`. If the environment tracks work by thread/session, create or assign a separate thread per layer as appropriate.
3. Run relevant build and test checks on each layer before starting the next; every layer must compile and pass on its own.
4. Once the top layer is built, verify `git diff backup/<branch>-pre-split HEAD` is empty (aside from any explicitly agreed cleanup).

## 3. Publish

Use `$ghosts:github-pr` to create or update each layer's PR targeting its immediate predecessor branch (or trunk for the first layer). Describe only that layer's final diff, and put closing keywords only on the PR that completes the linked issue.

Run `gh stack submit --auto` to publish stack relationships, then verify PR bases, titles, bodies, and issue links. Leave merging to the user.

## Output

Report the stack order with PR links, per-layer check results, final diff equivalence status, and the backup ref name for cleanup.
