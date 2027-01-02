---
name: ghosts:teach-slides
description: Teach a topic or build prerequisite knowledge for reviewing a pull request through a self-contained animated HTML presentation and a matching PDF. Use for slide-by-slide lessons that work with or without a presenter.
disable-model-invocation: true
---

Create a presentation where each advance reveals one meaningful change. The audience can follow the whole lesson with Space alone, without scrolling, running a simulation, or hearing a presenter. For a scrolling article with embedded exercises, use `ghosts:teach-me` instead.

## Find the lesson

Start from what the audience already knows and one outcome they should be able to predict or explain. Use the supplied material and verify key claims, numbers, and edge cases against primary sources. Distinguish illustrative values from measurements. Attach compact source links to the relevant slides.

### Align the storyline before building

When the request covers a broad or multi-part topic, PR, or document and the user has not yet settled which questions to emphasize, how deep each part should go, or asked to generate the file immediately, propose a one-screen storyline in chat and wait for confirmation before writing HTML or PDF:

- **Narrative spine**: summarize the arc in three lines—use **ABT** (premise → tension/failure → resolution) for conceptual or mechanism lessons, or **SCQA** (leading with complication or answer when the reader already knows the context) for PRs and design decisions.
- **Question chain and depth budget**: list 3–6 questions in learner-perspective causal order so each answer motivates the next question (NGSS Storyline coherence), focusing on misconceptions, trade-offs, and failure boundaries rather than textbook definitions. Begin with a minimal working picture (Elaboration Theory epitome) and label each item:
  - `Deep` — worked example, prediction/failure, and dedicated visual sequence
  - `Brief` — one slide to establish prerequisite context only
- **Skip**: list known background or reference-style detail (Diátaxis) to leave out.
- Ask what to deepen, trim, add, or reorder—or whether to build as proposed.

Skip this checkpoint when the user already specifies a single focused question and audience, supplies an agreed outline or depth plan, or asks for the HTML/PDF directly. Once a depth plan is agreed or supplied, honor it strictly: spend slides and diagrams on `Deep` questions, keep `Brief` items to one slide, and omit `Skip` items.

### When given a PR, diff, or repository

Use the request and earlier questions to choose the scope. For a short request about the whole PR, start with the task that was difficult before. Assume the system is ready and follow one ordinary use through to the visible result. Then explain what merging alone changes, what needs one-time setup and what repeats, where relevant. If the reader names a narrower question, start there. Give a change walkthrough only when explicitly requested.

Read the diff, surrounding behavior, and regression tests. Work backward from the decisions a reviewer must judge. What did the system assume? What can break that assumption? Which guarantee matters, who enforces it, and where does it end? Choose the smallest set of prerequisites that explains those decisions. Introduce the relevant actors, resources, constraints, and timing before asking the learner to reason about them.

Assume a developer who knows basic programming but needs design context. Use an anonymous example in the original domain. Keep technical nouns in labels and prose (request, DB, Redis, JWT). Avoid a parallel world of clerks and paper slips the reader must translate back into code. Connect adjacent decisions through their shared principle, then test transfer with a different situation. For example, a stale cache fill and a delayed account update both depend on whether an earlier observation still holds. Include enough context to explain why the tempting alternative fails. Leave out PR numbers, project names, file paths, private links, and implementation inventories. Cite public conceptual sources. The learner should be able to predict a failure and explain the design tradeoff before opening the code.

## Teach through a worked example

Assume the reader is new to the mechanism. Decide what they must understand before each prediction. Spend slides on the missing reasoning. Cut peripheral topics before compressing the central example. The short demo below illustrates rendering only, not lesson length.

- **Problem framing.** Open with the job to be done and the constraint that makes it hard. State the central question in terms the audience already knows. For a conceptual topic, begin with the phenomenon to explain. Avoid leading with a bug, acronym or solution that needs unexplained machinery.
- **Mental model.** Build the smallest ordinary case from first principles. Show where the source of truth lives, what counts as success, and how one operation works end to end. Illustrate each prerequisite in use. Only then change one condition (load, timing, failure) and let the learner see what breaks.
- **Design rationale.** For each major mechanism, show the pressure that motivates it, try the obvious alternative, and expose its precise limit. Trace how the new mechanism addresses that limit and what it costs. Distinguish efficiency from correctness. Connect chapters through the unresolved question from the preceding slide.
- **Segmenting.** Advance one cognitive step per slide. Split a business event into its observable effects whenever they happen separately. Freeze just before the critical action. Keep the earlier observation visible beside current reality, including the value that did *not* change. A reader should never have to reconstruct a hidden value from memory.
- **Prediction and reveal.** Ask a question the reader can answer from evidence already on screen. Stop there. Keep the answer out of the title, drawing and caption until the next advance. Show the unexpected outcome, then explain exactly which assumption failed. Let the need for a remedy emerge before introducing it.
- **Concrete to abstract.** Rewind to the same snapshot and change one rule. Replay through the point of divergence. Explain why the new outcome follows and what the remedy cannot guarantee. Give the technique its conventional name and a plain-language definition once the reader has seen it work.
- **Transfer.** Present a fresh situation that looks different but depends on the same principle. Pause for a prediction, then connect the two cases explicitly.
- **Synthesis and closure.** After the exercise, bring back the opening picture and question. Across successive advances, reconstruct the decisive moment, then show how it leads to the result. Keep the evidence visible as you connect cause and effect. On the final diagram, answer the opening question in the headline and use the caption to explain when the rule applies and where it stops.

For example, start with one request reading current access rights. Show why repeated reads cost something before introducing a cache. Establish what a cache hit and miss mean. Then overlap two misses. Once sharing is clear, ask whether a request after revocation can safely join the earlier read. Keep the same user's state consistent across scenes. Label every rewind or new scenario.

Use a conversational teaching voice in the reader's language. Point to a specific detail, pause, and reason alongside the learner. In Korean, prefer natural spoken endings such as “방금 읽어 둔 값은 그대로예요. 여기서 잠깐 멈춰 볼게요.” Avoid a succession of terse report headings or repeated rhetorical questions.

## Check the teaching sequence

Read the opening question and the takeaway together. Does the takeaway resolve the question? Then read in order without access to the source. At each turning point, can a newcomer explain what changed, what stayed true, and why the next action is possible? If an answer depends on an unstated rule, insert the missing scene before the question. If a diagram reveals the solution early, delay that layer. Preserve this pacing even for a short prompt.

## Start from the working deck

Read [scene direction](references/direction.md) and [the original example](examples/dispatch.html) with its [styles](assets/deck.css) and [renderer](assets/deck.js). Adapt the shell and inline both assets in the final HTML. Replace the story and draw subject-specific scenes. Preserve the visual standard even if the user requests a different aesthetic.

Sketch the hardest transition first. Identify the objects that stay put, the path that changes, and the evidence that remains after the motion. If swapping labels could turn the whole presentation into a spreadsheet, redesign the scenes. Reserve tables for actual lookups. Use the whole stage, not a dashboard of cards. Check adjacent frames together.

## Borrow presentation techniques

Use these as design references. Apply the relevant techniques silently, without turning the lesson into a discussion of slide design or requiring external resources at playback.

- **Assertion–Evidence** ([Michael Alley](https://www.assertion-evidence.com/)). Use a claim supported by the diagram for explanation slides. For orientation, observation and prediction, lead with what the learner can see or wonder at that moment.
- **Progressive disclosure and progressive builds** ([The Secret Lives of Data](https://thesecretlivesofdata.com/raft/)). Begin with a working system and reveal one new actor, event, or rule per advance. Keep the diagram in place as the story unfolds.
- **Object constancy** ([Mike Bostock](https://bost.ocks.org/mike/constancy/)). Preserve identity across frames. Anchor unchanged objects and move only what actually changes.
- **Execution trace** (Jake Archibald, *In The Loop*). Synchronize the active operation with its visible effect. Show the queue, local memory, or other hidden state that explains why the next event is possible.
- **Controlled comparison** ([Red Blob Games](https://www.redblobgames.com/pathfinding/a-star/introduction.html)). Reuse the same example, axes, and starting conditions so a single changed rule explains the difference.

## Pace the story with typography

Open with a text-only title and short subtitle. Use text-only slides at genuine turning points in a full lesson. Let the reader pause before the next mechanism, name an idea after seeing it work, or shift from one constraint to another. Avoid a quota or a sequence of slogans. A pause should earn its place by changing what the reader thinks about next.

Use `beat(kind, headline, line)` as a standalone entry in the slides array. Choose `title` for the opener, `question` for a prediction, `concept` for a term with a one-sentence definition, `transition` for a resolved point followed by a new question, and `reveal` for a surprising consequence. The last argument is optional. Use plain text for headlines. Keep the copy short enough for large type on a phone. Never put a prediction and its answer on the same slide. Keep the diagram visible if it contains evidence the reader needs to answer.

After the illustrated recap, give the answer to the opening question in one memorable sentence on its own slide using `beat('takeaway', sentence)`. Finish with a separate centered thank-you in the audience’s language, e.g. `beat('thanks','감사합니다')`. Skip the sign-off if the user asks.

## Direct each illustrated slide

- Match the headline to the current teaching step. Let one large visual carry the evidence. Below it, write two or three natural sentences explaining what changed, why, and what to watch next. Keep essential narration on screen.
- Show what each participant knows separately from what is true now. Choose a visual native to the subject, such as a map, cross-section, graph, or execution trace.
- Animate the cause, then its effect. Draw the message path, update the destination, and leave the resulting state visible. Avoid moving unchanged elements. A whole-slide fade alone cannot show causality. Use short transitions, clear contrast, and labels that remain meaningful without color or motion.
- Split a crowded explanation across slides. Vary the composition at chapter boundaries. Let the subject determine the slide count and visual style.

## Verify the meaning of every diagram

For messages, use the bundled `actor(id, centerX, centerY, width, height)` and `connect(sender, receiver, "payload", options)`. Draw actors from the same geometry. Choose axis "y" for stacked actors or "x" for side-by-side. Use opposite offsets for request and response. Reserve room for the label. Use different ports or separate frames if routes overlap. For custom geometry, anchor the tip to the actual receiving object. Never point at blank space or use color alone to imply a return. Show internal state changes on the actor, without a self-arrow.

Capture every settled slide at desktop and phone widths. Inspect a numbered contact sheet of all frames, enlarging ambiguous ones. For each arrow, read sender → message → receiver from the drawing alone, then compare with the caption and the next state. Check for orphan tips, reversed direction, accidental intersections, covered labels, premature answers and stale state. A valid path or a successful keypress cannot establish meaning. Fix and recheck affected frames. Report the actual scope of visual review.

## Deliver and check

Unless the user specifies otherwise, save a standalone offline HTML deck and matching PDF at `/tmp/YYYY-MM-DD-teach-slides-<slug>.{html,pdf}`. Use embedded assets and responsive diagrams. Use presentation controls. Space advances one build, Shift+Space reverses it. Support arrows, Page Up/Down, Home/End and click or tap (left quarter back, elsewhere forward). Ignore key repeats and preserve native controls and links. Show a short localized hint on the opening slide only. Open directly on the headline. Leave generous top and bottom margins and clear space between the headline, diagram, and narration. Keep only a quiet slide counter and progress line. Omit toolbars, chapter selectors, fullscreen controls and previous/next buttons. Support reduced motion. Render each slide from its index so reversing, jumping, or advancing quickly always produces the correct state. No autoplay or required interaction inside the lesson.

For PDF output, export one settled slide per PDF page with backgrounds intact and navigation hidden. Preserve intermediate builds that carry meaning. Check that page count and order match the HTML.

When a browser is available, test navigation and console errors, and inspect screenshots of the opening, turning point, and resolution at presentation and phone sizes. Read the diagrams without captions and check them against the claims. Verify directions, scale, order, and state changes across frames. Watch a transition in motion and check the settled result with reduced motion. Reflow dense diagrams on phones. Fix clipping, overlaps, tiny text, and unintended movement. Inspect any exported PDF separately. Return links to the files, a short viewing tip, and any verification or export limitations.
