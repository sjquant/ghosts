---
title: "Give reviewers the reason and concrete result"
scope: "global"
status: "proposed"
confidence: "high"
candidate_ids: ["candidate-53a3933960e792259de992ea", "candidate-6ab63dccb2f8f9d6bd09877b", "candidate-7c93707f12050e47539d15d6", "candidate-c45e54d8ad1701cae3a11e0d", "candidate-e9bcd5a480ef3927568a6d07", "candidate-018a9c716a94808fc8daee7f"]
---

# Give reviewers the reason and concrete result

When describing a change, give a reader who missed the conversation enough information to understand why it is needed and assess its result. Listing operations or showing a Before/After table alone may leave the reason unanswered.

Generalized PR text illustrates the distinction.

### Before

```text
Split the scheduler into input and render phases.
```

### After

```text
Drawing before queued input can paint the previous drag position. Process
input before drawing so the render uses the updated position.
```

Report only checks actually run. Mark manual checks as manual and state their conditions and observable result; implementation details are not test cases. This lets reviewers identify missing coverage.

Choose a concrete artifact that answers the reader's question: sample input/output and types for a schema, code blocks for an interface, or a populated render for an email or UI. These choices do not require screenshots for every change.

- **Non-trivial behavior or concrete design choices**: include a compact `Before → After` table or 2–6 line snippet alongside the reason whenever prose alone forces the reader to mentally simulate how behavior, config, or UI changes. Omit it on self-explanatory diffs or pure motivation questions.
- **Optimization PRs**: measure before-and-after latency, throughput, or memory against the baseline (e.g., `origin/main`) and include the comparison table in the PR body, noting briefly why if a workload shows little difference.
- **Relocated code**: when moving existing functions, queries, or modules across files, state explicitly in self-comments whether the code was moved verbatim or had behavior modified.

Keep explanation focused on the decision. Capture-environment narration and incidental investigation details can be omitted when they do not help assess the change.
