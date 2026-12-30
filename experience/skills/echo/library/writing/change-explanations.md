---
title: "Give reviewers the reason and concrete result"
scope: "global"
status: "proposed"
confidence: "high"
candidate_ids: ["candidate-53a3933960e792259de992ea", "candidate-6ab63dccb2f8f9d6bd09877b", "candidate-7c93707f12050e47539d15d6", "candidate-c45e54d8ad1701cae3a11e0d", "candidate-e9bcd5a480ef3927568a6d07", "candidate-018a9c716a94808fc8daee7f", "candidate-3ad40691d6ff7478b0610087", "candidate-79a8f21f06832bbeb8549781"]
---

# Give reviewers the reason and concrete result

When describing a change, give a reader who missed the conversation enough information to understand why it is needed and assess its result. Listing operations or showing a Before/After table alone may leave the reason unanswered.

## Keep the example that explains the consequence

When a review template captures the conclusion but loses the reasoning, put the relevant trace, snippet or diagram directly below the summary. If the summary explains the issue on its own, stop there.

### Before

```text
Split the scheduler into input and render phases.
```

### After

```text
The scheduler now processes queued input before drawing so the dragged
item no longer lags one frame behind the pointer.

The pointer moves from x=10 to x=20 between frames. Previously the next
frame still showed the item at x=10. Now it shows the item at x=20.
```

## Explain each file's part in the change

Start a file-level self-comment with the file's role in the workflow. Show who calls it, when and why the change matters to them. If two files look similar, explain which decision each owns. A small, self-explanatory edit can go without a file comment.

### Before

```text
Added helpers for starting checkout and closing the dialog.
```

### After

```text
Both checkout views now use one helper to remember where the buyer came
from. When the dialog closes, the helper returns that destination if
the order policy allows it.
```

## Show the result and what you checked

Report only checks actually run. Mark manual checks as manual and state their conditions and observable result; implementation details are not test cases. This lets reviewers identify missing coverage.

Choose a concrete artifact that answers the reader's question: sample input/output and types for a schema, code blocks for an interface, or a populated render for an email or UI. These choices do not require screenshots for every change.

- **Non-trivial behavior or concrete design choices**: include a compact `Before → After` table or 2–6 line snippet alongside the reason whenever prose alone forces the reader to mentally simulate how behavior, config, or UI changes. Omit it on self-explanatory diffs or pure motivation questions.
- **Optimization PRs**: measure before-and-after latency, throughput, or memory against the baseline (e.g., `origin/main`) and include the comparison table in the PR body, noting briefly why if a workload shows little difference.
- **Relocated code**: when moving existing functions, queries, or modules across files, state explicitly in self-comments whether the code was moved verbatim or had behavior modified.

Keep explanation focused on the decision. Capture-environment narration and incidental investigation details can be omitted when they do not help assess the change.
