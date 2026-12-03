---
name: ghosts:teach-me
description: Write a friendly, source-backed blog-style HTML article with embedded step-through animations to teach any topic clearly.
disable-model-invocation: true
---

Teach any topic (engineering, science, economics, or everyday concepts) as a friendly, blog-style HTML article with embedded animations that make the core mechanics click. Write in the user's language and save to `/tmp/YYYY-MM-DD-teach-me-<slug>.html` (unless the user specifies another path).

## 1. Ground in reliable sources

Before writing, verify the core mechanics, numbers, and edge cases against multiple reliable primary or authoritative sources (official docs, specs, papers, or standard references). Do not invent facts or metrics; cite the consulted sources in a compact references section at the bottom of the page.

## 2. Write like a friendly, problem-first blog post

Avoid dry textbook definitions. Write like an approachable technical blogger or explainer creator (e.g., conversational, witty where natural, never stiff):

- **Start with the pain**: hook the reader with a concrete problem or "why does this even exist?" moment before introducing terminology.
- **Keep the prose flowing**: let the narrative carry the explanation from intuition to mechanism, tradeoffs, and common misconceptions—using embedded visuals to illuminate the tricky parts rather than replacing the story.

## 3. Craft signature animations (not static boxes and arrows)

Focus on 1–3 deeply crafted inline SVG or Canvas visuals where prose alone is hard to picture—using lightweight CDN libraries when they elevate clarity (e.g., `Anime.js` or `GSAP` for choreography and `stroke-dashoffset` drawing, `Rough.js` for sketches, `D3.js` for data transitions, or `p5.js` for procedural sketches) alongside vanilla JS:

- **Mechanism and object constancy**: depict the actual mechanism (data moving along paths, slots shifting, curves morphing) rather than flashing static flowchart boxes. Give each visual `Play / Pause` and `Prev / Next` controls driven deterministically from `stepIndex`, keeping the same elements on stage as they smoothly transition one focal change at a time with natural easing (`ease-out`/spring, `250–600ms`, staggered reveals) while dimming inactive context.
- **Editorial restraint**: use a calm neutral canvas, hairline strokes (`1–1.5px`), at most 2–3 purposeful semantic accent colors, generous whitespace, and `tabular-nums` for changing values. Avoid default primary-color boxes, heavy borders, and label-to-path collisions.
- **Focused interactivity and responsive layout**: add sliders, toggles, or scenario buttons only when directly manipulating a parameter clarifies a tradeoff. Keep a comfortable reading column on desktop and mobile with `viewBox`-scaled SVGs or responsive Canvas, touch-friendly controls, and zero overflow.

## 4. Verify and visually critique before delivering

Open the generated HTML in a real browser (when a browser tool is available) at desktop and mobile widths to confirm zero console errors, no clipping or horizontal overflow, and working controls. Capture screenshots of each visual across key states (initial, mid-step, final) and inspect them for alignment, label collisions, contrast, whitespace, and hierarchy—polishing any rough spots before returning the absolute file path and a brief summary.
