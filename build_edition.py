"""Compile the eight edition 2.0 documents from a copy of the sources."""
import argparse
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
DOCUMENTS = {
    "summary": "research-summary/Jiaxuan_Ren_LRC_Research_Summary",
    "main": "papers/main-paper",
    "arithmetic": "papers/arithmetic-methods",
    "sampling": "papers/sparse-sampling",
    "tools": "papers/auxiliary-tools",
    "discrepancy": "open-problems/residual-discrepancy",
    "bottlenecks": "open-problems/current-bottlenecks",
    "methods": "methodology/multi-agent-research",
}
FATAL = re.compile(r"Overfull \\[hv]box|There were undefined|multiply defined|Missing character:|"
                   r"^(?:LaTeX|Package \w+) Warning: (?:Reference|Citation) .+ undefined|^!", re.M)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("names", nargs="*", metavar="name", help=", ".join(DOCUMENTS))
    ap.add_argument("--out", type=Path, default=ROOT / "build" / "edition-2")
    args = ap.parse_args()
    targets = args.names or list(DOCUMENTS)
    for name in targets:
        if name not in DOCUMENTS:
            ap.error("Unknown target " + name)
    out = args.out.resolve()
    for name in targets:
        path = Path(DOCUMENTS[name] + ".pdf")
        if (out / path).resolve() == (ROOT / path).resolve():
            ap.error("Choose an output directory separate from the published PDFs.")
    if not shutil.which("tectonic"):
        ap.error("Install Tectonic with its -X compile interface and place it on PATH.")
    with tempfile.TemporaryDirectory(prefix="lrc-") as tmp:
        work = Path(tmp)
        for folder in ("figures", "proofs", "typesetting"):
            for f in (ROOT / folder).rglob("*.tex"):
                dest = work / f.relative_to(ROOT)
                dest.parent.mkdir(exist_ok=True, parents=True)
                shutil.copyfile(f, dest)
        for name in targets:
            f = Path(DOCUMENTS[name] + ".tex")
            doc = work / f
            doc.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(ROOT / f, doc)
            print("Compiling", f.as_posix(), flush=True)
            subprocess.run(["tectonic", "-X", "compile", "--keep-logs", "--keep-intermediates",
                            doc.name], cwd=doc.parent, check=True)
            log = doc.with_suffix(".log")
            result = out / f.with_suffix(".pdf")
            result.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(log, result.with_suffix(".log"))
            messages = [line for line in log.read_text(encoding="utf-8",errors="replace").splitlines()
                        if FATAL.search(line)]
            if messages:
                raise SystemExit("\n".join(messages))
            shutil.copyfile(doc.with_suffix(".pdf"), result)
            print(hashlib.sha256(result.read_bytes()).hexdigest(), str(result), flush=True)

if __name__ == "__main__":
    main()

