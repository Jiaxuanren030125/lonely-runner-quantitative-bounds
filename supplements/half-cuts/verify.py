"""Verify the files and replay the finite checks in Supplement 1.

From the repository root run
    python -I -B -X utf8 supplements/half-cuts/verify.py
Append --build for a separate Tectonic build, leaving the issued PDF intact.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXPECTED = {
    "check-split.py": (9, 27, 92, 754, 2530),
    "check-score.py": (11, 65, 1807, 346, 511, 3355, 2044),
    "check-one-sample.py": (9, 2524, 108, 5568, 16704, 432, 109, 216),
    "check-examples.py": (7, 26920, 3045, 9, 158285094563439, 1217948187500000),
    "check-periods.py": (3382, 120),
}


def check_files():
    listed = set()
    manifest = HERE / "SHA256SUMS.txt"
    for line in manifest.read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([a-f0-9]{64})  (.+)", line)
        if not match:
            raise SystemExit("Malformed digest line")
        digest, name = match.groups()
        path = (HERE / name).resolve()
        if not path.is_relative_to(HERE) or path in listed or path == manifest:
            raise SystemExit("Unexpected path " + name)
        if not path.is_file() or sha256(path.read_bytes()).hexdigest() != digest:
            raise SystemExit("Digest failed for " + name)
        listed.add(path)
    required = {HERE / name for name in (
        "README.md", "REVIEW.md", "half-cuts.pdf", "half-cuts.tex", "verify.py"
    )}
    required.update(HERE / "checks" / s for s in EXPECTED)
    for source in [HERE / "half-cuts.tex", *(HERE / "sections").glob("*.tex")]:
        for rel in re.findall(r"\\input\{(sections/[^}]+)\}", source.read_text(encoding="utf-8")):
            required.add(HERE / (rel + ".tex"))
    if required != listed:
        raise SystemExit("Unexpected or missing supplement files in the manifest")
    print(f"PASS  {len(listed)} supplement files matched SHA-256.", flush=True)


def finite_checks():
    for name, counts in EXPECTED.items():
        result = subprocess.run(
            [sys.executable, "-I", "-B", "-X", "utf8", name],
            cwd=HERE / "checks", stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, check=True, encoding="utf-8"
        )
        if tuple(map(int, re.findall(r"\d+", result.stdout))) != counts:
            raise SystemExit(f"Review changed output from {name}\n{result.stdout}")
        print(f"PASS  {name}\n{result.stdout.strip()}", flush=True)
    print("All five finite replays passed. Limit statements require the written arguments.")


def rebuild():
    out = ROOT / "build" / "half-cuts"
    out.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp) / "supplements" / "half-cuts"
        (stage / "sections").mkdir(parents=True)
        (Path(tmp) / "typesetting").mkdir()
        shutil.copyfile(ROOT / "typesetting/lrc-style.tex", Path(tmp) / "typesetting/lrc-style.tex")
        shutil.copyfile(HERE / "half-cuts.tex", stage / "half-cuts.tex")
        for path in (HERE / "sections").glob("*.tex"):
            shutil.copyfile(path, stage / "sections" / path.name)
        subprocess.run(
            ["tectonic", "-X", "compile", "--keep-logs", "half-cuts.tex"],
            cwd=stage, check=True
        )
        log = stage / "half-cuts.log"
        shutil.copyfile(log, out / log.name)
        findings = re.findall(
            r"^.*(?:Overfull|undefined|multiply defined|Missing character|^!).*$",
            log.read_text(encoding="utf-8", errors="replace"), flags=re.MULTILINE
        )
        if findings:
            raise SystemExit("\n".join(findings))
        shutil.copyfile(stage / "half-cuts.pdf", out / "half-cuts.pdf")
    print("Rebuilt PDF and final TeX log in build/half-cuts/.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="also rebuild with Tectonic")
    args = parser.parse_args()
    check_files()
    finite_checks()
    if args.build:
        rebuild()
