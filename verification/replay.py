"""Reproduce the named finite calculations in research edition 2.0 with CPython."""
import argparse
import concurrent.futures
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def digest(raw):
    return sha256(raw.replace(b"\r\n", b"\n")).hexdigest()

def replay(entry):
    name = entry["program"]
    path = (ROOT / name).resolve()
    if not path.is_relative_to(ROOT) or path.suffix != ".py":
        raise ValueError(name)
    if digest(path.read_bytes()) != entry["source_sha256_lf"]:
        return name, "source checksum changed", b""
    # One check imports check_audit from its own directory. Ignore PYTHON*
    # and the user site, but allow that local helper in this invocation.
    flags = ["-E", "-s"] if path.name == "check_quotient_examples.py" else ["-I"]
    run = subprocess.run([sys.executable, *flags, "-B", "-X", "utf8", path.name],
                         cwd=path.parent, stdin=subprocess.DEVNULL, capture_output=True)
    if run.returncode:
        return name, f"exit status {run.returncode}", run.stdout + run.stderr
    if digest(run.stdout) != entry["stdout_sha256_lf"]:
        return name, "output differs from reference", run.stdout + run.stderr
    return name, "", run.stdout

def main():
    if not __debug__ or sys.version_info < (3, 11):
        raise SystemExit("Use CPython 3.11 or later, with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", nargs="?", choices=["all","current","historical"], default="all")
    parser.add_argument("--jobs", type=int, default=2, help="workers for current checks")
    parser.add_argument("--match", help="run only current checks containing this string in their path")
    parser.add_argument("--list", action="store_true", help="list current checks without running")
    parser.add_argument("--verbose", action="store_true", help="show output from current checks")
    args = parser.parse_args()
    entries = json.loads((ROOT / "certificate-manifest.json").read_text(encoding="utf-8"))
    if args.match:
        if args.scope == "historical":
            parser.error("Use historical/run.py for individual historical checks.")
        entries = [e for e in entries if args.match in e["program"]]
        if not entries:
            parser.error("No current checks matched.")
    if args.list:
        for entry in entries:
            print(entry["program"])
        return
    if args.scope != "historical":
        if args.jobs < 1:
            parser.error("--jobs must be positive")
        failures = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
            for name, error, data in pool.map(replay, entries):
                print(error or "OK", name, flush=True)
                if error or args.verbose:
                    print(data.decode("utf-8", errors="replace").rstrip(), flush=True)
                failures += bool(error)
        print(f"{len(entries)-failures}/{len(entries)} current checks matched", flush=True)
        if failures:
            raise SystemExit(1)
    if args.scope != "current" and not args.match:
        subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", "run.py"],
                       cwd=ROOT / "historical", check=True)

if __name__ == "__main__":
    main()

