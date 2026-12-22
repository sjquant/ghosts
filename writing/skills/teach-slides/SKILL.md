---
name: ghosts:teach-slides
description: Teach a topic or build prerequisite knowledge for reviewing a pull request through a self-contained animated HTML presentation and a matching PDF. Use for slide-by-slide lessons that work with or without a presenter.
disable-model-invocation: true
---

Create a presentation in the user's language. Each advance reveals one meaningful change. The audience can follow the whole lesson with Space alone, without scrolling, running a simulation, or hearing a presenter. For a scrolling article with embedded exercises, use `ghosts:teach-me` instead.

## Find the lesson

A short prompt delegates the choice of scope to you. Use the request, earlier questions and source material to infer what the reader is trying to do. Assume they know the basics of their field and are new to this particular system. Start with the question they would ask in their own words.

For a PR, read the diff, callers and tests. If the user names the whole change, open with the task that was hard before. Assume the system is ready and follow one ordinary use all the way to the result. Explain each part when the example first needs it. Only then step back to explain how the system gets ready, what merging alone does, and which work repeats. Explain a surprising dependency through its cause before giving procedural steps. Skip setup entirely if irrelevant. If the user names a specific question, start there instead.

Use anonymous examples, preserve domain terms and omit private identifiers. Give a file walkthrough only on request. Verify key claims against primary sources, label illustrative numbers and cite compact public sources.

## Follow one example

Let each scene answer a question raised by the previous one. Introduce a technical term when the reader can see the job it does. Keep the same example and identities in view. Separate events when their timing affects the explanation. Leave the previous observation beside the new state when they differ.

Pause where two outcomes seem plausible. Show enough evidence to predict the result, without revealing it in an earlier scene, headline, drawing or caption. If a title asks for a prediction, keep the answer off that slide, including the caption. Show what happened and why on the next advance. Use a replay, counterexample or transfer exercise only when it resolves a real misconception. Skip detours that merely repeat the point.

Return to the opening example and answer the question directly. Check against the original request: could someone who has only seen these slides explain the outcome and its important limit? If a step requires hidden knowledge, supply it where it first matters. If the ending only explains a side case, change the outline.

Use a conversational teaching voice in the reader's language. Point to a specific detail, pause, and reason alongside the learner. In Korean, prefer natural spoken endings such as “방금 읽어 둔 값은 그대로예요. 여기서 잠깐 멈춰 볼게요.” Avoid a succession of terse report headings or repeated rhetorical questions.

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

Open with a text-only title and short subtitle. Use text-only slides at genuine turning points in a full lesson. Let the reader pause before the next mechanism, name an idea after seeing it work, or shift from one constraint to another. After the visual synthesis, leave a single memorable answer to the opening question. Avoid a quota or a sequence of slogans. A pause should earn its place by changing what the reader thinks about next.

Use `beat(kind, headline, line)` as a standalone entry in the slides array. Choose `title` for the opener, `question` for a prediction, `concept` for a term with a one-sentence definition, `transition` for a resolved point followed by a new question, `reveal` for a surprising consequence, and `takeaway` for the closing rule. The last argument is optional. Use plain text for headlines. Keep the copy short enough for large type on a phone. Never put a prediction and its answer on the same slide. Keep the diagram visible if it contains evidence the reader needs to answer.

After the takeaway, add a separate closing slide with only a centered thank-you in the audience’s language, e.g. `beat('thanks','감사합니다')`. This final advance signals the end. Keep the conclusion on the preceding slide. Skip the sign-off if the user requests it.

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
