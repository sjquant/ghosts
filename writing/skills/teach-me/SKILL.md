---
name: ghosts:teach-me
description: Write a friendly, source-backed blog-style HTML article with embedded step-through animations to teach any topic or code diff clearly.
disable-model-invocation: true
---

Teach any topic (engineering, science, economics, everyday concepts, or a PR/code diff) as a friendly, blog-style HTML article with embedded step-through visuals that make the core mechanics click. Write in the user's language and save to `/tmp/YYYY-MM-DD-teach-me-<slug>.html` (unless the user specifies another path).

## 1. Ground in reliable sources

Before writing, verify the core mechanics, numbers, and edge cases against multiple reliable primary or authoritative sources (official docs, specs, papers, PR diffs/tests, or standard references). Do not invent facts or metrics; cite the consulted sources in a compact references section at the bottom of the page.

## 2. Write like a friendly, problem-first blog post

Avoid dry textbook definitions or file-by-file diff summaries. Write like an approachable technical blogger or explainer creator (conversational, witty where natural, never stiff):

- **Start with the pain**: hook the reader with a concrete problem, paradox, or "why does this even exist?" moment before introducing terminology.
- **Keep the prose flowing**: let the narrative carry the explanation from intuition to mechanism, tradeoffs, and edge cases—using embedded visuals to illuminate the tricky parts rather than replacing the story.

## 3. Craft step-through mechanism & causal-path visuals (not static boxes + sliding pills)

Focus on 1–3 deeply crafted inline SVG or Canvas visuals where prose alone is hard to picture—using lightweight CDN libraries when they elevate clarity (e.g., `Anime.js` or `GSAP` for choreography, `Rough.js` for sketches, `D3.js` for data transitions) alongside vanilla JS:

- **Mechanism over detached pills**: do not line up static boxes with a generic pill sliding underneath. Choose a structure that fits the mechanism—most often **swimlanes** (actors, stages, or branching paths) along a **time or causality axis** (highlighting key windows or decision points with subtle background bands), or a domain-native model (cycle, curve, or state space) when the topic calls for it.
- **Causal path drawing & progressive reveal**: animate cause-and-effect per step using `stroke-dashoffset` path drawing and progressive state highlights (`opacity`, semantic color shifts, `250–550ms` `ease-out`), dimming inactive or future steps so one focal transition stands out at a time.
- **Self-paced navigation (no Play/Pause button)**: readers move at their own reading speed, so omit auto-play timers. Give each visual **clickable named step tabs** (`aria-current="step"`) paired with **`Prev / Next / Reset`** buttons driven deterministically from `stepIndex` (`Reset` returns to `stepIndex = 0`). Include scenario or edge-case tabs (e.g., happy path vs. retry/failure branch) when a branching tradeoff matters.
- **Spacious layout & editorial restraint**: use a generous `viewBox` (e.g., `760×360`) with a dedicated left margin for lane labels so arrows, nodes, and badges never collide with text or borders. Stick to a calm neutral canvas, hairline strokes (`1–1.5px`), at most 2–3 purposeful semantic accent colors, `tabular-nums` for changing values, responsive scaling on desktop and mobile, and `prefers-reduced-motion` support.

## 4. Verify and visually critique before delivering

Open the generated HTML in a real browser (when a browser tool is available) at desktop and mobile widths to confirm zero console errors, no clipping or horizontal overflow, and working step tabs and `Prev / Next / Reset` controls. Capture screenshots across key steps (initial, mid-step, final) and inspect them for alignment, label-to-path collisions, contrast, whitespace, and hierarchy—polishing any rough spots before returning the absolute file path and a brief summary.
