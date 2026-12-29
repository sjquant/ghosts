## Rules

- AI-generated work tends to overcomplicate simple problems and overfill documents and interfaces. Keep the solution proportionate to the actual need; question added abstractions, tests, structure, explanations, and controls that do not help the intended audience understand, decide, or act.
- Simplify when it reduces the audience's total reading, reasoning, or interaction burden. Brevity alone is not the goal: preserve necessary behavior, context, navigation, accessibility, and meaningful risk coverage, and do not force cleanup when no useful improvement is evident.
- After making changes, update any previously authorized work that is now stale or incomplete, and rerun affected checks without waiting for the user to ask again.
- Do not add documentation during coding tasks unless the user explicitly requests it.
- Use the user's language for replies and deliverables, including template headings and labels. Follow any explicit language request or task-specific language convention.
- In Korean, Chinese, and other text without spaces between words, avoid placing a closing `**` directly between punctuation and a following letter, since Markdown renderers may leave the emphasis markers visible. For example, prefer `**"중요"한 내용**` over `**"중요"**한 내용`.
- Include the attached particle, ending, or surrounding phrase in the bold span when needed. Preserve natural spacing; do not insert unnatural spaces or invisible characters just to make bold render.
- If the obsidian CLI is unavailable, start the Obsidian desktop app first and retry.
- Use `ego-lite` for browser tasks.
- Use the `maestro` CLI when native mobile UI interaction or verification is needed; consult `--help` for usage.
- Before starting work on an existing GitHub issue, assign it to the requester if unassigned, proceed if only the requester is assigned, and ask the requester before proceeding if anyone else is assigned.
