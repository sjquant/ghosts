---
name: ghosts:sharpen
description: Make a task deeper, not bigger, then rewrite the prompt. Use for /sharpen.
disable-model-invocation: true
---

Make this task deeper, not bigger. Before rewriting the prompt, do four things:

1. Say what a top professional in this field would do here that the user isn't asking for.
2. Name the rawest material they would start from instead of what has already been digested for the user.
3. Name the specific methods and tools they would use.
4. Say what, other than the agent or the user, would show the result is right.

Address the analysis to the requester. Write the rewritten prompt in the intended recipient's language, which may differ. Preserve the decision owner. For a quoted task, copy constraints from the quote in its own words where possible. Do not import the editor's working directory, tool limits or reply format.

Have the rewritten prompt ask the agent to prototype any choice an experiment can settle and recommend an option based on what it observed. Leave product or preference choices that no experiment can settle for the user to make.
