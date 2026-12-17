"""Check the exact bytes of the files listed in the research edition 2.0 manifest."""
from pathlib import Path
from hashlib import sha256
import json
import re
import sys

root = Path(__file__).resolve().parents[1]
manifest = root / "SHA256SUMS-v2.txt"
seen = {}
failures = []
for line in manifest.read_text(encoding="utf-8").splitlines():
    match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
    if not match:
        sys.exit("Malformed SHA-256 entry")
    expected, name = match.groups()
    p = (root / name).resolve()
    if name in seen or not p.is_relative_to(root) or p == manifest:
        sys.exit("Invalid manifest path " + name)
    seen[name] = expected
    if not p.is_file() or sha256(p.read_bytes()).hexdigest() != expected:
        failures.append(name)
pdfs = json.loads((root / "verification/pdf-inventory.json").read_bytes())
for name, info in pdfs.items():
    if seen.get(name) != info["sha256"]:
        failures.append("PDF inventory " + name)
if len(pdfs) != 8 or sum(info["pages"] for info in pdfs.values()) != 510:
    failures.append("Incorrect document counts")
if failures:
    print(*failures, sep="\n")
    sys.exit("Release verification failed.")
print(f"{len(seen)} edition files matched SHA-256. All eight PDF hashes agree with the inventory.")
print("Other files, including legacy files and local builds, are outside this manifest.")

