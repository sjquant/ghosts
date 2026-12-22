# ghosts

The agent skills I use for engineering, product, research, writing, and everyday tools.

## How I use them

A typical engineering path, with skills chosen as needed. I clarify the goal,
lock down API and schema contracts, and map execution tracks and milestones
before implementing end-to-end in one session. After reviewing the completed
branch myself, I publish directly or split it into a reviewer-friendly PR stack.
Dashed arrows show optional paths.

```mermaid
flowchart TD
    G["grill-me · clarify the goal"] -.-> A["api-design / schema-design · lock contracts"]
    A -.-> W["work-breakdown · tracks & milestones"]
    G -.-> W
    W --> RZ["raze · implement, review & simplify"]
    W -. "Parallel issues" .-> ST["stack-pr · parallel stacked PRs"]
    G -. "Single task" .-> RZ
    RZ --> SP["split-pr · split into reviewable PR stack"]
    RZ -. "Single PR" .-> P["github-pr · commit, push, and open a PR"]
```

When I want to understand a change, I use `pr-tour` to follow the real diff or
`explain-diff` for public-interface changes and usage examples, optionally as a visual lesson. `eli5` explains unfamiliar topics, and
`cram` turns study material into a quiz.

## Install

```sh
npx @solaqua/skul@latest add --global sjquant/ghosts --all
```

Or install the published [`@solaqua/ghosts`](https://www.npmjs.com/package/@solaqua/ghosts) package:

```sh
npx @solaqua/skul@latest add --global npm:@solaqua/ghosts --all
```

Requires Node.js >=20 and git. `--all` installs every bundle; `--global` installs skills at the user level. Skul targets all supported agents by default. Use `--agent <name>` to choose an agent, or repeat it to choose several.

## Skills

Most skills maintained here use the `ghosts:` prefix. For example, invoke
`$ghosts:code-review` in Codex or `/ghosts:code-review` in Claude Code.
For installation selectors, use the source path, such as `--include skills/code-review`.

### Engineering

| Skill | What it helps with |
| --- | --- |
| [coding](engineering/skills/coding/SKILL.md) | Keep implementation simple and tests focused on meaningful behavior. |
| [raze](engineering/skills/raze/SKILL.md) | Implement, review and fix, then simplify the change in one workflow. |
| [code-review](engineering/skills/code-review/SKILL.md) | Review correctness, downstream contracts, design, and complexity; verify material safety assumptions without editing the change. |
| [test-review](engineering/skills/test-review/SKILL.md) | Find missing test protection and tests that cost more than they protect. |
| [docstring-review](engineering/skills/docstring-review/SKILL.md) | Find function summaries that obscure their domain purpose with implementation details. |
| [deep-module](engineering/skills/deep-module/SKILL.md) | Check whether a module hides complexity behind a simple interface. |
| [verify-journeys](engineering/skills/verify-journeys/SKILL.md) | Verify real user journeys and report observable outcomes, evidence, and coverage gaps. |
| [benchmark-checklist](engineering/skills/benchmark-checklist/SKILL.md) | Check performance claims for equivalent work, experimental control, and repeatability. |
| [slop-shaking](engineering/skills/slop-shaking/SKILL.md) | Remove unnecessary code, content, structure, and UI elements. |
| [grill-me](engineering/skills/grill-me/SKILL.md) | Stress-test a plan or idea through focused questions. |
| [api-design](engineering/skills/api-design/SKILL.md) | Lock down an API or SDK interface contract before implementation. |
| [schema-design](engineering/skills/schema-design/SKILL.md) | Lock down a database schema and migration contract before implementation. |
| [work-breakdown](engineering/skills/work-breakdown/SKILL.md) | Break a goal into coarse execution tracks and ordered commit milestones with dependencies. |
| [task-handoff](engineering/skills/task-handoff/SKILL.md) | Prepare concise handoffs for independent implementation tasks or `--chain` single-session runs. |
| [delegate](engineering/skills/delegate/SKILL.md) | Hand work to another Orca agent or supervise it through completion with a concise brief. |
| [github-issue](engineering/skills/github-issue/SKILL.md) | Create or update GitHub issues, sub-issues, and dependencies. |
| [github-pr](engineering/skills/github-pr/SKILL.md) | Commit and push changes, then create or update their pull request. |
| [split-pr](engineering/skills/split-pr/SKILL.md) | Split a completed branch into a verified, reviewer-friendly PR stack using thin vertical slices or outside-in layers. |
| [stack-pr](engineering/skills/stack-pr/SKILL.md) | Implement GitHub issues in parallel and build stacked PRs in dependency order. |
| [explain-diff](engineering/skills/explain-diff/SKILL.md) | Explain public-interface changes read-only with before/after usage examples, compatibility impact, and optional visual HTML lessons. |
| [self-comments](engineering/skills/self-comments/SKILL.md) | Add or sync draft pending PR review comments with file summaries, inline explanations, and optional UI screenshots. |
| [write-adr](engineering/skills/write-adr/SKILL.md) | Record an engineering decision, its context, and its rationale. |
| [write-glossary](engineering/skills/write-glossary/SKILL.md) | Define project terms and establish a shared vocabulary in `GLOSSARY.md`. |

### Experience

| Skill | What it helps with |
| --- | --- |
| [harvest](experience/skills/harvest/SKILL.md) | Extract reusable session and GitHub review experience into Obsidian candidates. |
| [curate](experience/skills/curate/SKILL.md) | Verify candidates and propose Markdown knowledge and INDEX changes. |
| [echo](experience/skills/echo/SKILL.md) | Check the experience index, open only matching guidance, and apply it while working. |

The experience skills use `ghosts:harvest`, `ghosts:curate`, and `ghosts:echo` as their names. See
[setup and usage](experience/README.md) for configuration, source support,
and tests. [Echo's library](experience/skills/echo/library/INDEX.md) holds curated judgments for selective application.

### Product

| Skill | What it helps with |
| --- | --- |
| [ui-design](product/skills/ui-design/SKILL.md) | Explore visual references and image mockups, refine a direction, and deliver design documentation or UI implementation. |
| [value-first](product/skills/value-first/SKILL.md) | Review websites, UX, and READMEs for clear value, brand appeal, trust, and low cognitive load. |

### Research and writing

| Skill | What it helps with |
| --- | --- |
| [deep-research](research/skills/deep-research/SKILL.md) | Investigate a question, test competing explanations, and support conclusions with sources. |
| [rewrite](writing/skills/rewrite/SKILL.md) | Shorten and clarify a prompt while preserving every instruction that affects the result. |
| [make-skill](writing/skills/make-skill/SKILL.md) | Create or revise a skill with only the instructions needed for its intended behavior. |
| [eli5](writing/skills/eli5/SKILL.md) | Explain a topic to a beginner through a self-contained visual HTML lesson. |
| [fluent-korean](writing/skills/fluent-korean/SKILL.md) | Write Korean responses and documents with clear actions, conditions, and outcomes. |
| [reframe](writing/skills/reframe/SKILL.md) | Teach expert terms of art and neighboring-field concepts for what you are building, then rewrite your description. |
| [sharpen](writing/skills/sharpen/SKILL.md) | Deepen a task with primary sources, methods, and outside verification, then rewrite the prompt. |
| [teach-me](writing/skills/teach-me/SKILL.md) | Teach any topic as a friendly, source-backed blog-style HTML article with embedded step-through animations. |
| [teach-slides](writing/skills/teach-slides/SKILL.md) | Teach a topic through a narrated, animated HTML slide deck and matching PDF that readers can follow without a presenter. |
| [syllabus](writing/skills/syllabus/SKILL.md) | Build a source-backed, dependency-ordered learning syllabus linked to `/teach-me` threshold concepts. |

### Tools

| Skill | What it helps with |
| --- | --- |
| [vibe-notion](tools/skills/vibe-notion/SKILL.md) | Manage Notion pages, databases, blocks, users, and comments through the CLI. |

### External skills

These are installed from pinned upstream sources in [the registry](registry/skul.refs.json) and keep their upstream names, without `ghosts:`.

| Skill | What it helps with |
| --- | --- |
| [context7-cli](https://github.com/upstash/context7) | Fetch current library documentation and manage Context7 skills and configuration. |
| [insane-search](https://github.com/fivetaku/insane-search) | Retrieve public web content through alternative access methods when ordinary fetching fails. |
| [obsidian-cli](https://github.com/kepano/obsidian-skills) | Search and manage Obsidian notes, tasks, properties, and plugins. |
| [sentry-cli](https://github.com/getsentry/cli) | Inspect Sentry issues, events, projects, and organizations through the CLI. |
| [cram](https://github.com/sjquant/cram/tree/7d6c596732a18348529351399014d17ba29544b2) | Turn study material into flashcards and quizzes in a standalone HTML file. |
| [pr-tour](https://github.com/YunSinLee/pr-tour/tree/95a634f42fc655bcb89f652d2a734c32a61952ae) | Create an HTML reading guide that follows a PR's code flow and real diff. |

## Upstream sources

| Local component | Upstream | Pinned revision | License |
| --- | --- | --- | --- |
| `tools/skills/vibe-notion` | [`devxoul/vibe-notion`](https://github.com/devxoul/vibe-notion), `skills/vibe-notion` | [`89c6643`](https://github.com/devxoul/vibe-notion/tree/89c6643cebb4e4c56bbde826b6557da77f9d9d2f) | MIT, declared in the upstream README |
| `writing/skills/reframe` | [`cursor/plugins`](https://github.com/cursor/plugins), `pstack/skills/reframe/SKILL.md` | [`9e278fe`](https://github.com/cursor/plugins/tree/9e278fe4d4ecd8bfe98b1b79bf4be662efb338cc/pstack/skills/reframe) | MIT, declared in `pstack/LICENSE` |
| `writing/skills/sharpen` | [`cursor/plugins`](https://github.com/cursor/plugins), `pstack/skills/sharpen/SKILL.md` | [`bf0c7cd`](https://github.com/cursor/plugins/tree/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/sharpen) | MIT, declared in `pstack/LICENSE` |
