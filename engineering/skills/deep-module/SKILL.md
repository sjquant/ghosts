---
name: ghosts:deep-module
description: Assess whether a module hides implementation details behind a simple interface for its callers.
disable-model-invocation: true
---

Review from the intended caller's perspective at two scales.

At the API, reconstruct what a caller must know or do in order. Look for repeated call sequences, state or representation knowledge, lifecycle, retries, concurrency and public methods meant only for internal collaboration.

Across the operation, trace one requirement through callers and collaborators. Trace a caller choice from entry to completion. Check whether independent responsibilities have accidentally been given the same lifetime. Vary one option at a time and compare what should stay the same across paths, including failure and cleanup. Could a different owner or eliminating an interaction remove the obligation more effectively than a local interface change?

For each candidate, name the caller and the knowledge or coordination it could shed. Skip internal bugs without that burden. Verify against actual calls and contracts. Preserve legitimate caller decisions. Report only material leaks, with API and call-site evidence, impact and the simplest recommendation that addresses the cause. Distinguish existing failures from future risks. If none, say so.
