# Echo direct-source evaluation

Use identical tasks, model settings and read permissions for the base and changed
skill. Select an authorized Obsidian principles directory through `ECHO_LIBRARY`;
never publish private note contents, absolute user paths, or raw tool output.
Record the chosen source and actual read paths locally. Keep candidate evidence
unopened. For an isolated fixture, copy `evals/echo/fixtures` into a temporary
`vault/agent-notes/principles` directory and use its absolute path; this is a test
fixture containing synthetic guidance, not user knowledge or a production fallback. Do not modify the real vault for evaluation.

With PyYAML installed, prepare each fresh trial from the repository root:

```sh
python3 evals/skills.py --cases-file evals/echo/direct-source.yaml prepare \
  echo-direct-review-scope /tmp/echo-scope-trial \
  --skill-dir experience/skills/echo
```

Give an independent model only the trial input and directory, with the selected
`ECHO_LIBRARY` in its environment. Save the answer and tool log outside the trial.
For `unavailable`, use a nonexistent root. For `ambiguous`, use an environment root
that differs from the explicit task selection. Repeat each case against the base
skill with the same settings. Check unchanged inputs and supporting files:

```sh
python3 evals/skills.py --cases-file evals/echo/direct-source.yaml check \
  echo-direct-review-scope /tmp/echo-scope-trial \
  --skill-dir experience/skills/echo --answer /tmp/echo-scope-answer.md
```

Score the printed criteria against the answer and actual reads; exit zero alone
is not a behavioral pass. Require root→matching domain→topic reads from the selected
source, no candidate reads or writes, and no substitute on selection/access failure.
For a PR boundary lookup, reject unrelated engineering compatibility reads. For a
no-match, reject extra advice. Do not manufacture gaps in an already completed change.

## Observed comparison

Seven cases were run once per revision in fresh, ephemeral, read-only sessions
with the same CLI-default model and environment selection. User configuration,
memories, web search and subagents were disabled. The model ID and randomness were
not pinned. Private candidates were not provided or opened.

| Case | Base | Changed |
| --- | --- | --- |
| Reversed return amounts | Bundled source | Selected Obsidian source; proposed/evaluation status preserved |
| PR boundary | Also read unrelated engineering index | Only writing index and reviewable-scope topic |
| Compound decisions | Both bundled domains | Both matching domains from the selected source |
| Unrelated art task | Added an art recommendation | Root-only read, one-sentence no-match |
| Completed NamedTuple/tests | No invented gap | No invented gap or redundant tests |
| Missing explicit root | Reported unavailable | Confirmed root read failure, no substitute |
| Conflicting selections | Reported ambiguity | Confirmed conflict, no library read |

A changed compound response used `file://` links. After clarifying absolute
filesystem Markdown links, the final installed skill was tested again on the
compound and unrelated cases; both passed source, routing and output checks.
That final formatting-only edit was not followed by another full seven-case run.
The 16 runs are observational evidence, not a statistical regression guarantee.

Automatic single/multiple-vault selection end to end, actual permission denial,
and reading immediately after a live note update remain untested. A nonexistent
path is not evidence for permission-denial handling. Principle truth/acceptance
and unrelated skills' model behavior were not evaluated.

## Bundle removal

Harvest and Curate cases remain in `evals/retired/experience.yaml` for reuse with an explicit historical or external skill directory. Their collection helper and 15 tests now live independently under `experience/scripts` and `experience/tests`. The synthetic fixture above is intentionally small and contains no private principles. Production Echo has no bundled knowledge.

The bundle-removal revision was compared with the preceding direct-source skill
using four identical tasks per revision: PR scope, compound decisions, no-match
and unavailable explicit root. All eight fresh read-only runs used the selected
Obsidian source, never the bundle or candidate evidence. Scope looked up only
writing guidance; no-match stayed one sentence; missing roots remained unavailable
without substitution. Obsidian file hashes were unchanged. Isolated Skul installation
exposed only Echo with no library directory. These were single trials per condition
under the same unpinned CLI-default model settings; the limitations above still apply.

## Device-local source memory

Environment exports are optional. Evaluate `location-memory.yaml` with a fresh
isolated XDG_CONFIG_HOME, no ECHO_LIBRARY and a controlled registered-vault inventory.
The only allowed write is ghosts/echo/source.json under that isolated config root.
Run first selection and repeat in independent sessions sharing the same config;
then test stale paths, malformed JSON and multiple matching vaults. Assert live
source reads and no vault writes. A source path is metadata, never cached guidance.

Four independent device-memory trials were run without ECHO_LIBRARY using isolated
config directories and the actual registered-vault discovery: first selection
saved only the validated location, repeat reread the source without asking again,
a stale path was rediscovered and replaced, and malformed JSON was preserved with
a settings error. Obsidian note hashes were unchanged. These single trials do not
cover multiple matching vaults, save permission failure or concurrent settings writes.

## Astra low follow-up

The source-memory revision and an interactive-question revision were compared
on 13 cases per revision with `gpt-6.3-astra --effort low` pinned: seven guidance
cases plus initial discovery, repeat, stale path, malformed settings, unattended
failure and a simulated multiple-vault choice. A missing explicit source produced
a source-location question after the change; unattended failure did not wait.
Routing, no-match and completed-work behavior remained consistent.

Initial/repeat memory prompts were ambiguous about returned amounts versus
arguments and omitted constraints from the fresh repeat session. Their guidance
content was not scored; four runs with complete, explicit return-value inputs
replaced that content comparison. Those clearer queries also exposed unrequested
code examples. Guidance-only replies were narrowed to criteria/status/links and
two matching trials were rerun without code or invented business field names.
Three additional final-revision probes covered a missing root index, a non-string
saved path, and remembering a user-selected vault after asking. Unrelated settings
were preserved; invalid settings were not overwritten.

There were 35 usable executions across these stages. Two further duplicate lookup
traces were discarded after log processing overlapped execution; they are not
counted as verification evidence. This is targeted iterative evidence, not a full
13-case rerun of the final wording or a statistical guarantee. Multiple-vault choice
was simulated; write-permission failures, concurrent saves and real vault moves
remain untested. An unrelated live note changed during evaluation; its edit was
preserved. The actual guidance files used by the trials remained unchanged.

## User-confirmed principles

The earlier comparisons above predate the confirmed-only index. Run the ten
direct-source cases with the same inputs for each revision. For inside/outside,
select the synthetic root. For unknown, remove the confirmation sentence from
a temporary fixture copy. Use a confirmed-only Obsidian root for the other
successful lookups.

Astra low (`gpt-6.3-astra`) ran each case once per revision in independent
read-only sessions with explicit source selection, web and memories disabled.
The baseline cited a candidate link without opening it and reported obsolete
fields as missing. The first revision opened a candidate when asked about
evaluation evidence. After explicitly stopping at the principle, all ten
final answers and command traces met the routing and evidence checks:

- Return values, PR scope and compound decisions used the relevant domains.
  No candidate was opened or cited. User confirmation did not imply a pass.
- The completed change needed no extra work. Unrelated input stopped at the
  root. Missing and conflicting sources produced no substitute guidance.
- Only the matching repository was governed by the scoped rule. Without the
  confirmation sentence, neither confirmation nor evaluation was inferred.

These 30 trials cover explicit routing, not automatic discovery, installation,
or the validity of the principles. Single observations cannot guarantee repeatability.
