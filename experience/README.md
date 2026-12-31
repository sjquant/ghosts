# Harvest / Curate / Echo

Three independent agent skills for extracting, curating, and applying experience,
supported by a Python 3.10+ standard-library helper for mechanical collection and validation.
An automated agent run performs extraction, evidence checks, and curation; the helper
never calls an LLM or decides whether a lesson is true. Routine operation is unattended.

## Setup

1. Copy `skills/harvest/assets/config.example.json` either into your Obsidian vault at `<vault>/agent-notes/config.json` (or `<vault>/.experience.json`) or to a personal path such as `~/.config/experience.json`.
2. Fill in `vault` (path to Obsidian vault; optional when stored inside the vault) and `library` (absolute path to the knowledge directory).
   - For Echo, keep principles in the Obsidian vault at `agent-notes/principles` and set `library` to that absolute directory when preparing curation changes. The bundled [library](skills/echo/library/INDEX.md) is preserved knowledge, not Echo's default source. Existing libraries are not migrated automatically.
   - If using GitHub reviews, set `github_login` and add repositories or organizations to the allowlist.
   - Run `gh auth login` for GitHub access (no tokens in config).
3. If stored outside the Obsidian vault (or when multiple vaults have configs), set the environment variable:
   ```sh
   export EXPERIENCE_CONFIG=~/.config/experience.json
   ```
   When stored inside a single registered Obsidian vault at `<vault>/agent-notes/config.json`, `experience.py` discovers it automatically.

### Installation

Install via `skul` (recommended):
```sh
npx @solaqua/skul@latest add --global sjquant/ghosts --include experience/skills/harvest experience/skills/curate experience/skills/echo
```

Or link directly to your agent's skills directory:
```sh
ln -s "$(pwd)/experience/skills/harvest" ~/.agents/skills/ghosts:harvest
ln -s "$(pwd)/experience/skills/curate" ~/.agents/skills/ghosts:curate
ln -s "$(pwd)/experience/skills/echo" ~/.agents/skills/ghosts:echo
```

## Automated operation

An external scheduler or event-driven runner invokes the installed skills through
the chosen agent. Set the config path, source interval and credentials in that
runner's environment. Configure the schedule separately; installing a skill does
not register a job. Run `ghosts:harvest`, then `ghosts:curate` after a successful or partially
successful harvest. The runner must invoke an agent: the Python helper alone
does not extract or curate knowledge. Serialize jobs that share a Vault or Git
working tree. Missing configuration, access failures and deferred candidates go
in the run report; jobs never wait for interactive answers.

### 1. Harvest (Extract Experience)
The job supplies a 7-day, 30-day or explicit interval. The agent reads collected
records, compares independent user corrections across tasks, and saves recurring
decision criteria as candidates. A copied review or repeated instruction is not
an independent occurrence; isolated fixes are not extracted. Helper calls inside the job:
```sh
python3 experience/skills/harvest/scripts/experience.py collect --days 7 > /tmp/packet.json
python3 experience/skills/harvest/scripts/experience.py save --packet /tmp/packet.json --decisions /tmp/decisions.json
```
Use `--dry-run` for automated previews without writes or checkpoints.

### 2. Curate (Refine into Knowledge)
The job processes pending candidates:
- Reads candidate notes from Obsidian inbox.
- Rejects isolated fixes, generic truisms and tutorial rules.
- Verifies repeated user choices in independent contexts and preserves contrary evidence.
- Translates verified project lessons into Markdown documents and updates `INDEX.md`.
- Generates a local Git diff, or creates a PR when `create_pr` is enabled. Never auto-merges.
- Defers unsupported or conflicting rules as `review`, reports the missing decision, and continues other candidates.

Echo reads generalized principles from the selected Obsidian source. Candidate records remain separate evidence.
Candidate IDs refer back to the private Obsidian Vault for original evidence.
Local proposals remain `proposed` until accepted-branch verification; echo must
distinguish those proposals from accepted knowledge.

The job validates the inbox and library before recording its outcome:
```sh
python3 experience/skills/harvest/scripts/experience.py validate /path/to/vault/inbox /path/to/library
```

### 3. Echo (Apply Prior Experience)
Echo checks substantial work once during final review, after an independent result.
It skips routine tasks and initial planning unless explicitly requested.

Echo reads the current Obsidian principles on every invocation. Select an absolute
principles directory explicitly or with `ECHO_LIBRARY`, or select a vault whose
principles live at `agent-notes/principles`. Without a selection, Echo uses only a
unique registered vault containing that root index. Conflicting explicit and
environment selections are reported as ambiguous.

Read `INDEX.md` → matching work-domain index → relevant principles. Candidate
evidence is separate from applicable guidance; `proposed` and evaluation status
remain visible. Echo never writes notes or promotes proposals. If selection or
access fails, it reports the problem and continues the main task without Echo
guidance; it never substitutes bundled, remembered or other installed copies.
The bundled library remains preserved knowledge, not an automatic fallback.

See [direct-source evaluations](../evals/echo/README.md) for cases and limits.

## Testing

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s experience/skills/harvest/tests -v
```
