# Echo and experience tools

Echo reads current principles from Obsidian during final review. The root index
identifies user-confirmed guidance. User confirmation alone does not establish
that a principle passed an evaluation.

Metamong collects and verifies evidence. Harvest and Curate are no longer
installable skills. Their collection tools, data contracts, templates and
evaluation cases remain available independently.

## Install Echo

```sh
npx @solaqua/skul@latest add --global sjquant/ghosts experience --include skills/echo
```

Alternatively, link the skill from the repository root.

```sh
ln -s "$(pwd)/experience/skills/echo" ~/.agents/skills/ghosts:echo
```

Manage existing installations and scheduled jobs separately. This repository
change leaves global installations, external schedules and Obsidian settings
untouched.

## Collect and verify evidence

The Python 3.10+ tools use the standard library to collect source records and
validate Markdown structure. They do not call an LLM or judge whether a
principle is valid. Metamong checks independent user decisions, counterexamples,
sources and scope. Keep private evidence separate from principles in Obsidian.
The Echo installation contains no copy of user knowledge.

1. Copy the [example configuration](assets/config.example.json) to
   `<vault>/agent-notes/config.json`, `<vault>/.experience.json` or a private location.
2. Set `vault` and the target `library`. The tools discover the configuration
   automatically when Obsidian has one registered vault. For multiple vaults
   or an external file, specify the path with `EXPERIENCE_CONFIG` or `--config`.
3. For GitHub, configure the login and allowed repositories. Authenticate
   with `gh auth login`. Keep tokens out of the configuration.

```sh
python3 experience/scripts/experience.py collect --days 7 > /tmp/packet.json
python3 experience/scripts/experience.py save --packet /tmp/packet.json --decisions /tmp/decisions.json --dry-run
python3 experience/scripts/experience.py validate /path/to/vault/inbox /path/to/library
```

Review the decisions before running `save` without `--dry-run`. Run one job at
a time against a shared vault. Report source failures and unread records
explicitly. The existing `.harvest-state.json` and lock file names preserve
checkpoints and coordination between runs.

See the [candidate contract](references/candidate-contract.md),
[supported sources](references/sources.md) and templates for
[candidates](templates/candidate.md), [principles](templates/knowledge.md)
and the [index](templates/INDEX.md).

## Use Echo

Prepare an independent result first, then use Echo once during final review.
You can also request a lookup at any time.

Echo looks for `agent-notes/principles/INDEX.md` in registered Obsidian vaults
without requiring environment variables. It selects a unique match or asks you
to choose among multiple matches. On each device, Echo saves only the validated
`principles_directory` in `$XDG_CONFIG_HOME/ghosts/echo/source.json`, falling
back to `~/.config/ghosts/echo/source.json` when the variable is unset.
Discovery runs independently on a new device.

Echo checks the saved location on every run. If the directory or root index
disappears, Echo reports the stale path and searches registered vaults again.
If it cannot find the source, it asks for a vault or directory. Unattended
runs report an incomplete review and continue without waiting. Echo leaves
malformed or inaccessible settings untouched.

An explicit path or `ECHO_LIBRARY` overrides the default for one invocation
unless you ask Echo to remember the selection. Keep personal paths out of
the repository.

Echo reads the root index, the relevant domain indexes and the matching
principles directly from the vault. A principle with `scope: repository`
applies only to the named repository. The `candidate_ids` field records
provenance. Echo never opens or cites candidate notes and never edits the
vault. If selection is ambiguous or access fails, Echo reports the problem
and continues the main task without substituting cached guidance or another
installation. Echo no longer bundles a library.

## Evaluate

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s experience/tests -v
python3 evals/skills.py prepare echo /tmp/echo-trial
```

The [retired evaluation inputs](../evals/retired/experience.yaml) preserve
collection and verification cases and counterexamples outside the active
skill list. To reuse them with an external skill, specify `--cases-file` and
`--skill-dir`. Assess the response, files read and side effects against each
criterion. A successful process exit alone cannot establish correct behavior.
