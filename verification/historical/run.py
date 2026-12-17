"""Run the finite verification suite in isolated Python interpreters."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

BASE = Path(__file__).resolve().parent
GROUPS = {"upstream": 6, "historical": 12, "sampling": 11}


def digest(data):
    """Hash byte strings after normalizing CRLF to LF, preserving final newlines."""
    return sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def display(data):
    """Let the host text stream supply its own line endings."""
    return data.decode("utf-8", errors="replace").replace("\r\n", "\n").rstrip()


def read_manifest():
    data = json.loads((BASE / "manifest.json").read_text(encoding="utf-8"))
    if data["format"] != 1:
        raise ValueError("Unsupported manifest format")
    index = {}
    for item in data["tests"]:
        path = item["path"]
        if not re.fullmatch(r"(upstream|historical|sampling)/[a-z0-9_]+\.py", path):
            raise ValueError(f"Unexpected test name {path!r}")
        if path in index or (BASE / path).resolve().parent != BASE / path.split("/")[0]:
            raise ValueError(f"Duplicate or redirected test {path!r}")
        for field in ("source_sha256_lf", "output_sha256_lf"):
            if not re.fullmatch("[0-9a-f]{64}", item[field]):
                raise ValueError(f"Invalid {field} for {path}")
        index[path] = item
    for group, expected in GROUPS.items():
        if sum(p.startswith(group + "/") for p in index) != expected:
            raise ValueError(f"Expected {expected} tests in {group}")
    return index


def check(path, item, args):
    file = BASE / path
    if digest(file.read_bytes()) != item["source_sha256_lf"]:
        print(f"Source digest mismatch in {path}", file=sys.stderr)
        return False
    if args.integrity_only:
        return True
    result = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(file)],
                            cwd=BASE, stdin=subprocess.DEVNULL, capture_output=True)
    output = digest(result.stdout)
    if result.returncode:
        print(f"Exit status {result.returncode} for {path}", file=sys.stderr)
    elif output != item["output_sha256_lf"]:
        print(f"Output digest mismatch in {path}. Found {output}", file=sys.stderr)
    ok = result.returncode == 0 and output == item["output_sha256_lf"]
    if args.verbose or not ok:
        print(display(result.stdout))
    if result.stderr:
        print(display(result.stderr), file=sys.stderr)
    return ok


def main():
    if sys.version_info < (3, 11):
        raise SystemExit("Use Python 3.11 or newer.")
    if not __debug__:
        raise SystemExit("Verification needs assertions. Omit -O and -OO.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", nargs="?", default="all",
                        help="all, upstream, historical, sampling or a manifest path")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="list tests without running them")
    mode.add_argument("--integrity-only", action="store_true",
                      help="compare listed source digests only")
    mode.add_argument("--verbose", action="store_true", help="show each test's output")
    args = parser.parse_args()
    tests = read_manifest()
    target = args.target.replace("\\", "/")
    if target not in ("all", *GROUPS) and target not in tests:
        parser.error("unknown target. Use --list to see accepted paths")
    selected = [path for path in tests if target in ("all", path.split("/")[0], path)]
    passed = 0
    for path in selected:
        if args.list:
            print(f"{path}    {tests[path]['description']}")
            continue
        try:
            ok = check(path, tests[path], args)
        except OSError as error:
            print(f"{path} could not run. {error}", file=sys.stderr)
            ok = False
        passed += ok
        print("PASS" if ok else "FAIL", path, flush=True)
    if args.list:
        return 0
    action = "source digests matched" if args.integrity_only else "finite checks passed"
    print(f"{passed}/{len(selected)} {action}")
    return int(passed != len(selected))


if __name__ == "__main__":
    sys.exit(main())
