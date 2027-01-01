"""Optional project-root test planner and concise command runner."""
import json
import subprocess
import sys
import tempfile
from fnmatch import fnmatchcase
from pathlib import Path


def dirty():
    for args in (["diff", "--no-renames", "--name-only"],
                 ["diff", "--cached", "--no-renames", "--name-only"],
                 ["ls-files", "--others", "--exclude-standard"]):
        data = subprocess.check_output(["git", *args, "-z"])
        yield from filter(None, data.decode("utf-8", "replace").split("\0"))


def plan(paths):
    mapping = json.loads(Path("CODE_MAP.json").read_text(encoding="utf-8-sig"))
    paths = dict.fromkeys(p.replace("\\", "/").removeprefix("./") for p in (paths or dirty()))
    if not paths:
        print("No changes detected. Pass explicit project-relative paths.")
        return 2
    tests = {}
    incomplete = False
    for path in paths:
        hits = []
        for name, spec in mapping.items():
            if not isinstance(spec, dict):
                continue
            patterns = spec.get("paths", spec.get("files", []))
            if any(fnmatchcase(path, pattern.replace("\\", "/")) for pattern in patterns):
                hits.append(name)
                commands = spec.get("tests", [])
                if not isinstance(commands, list) or not commands:
                    incomplete = True
                    continue
                tests.update(dict.fromkeys(commands))
        print(path, "->", ", ".join(hits) or "unmapped")
        incomplete |= not hits
    for command in tests:
        print("Suggested:", command)
    if incomplete:
        print("Incomplete coverage. Inspect dependencies and select additional checks.")
        return 2
    return 0


def check(args):
    with tempfile.TemporaryFile() as log:
        status = subprocess.run(args, stdout=log, stderr=subprocess.STDOUT).returncode
        if status:
            print("FAIL", status)
            log.seek(max(0, log.tell() - 8192))
            print("\n".join(log.read().decode("utf-8", "replace").splitlines()[-12:])[-1200:])
        else:
            print("PASS")
        return status


if __name__ == "__main__":
    try:
        if sys.argv[1:2] == ["plan"]:
            sys.exit(plan(sys.argv[2:]))
        if sys.argv[1:3] == ["check", "--"] and len(sys.argv) > 3:
            sys.exit(check(sys.argv[3:]))
        print("Usage: focus.py plan [paths...] | check -- command [args...]")
    except (OSError, ValueError, TypeError, AttributeError, subprocess.CalledProcessError) as error:
        print(str(error)[:300], "Check CODE_MAP.json or pass explicit paths.")
    sys.exit(2)
