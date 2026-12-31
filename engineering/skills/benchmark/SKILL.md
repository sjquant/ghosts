---
name: ghosts:benchmark
description: Review performance claims or benchmark scripts, write and verify a benchmark, or run a comparison.
disable-model-invocation: true
---

Use the steps the request calls for.

- **Review:** assess each claim against the supplied record or trace the script's timed work. Explain how each flaw affects the verdict and give the smallest fix or rerun. Leave files unchanged for review alone.
- **Write:** reuse the project's runner and conventions. When feasible, smoke-test a valid case and confirm the script rejects a deliberately wrong result. Give the command and what you verified. A smoke test alone cannot establish a speedup.
- **Measure:** run the benchmark and inspect its outputs. If blocked, identify the missing evidence and how to obtain it.

## Check the harness

- Define the metric, unit, workload and completion point. Use a monotonic timer. Exclude setup and validation unless part of the target operation. Include startup for cold starts. Warm up separately for steady state.
- Await completion and consume lazy results inside timing. Check completed work and values against a trusted reference. Count failures, retries and dropped work. Report invalid runs and resolve them before declaring a winner.
- Restore equivalent inputs and cache state before each trial. For cold lookups, verify both sides miss even when they share a cache. Match production builds, versions and concurrency. Check host load and load-generator saturation. Tune each option for its intended use before recommending one.

## Compare performance

- Interleave at least five measured runs per side, varying which runs first. For a requested ballpark, label a single run and still check completion and correctness. Never choose between options from one run.
- Profile separately to explain a difference. Check physical limits and the changed stage's share of total latency. Measure the full path for user-facing claims. Label projections as estimates.
- For close calls, use the runner's statistics or repeat paired trials. Report no measurable difference for a stable tie. If evidence is insufficient or invalid, report inconclusive and name the smallest check that could settle it.

Lead with the verdict on the requested metric. Give units, sample counts and supporting evidence. Summarize repeated runs with a median and range. Compute overall request p95 from pooled samples or estimate it from merged, compatible histograms. Per-run percentiles alone are insufficient. Separate observations from explanations and guarantees.
