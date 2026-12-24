---
name: ghosts:deep-module
description: Assess whether a module hides implementation details behind a simple interface for its callers.
disable-model-invocation: true
---

Evaluate module depth at each boundary, including internal ones. A deep module hides substantial behavior behind a simple interface. A shallow module costs callers nearly as much to understand as it saves.

When the scope is open, sample several public operations before choosing where to dig. Follow callers across boundaries. Look for a decision repeated by independent callers, a protocol they must reconstruct, or a layer that mirrors its neighbor. Rank candidates by how much work or knowledge callers could shed.

Mentally remove each layer. What would its callers have to implement, know or coordinate? If two layers express the same contract, consider merging them while preserving useful public entry points. A short function may still own a policy or lifecycle worth keeping.

Trace a caller choice across the operation. Look for information leakage when multiple components must agree on one implementation decision. Compare moving that decision to one owner with changing the local API. Check alternative paths, failures and independent lifetimes.

Cite callers and implementation. Explain the tradeoff, including what must survive a redesign. Separate unnecessary indirection from actual failures. If the boundary earns its place, say why.
