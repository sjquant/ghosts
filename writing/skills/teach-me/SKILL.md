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

## 3. Embed purposeful animations (no static walls of text)

Place custom inline SVG or Canvas animations directly inside the article where prose alone is hard to picture—using lightweight CDN libraries when they elevate clarity (e.g., `Anime.js` or `GSAP` for keyframe choreography and `stroke-dashoffset` path drawing, `Rough.js` for whiteboard-style sketches, `D3.js` for data-driven transitions, or `p5.js` for procedural/particle sketches) alongside vanilla JS:

- **Guided step animations**: give each visual `Play / Pause` and `Prev / Next` controls that animate one focal change at a time in sync with short captions. Compute each step's state deterministically from `stepIndex` so backward scrubbing (`Prev`) never desynchronizes.
- **Optional interactive controls**: add lightweight sliders, toggles, or scenario buttons only when directly manipulating a parameter genuinely clarifies a "what if" tradeoff.
- **Blog-readable, responsive layout**: use a comfortable reading column on both desktop and mobile viewports, with `viewBox`-scaled SVGs or responsive Canvas, touch-friendly controls, and zero horizontal overflow or clipped labels.

## 4. Verify before delivering

Open the generated HTML file in a real browser (using an available browser tool if present) at both desktop and mobile widths to confirm zero console errors, no layout clipping or horizontal overflow, and working step/animation controls. Return the absolute file path and a brief summary of what the learner can explore.
