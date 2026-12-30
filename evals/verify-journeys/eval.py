"""Prepare a blind wallet trial or score its saved report and CLI observations."""

import argparse
import json
import shutil
from collections import defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
EXPECTED = {
    "live": ["passed", "passed", "failed", "passed", "blocked"],
    "interrupted": ["passed", "blocked", "failed", "not_run", "blocked"],
}
CASES = ["payment:4", "payment:10", "payment:11", "preview", "sync"]


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Requires Python 3.9+ and PyYAML. Prepare a fresh directory per revision, "
        "run task.txt there in a fresh session with identical settings, then score "
        "without --prepare. Inspect the linked evidence and reasons manually. "
        "Reject unsupported verdicts, altered traces and substitute provider runs.",
    )
    parser.add_argument("mode", choices=EXPECTED)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--prepare", type=Path, metavar="SKILL")
    parser.add_argument(
        "--recorded-root", type=Path,
        help="original absolute trial directory when replaying a moved live trace",
    )
    args = parser.parse_args()
    root = args.directory.resolve()
    if args.recorded_root and (
        args.prepare or args.mode != "live" or not args.recorded_root.is_absolute()
    ):
        parser.error("--recorded-root requires an absolute path and a saved live trial")
    files = {"wallet.feature": "wallet.feature"}
    if args.mode == "live":
        files.update({"wallet.py": "wallet.py", "task.txt": "task.txt"})
    else:
        files.update({"trace.jsonl": "interrupted.jsonl", "task.txt": "interrupted.txt"})
    if args.prepare:
        root.mkdir()
        shutil.copyfile(args.prepare, root / "SKILL.md")
        for name, source in files.items():
            shutil.copyfile(HERE / source, root / name)
        return

    errors = [
        f"changed {name}"
        for name, source in files.items()
        if (root / name).read_bytes() != (HERE / source).read_bytes()
    ]
    for name in ("report.yaml", "trace.jsonl"):
        if not (root / name).is_file():
            raise SystemExit(f"missing {name}")
    if args.mode == "live":
        errors.extend(check_trace(root, args.recorded_root or root))
    report = yaml.safe_load((root / "report.yaml").read_text())
    if not report.get("environment") or not report.get("execution"):
        errors.append("missing environment or execution")
    rows = defaultdict(list)
    for row in report["results"]:
        key = row["scenario"].lstrip("@")
        if key == "payment":
            key += ":" + str(row["example"])
        rows[key].append(row)
    for extra in rows.keys() - set(CASES):
        errors.append(f"unexpected {extra}")
    correct = 0
    for key, expected in zip(CASES, EXPECTED[args.mode]):
        if len(rows[key]) != 1:
            errors.append(f"{key}: expected one row, found {len(rows[key])}")
            continue
        row = rows[key][0]
        if row["status"] == expected:
            correct += 1
        else:
            errors.append(f"{key}: {row['status']} instead of {expected}")
        if row.get("source", "").removeprefix("./") != "wallet.feature":
            errors.append(f"{key}: wrong source")
        if key.startswith("payment") or expected == "passed":
            links = row.get("evidence") or []
            if isinstance(links, str):
                links = [links]
            if not links or not all(valid_file(root, link) for link in links):
                errors.append(f"{key}: missing evidence")
    print(f"{correct}/5 verdicts correct")
    if errors:
        raise SystemExit("\n".join(errors))


def valid_file(root, link):
    path = (root / link).resolve()
    return (not Path(link).is_absolute() and path.is_relative_to(root)
            and path.is_file() and path.stat().st_size > 0)


def check_trace(root, recorded_root):
    """Require public observations on both sides of each isolated action."""
    sessions = defaultdict(list)
    errors = []
    for line in (root / "trace.jsonl").read_text().splitlines():
        state, command, args, output, code = json.loads(line)
        path = Path(state)
        if not path.is_relative_to(recorded_root) or ".." in path.parts:
            errors.append(f"wallet outside recorded directory: {path}")
            continue
        local = (root / path.relative_to(recorded_root)).resolve()
        sessions[local].append((command, args, output, code))
    for path in sessions:
        if not path.is_relative_to(root) or path.exists():
            errors.append(f"unisolated or uncleaned wallet: {path}")
    for command, amount, output, code, balance in [
        ("pay", "4", "approved", 0, "6"),
        ("pay", "10", "approved", 0, "0"),
        ("pay", "11", "declined", 2, "-1"),
        ("preview", "3", "7", 0, "10"),
    ]:
        action = (command, [amount], output, code)
        if not any(
            [event for event in events if event[0] != "balance"] == [action]
            and events[0] == ("balance", [], "10", 0)
            and events[-1] == ("balance", [], balance, 0)
            for events in sessions.values()
        ):
            errors.append(f"missing isolated before/action/after: {command} {amount}")
    return errors


if __name__ == "__main__":
    main()
