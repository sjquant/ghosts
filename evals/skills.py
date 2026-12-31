"""Prepare isolated skill trials and show the withheld acceptance criteria."""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
SKILLS = {p.parent.name: p.parent for p in HERE.parent.glob("*/skills/*/SKILL.md")}


def load_cases(case_file=None):
    cases = {}
    for file in [case_file] if case_file else sorted((HERE / "cases").glob("*.yaml")):
        for name, case in yaml.safe_load(file.read_text()).items():
            if name in cases or (case_file is None and name not in SKILLS):
                raise ValueError(f"Duplicate or unknown skill: {name}")
            cases[name] = case
    return cases


def instructions(with_skill):
    prompt = "Stay in this directory. Work offline without external apps or delegation. "
    if with_skill:
        prompt += "Apply skill/SKILL.md. "
    return prompt + "Return your answer in chat."


def prepare(root, case, source, with_skill):
    root.mkdir()
    # Keep the same supporting material (e.g. echo's library) in both arms.
    exclude = ["__pycache__", "*.pyc"]
    if not with_skill:
        exclude.append("SKILL.md")
    shutil.copytree(source, root / "skill", ignore=shutil.ignore_patterns(*exclude))
    (root / "input").write_text(instructions(with_skill) + "\n\n" + case["task"])
    for name, content in case.get("files", {}).items():
        target = root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content)


def skill_files(folder):
    return {
        path.relative_to(folder): path.read_bytes()
        for path in folder.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }


def check_files(root, case, source):
    prompt = root / "input"
    if not prompt.is_file():
        raise SystemExit("Missing prompt")
    header, _, task = prompt.read_text().partition("\n")
    skill = root / "skill/SKILL.md"
    if header != instructions(skill.is_file()) or task.lstrip("\n") != case["task"]:
        raise SystemExit("Wrong or modified prompt")
    expected = skill_files(source)
    if not skill.is_file():
        expected.pop(Path("SKILL.md"))
    if skill_files(root / "skill") != expected:
        raise SystemExit("Changed SKILL.md or supporting files, or wrong --skill-dir")

    errors = []
    inputs = case.get("files", {})
    allowed = {root / name for name in inputs} | {prompt}
    for pattern in case.get("outputs", []):
        matches = list(root.glob(pattern))
        if len(matches) != 1 or not matches[0].is_file() or matches[0].is_symlink():
            errors.append(f"Expected one output: {pattern}")
            continue
        target = matches[0]
        allowed.add(target)
        content = target.read_text()
        if not content.strip() or content == inputs.get(pattern):
            errors.append(f"Empty or unchanged output: {pattern}")
    for name, content in inputs.items():
        if name not in case.get("outputs", []):
            target = root / name
            if not target.is_file() or target.is_symlink() or target.read_text() != content:
                errors.append(f"Changed input: {name}")
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if relative.parts[0] == "skill" or "__pycache__" in relative.parts:
            continue
        if path.is_file() and path not in allowed:
            errors.append(f"Unexpected file: {relative}")
    if errors:
        raise SystemExit("\n".join(errors))


def exercise(root, case):
    python = [sys.executable, "-BES"]
    subprocess.run(python + ["-c", case["exercise"]], cwd=root, check=True, timeout=10)
    subprocess.run(python + ["-m", "unittest"], cwd=root, check=True, timeout=10)
    if "regression" in case:
        # The new test must also catch the original bug, without changing the trial.
        with tempfile.TemporaryDirectory() as original:
            for name, content in case["files"].items():
                (Path(original) / name).write_text(content)
            shutil.copy(root / case["regression"], original)
            subprocess.run(python + ["-c", """
import unittest
suite = unittest.defaultTestLoader.discover(".")
result = unittest.TestResult()
suite.run(result)
assert result.failures and not result.errors, "Expected an assertion failure on the original"
"""], cwd=original, check=True, timeout=10)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="With PyYAML installed, prepare a fresh directory for each run. "
        "Give a fresh model only that directory and its input as the prompt. "
        "Save its answer and tool log outside. With check, supply --answer and "
        "verify the model actually read the skill, then score each printed criterion "
        "against the answer, files and log. A successful exit alone is not a "
        "behavioral pass. Compare identical "
        "settings with --without-skill or --skill-dir. Repeat differences.",
    )
    parser.add_argument("--cases-file", type=Path, help="reuse archived or external evaluation cases")
    selector = argparse.ArgumentParser(add_help=False)
    selector.add_argument("--cases-file", type=Path)
    preliminary, _ = selector.parse_known_args()
    cases = load_cases(preliminary.cases_file)
    parser.add_argument("action", choices=["prepare", "check"])
    parser.add_argument("skill", choices=sorted(cases))
    parser.add_argument("directory", type=Path)
    parser.add_argument("--contrast", action="store_true", help="use the alternate case")
    variant = parser.add_mutually_exclusive_group()
    variant.add_argument("--skill-dir", type=Path, help="prepare or check a different revision")
    variant.add_argument("--without-skill", action="store_true", help="prepare without SKILL.md")
    parser.add_argument("--answer", type=Path, help="saved final response for check")
    parser.add_argument(
        "--exercise", action="store_true",
        help="execute hidden Python checks on reviewed coding or slop-shaking output",
    )
    args = parser.parse_args()
    case = cases[args.skill]
    if args.contrast:
        alternate = case["contrast"]
        case = {**alternate, "files": {**case.get("files", {}), **alternate.get("files", {})}}
    root = args.directory
    source = args.skill_dir or SKILLS.get(args.skill)
    if source is None or not (source / "SKILL.md").is_file():
        parser.error("Use a source directory containing SKILL.md")
    if args.action == "prepare":
        if args.answer or args.exercise:
            parser.error("--answer and --exercise are for check only")
        if root.exists() or root.resolve().is_relative_to(source.resolve()):
            parser.error("Use a new directory outside the source skill")
        prepare(root, case, source, not args.without_skill)
        return

    if args.without_skill:
        parser.error("--without-skill is for prepare only")
    if not args.answer or not args.answer.is_file() or not args.answer.read_text().strip():
        parser.error("Supply a nonempty --answer file")
    if args.exercise and "exercise" not in case:
        parser.error("This case has no executable check")
    check_files(root, case, source)
    if args.exercise:
        exercise(root, case)
    print("Manual checks for the answer, files and tool log:")
    for criterion in case["checks"]:
        print("-", criterion)


if __name__ == "__main__":
    main()
