---
title: "Evaluate how a skill changes an agent's decisions"
scope: "repository"
repository: "sjquant/ghosts"
status: "proposed"
confidence: "medium"
candidate_ids: ["candidate-85da7fb9549820bb7d2ee253", "candidate-4c977af6a2f8316716aae395", "candidate-c2a882606c4b10d7a249f8c4"]
---

# Evaluate how a skill changes an agent's decisions

> Name the decision you want to improve. Give independent agents the same task with different skill revisions, then check whether the improvement holds on other real cases.

## When

Use this comparison to decide whether to add an instruction, change a default or keep the current behavior.

## Choose a task that tests the decision

Naming a module boundary tests how well the reviewer analyzes it. To test discovery too, give the reviewer a fresh repository and let it choose where to look. Check whether it identifies work callers could shed while preserving required behavior. A bug report alone leaves that question open.

### Before

```text
Review the cache adapter for duplicated decisions about storage.
```

### After

```text
Choose a boundary in this repository worth reconsidering, if any.
Show what callers have to know and what a change would need to preserve.
```

## Compare the results

Keep inputs and tool access the same within each pair. Give each agent only its assigned revision and the task. For code review, compare findings across PRs with different kinds of changes. For file comments, check whether another agent can explain each file's role on a new PR.

Adopt only changes that improve the outcome. If one sentence produces the same improvement as three, keep that sentence. When testing a new stopping rule, compare it with the current default.

## Make the comparison repeatable

Document each skill's inputs, task prompt and scoring criteria in its own evaluation README, even if you changed several skills together. For an interview skill, check whether the next question resolves an open decision. For an implementation skill, inspect the resulting files against the request.
