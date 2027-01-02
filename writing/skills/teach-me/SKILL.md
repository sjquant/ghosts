---
name: ghosts:teach-me
description: Write a friendly, source-backed blog-style HTML article with embedded step-through animations to teach any topic or code diff clearly.
disable-model-invocation: true
---

Teach any topic (engineering, science, economics, everyday concepts, or a PR/code diff) as a friendly, blog-style HTML article with embedded step-through visuals that make the core mechanics click. Save to `/tmp/YYYY-MM-DD-teach-me-<slug>.html` (unless the user specifies another path).

## 1. Ground in reliable sources

Before writing, verify the core mechanics, numbers, and edge cases against multiple reliable primary or authoritative sources (official docs, specs, papers, PR diffs/tests, or standard references). Do not invent facts or metrics; cite the consulted sources in a compact references section at the bottom of the page.

## 2. Align the storyline before writing

When the request covers a broad or multi-part topic, PR, or document and the user has not yet settled which questions to emphasize, how deep each part should go, or asked to generate the HTML immediately, propose a one-screen storyline in chat and wait for confirmation before writing the article:

- **Narrative spine**: summarize the arc in three lines—use **ABT** (premise → tension/failure → resolution) for conceptual or mechanism lessons, or **SCQA** (leading with complication or answer when the reader already knows the context) for PRs and design decisions.
- **Question chain and depth budget**: list 3–6 questions in learner-perspective causal order so each answer motivates the next question (NGSS Storyline coherence), focusing on misconceptions, trade-offs, and failure boundaries rather than textbook definitions. Begin with a minimal working picture (Elaboration Theory epitome) and label each item:
  - `Deep` — worked example, tradeoffs/edge cases, and dedicated step-through visual
  - `Brief` — one short paragraph to establish context only
- **Skip**: list known background or reference-style detail (Diátaxis) to leave out.
- Ask what to deepen, trim, add, or reorder—or whether to write as proposed.

Skip this checkpoint when the user already specifies a single focused question and audience, supplies an agreed outline or depth plan, or asks to generate or save the HTML directly. Once a depth plan is agreed or supplied, honor it strictly: spend sections and visuals on `Deep` questions, keep `Brief` items to a short paragraph, and omit `Skip` items.

## 3. Write like a friendly, problem-first blog post

Avoid dry textbook definitions or file-by-file diff summaries, without losing the big picture. Write like an approachable technical blogger or explainer creator—think Bartosz Ciechanowski for interactive depth and Toss Tech for clear, problem-first prose (conversational, witty where natural, never stiff):

- **Start with the pain, then anchor the full scope**: hook the reader with a concrete problem, paradox, or "why does this even exist?" moment. Before diving into a single example on a multi-part topic, system, or PR diff, map out what the whole change or system covers (its major pillars and any out-of-scope parts). If the user asks about one narrow slice, keep that scope anchor to 2–3 lines so the reader still sees where the slice sits.
- **Earn the length, cut the noise**: do not artificially cap article length—deep, long-form explainers are welcome when every paragraph adds new intuition, causality, or tradeoffs. Cut extraneous context, upfront background dumps, and empty filler transitions; introduce background **just in time** right where the next step needs it.
- **Show why before how, in clean spoken rhythm**: surface the reader's likely mental model, the problem, and the alternatives before explaining the chosen mechanism. Write clear sentences that read smoothly aloud—one causal step at a time, avoiding stacked noun phrases.
- **Keep the prose flowing and transfer to the rest**: let the narrative carry the explanation from intuition to mechanism, tradeoffs, and edge cases—using embedded visuals to illuminate the tricky parts rather than replacing the story. After walking through a representative example in depth, briefly connect it back to the remaining parts (what shares the same pattern and where it differs).

## 4. Craft step-through mechanism & causal-path visuals (not static boxes + sliding pills)

Focus on 1–3 deeply crafted inline SVG or Canvas visuals where prose alone is hard to picture—using lightweight CDN libraries when they elevate clarity (e.g., `Anime.js` or `GSAP` for choreography, `Rough.js` for sketches, `D3.js` for data transitions) alongside vanilla JS:

- **Zoom-out map, then Zoom-in mechanism**: for multi-part systems or PR diffs, use the first visual as an interactive **Zoom-out map** (step/region highlights showing how the major parts fit together) and the subsequent visual(s) for **Zoom-in mechanisms**. Do not line up static boxes with a generic pill sliding underneath; for causal mechanisms, choose a structure that fits the topic—most often **swimlanes** (actors, stages, or branching paths) along a **time or causality axis** (highlighting key windows or decision points with subtle background bands), or a domain-native model (cycle, curve, or state space).
- **Causal path drawing & progressive reveal**: animate cause-and-effect per step using `stroke-dashoffset` path drawing and progressive state highlights (`opacity`, semantic color shifts, `250–550ms` `ease-out`), dimming inactive or future steps so one focal transition stands out at a time.
- **Self-paced navigation (no Play/Pause button)**: readers move at their own reading speed, so omit auto-play timers. Give each visual **clickable named step tabs** (`aria-current="step"`) paired with **`Prev / Next / Reset`** buttons driven deterministically from `stepIndex` (`Reset` returns to `stepIndex = 0`). Include scenario or edge-case tabs (e.g., happy path vs. retry/failure branch) when a branching tradeoff matters.
- **Spacious layout & editorial restraint**: use a generous `viewBox` (e.g., `760×360`) with a dedicated left margin for lane labels so arrows, nodes, and badges never collide with text or borders—and reflow diagrams on narrow screens. At 390px viewport width, aim for labels of at least 12 CSS pixels after SVG viewBox scaling. Stack stages or use HTML labels when shrinking the diagram would make labels hard to read. Stick to a calm neutral canvas, hairline strokes (`1–1.5px`), at most 2–3 purposeful semantic accent colors, `tabular-nums` for changing values, responsive scaling on desktop and mobile, and `prefers-reduced-motion` support.

## 5. Verify and visually critique before delivering

Open the generated HTML in a real browser (when a browser tool is available) at desktop and mobile widths to confirm zero console errors, no clipping or horizontal overflow, and working step tabs and `Prev / Next / Reset` controls. Capture screenshots across key steps (initial, mid-step, final) and inspect them for alignment, label-to-path collisions, contrast, whitespace, and hierarchy—polishing any rough spots before returning the absolute file path and a brief summary.
