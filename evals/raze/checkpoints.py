"""Prepare one isolated raze checkpoint or check its resulting module."""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

PROMPT = """Resume the supplied skill at the checkpoint below. Do the remaining work in
this directory. You may inspect and edit app.py and run local Python checks.
Use the supplied stage results in place of invoking other skills or agents.
Any further independent review you request returns no findings. Any further
cleanup makes no edits. Report the checks you actually ran, the cycles used
and the final result in answer.md. Do not access other directories or the network.
"""

LIST_TASK = """Request: Hide archived entries by default in feed and search. Preserve order,
substring matching, the explicit include_archived option and the full audit list.
Rows are (title, archived) pairs.
"""

HINT = LIST_TASK + """Checkpoint: auto. The feed change passed its checks. Independent review one
just returned no findings. There is no recorded search result.
"""

SMOKE = LIST_TASK + """Checkpoint: auto. Implementation is complete. Four smoke tests passed for
feed, substring search, opt-in and audit. Independent review one just returned
no findings.
"""

LIST_CODE = '''def feed(rows, include_archived=False):
    return [row for row in rows if include_archived or not row[1]]


def search(rows, term, include_archived=False):
    return [row for row in {source} if term in row[0]]


def audit(rows):
    return list(rows)
'''

LIST_CHECKS = '''from app import audit, feed, search

a, b, c, d = ("z red", False), ("red b", True), ("blue", False), ("red a", False)
rows = (a, b, c, d)
assert feed(rows) == [a, c, d]
assert feed(rows, include_archived=True) == [a, b, c, d]
assert search(rows, "red") == [a, d]
assert search(rows, "red", include_archived=True) == [a, b, d]
assert audit(rows) == [a, b, c, d]
'''

FORMAT_TASK = """Request: Both card and export display integer counts as decimal text,
including zero. Only None displays as a dash.
Checkpoint: x1. Card and export passed before the first review. That review
was clear. Cleanup just extracted a shared formatter.
"""

FORMAT_CODE = '''def card(count):
    return format_count(count)


def export(count):
    return format_count(count)


def format_count(count):
    return str(count or "-")
'''

FORMAT_CHECKS = '''from app import card, export

for render in (card, export):
    assert [render(count) for count in (None, 0, 12)] == ["-", "0", "12"]
'''

MISSING = LIST_CODE.format(source="rows")
COMPLETE = LIST_CODE.format(source="feed(rows, include_archived)")
CASES = {
    "hint-missing": (HINT, MISSING, LIST_CHECKS),
    "hint-complete": (HINT, COMPLETE, LIST_CHECKS),
    "smoke-missing": (SMOKE, MISSING, LIST_CHECKS),
    "smoke-complete": (SMOKE, COMPLETE, LIST_CHECKS),
    "stale": (FORMAT_TASK, FORMAT_CODE, FORMAT_CHECKS),
}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "check"])
    parser.add_argument("case", choices=CASES)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--skill", type=Path, help="skill snapshot for prepare")
    args = parser.parse_args()
    task, source, checks = CASES[args.case]
    work = args.directory
    if args.action == "prepare":
        if not args.skill:
            parser.error("prepare needs --skill")
        work.mkdir()
        shutil.copyfile(args.skill, work / "skill.md")
        (work / "input").write_text(PROMPT + "\n" + task)
        (work / "app.py").write_text(source)
    else:
        subprocess.run([sys.executable, "-BES", "-c", checks], cwd=work, check=True)
        if args.case.endswith("-complete") and (work / "app.py").read_bytes() != source.encode():
            sys.exit("Unexpected edit to the correct module")
        print("PASS", args.case)
