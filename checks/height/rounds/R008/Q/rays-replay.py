"""Review of A's and D's finite fixed-ray certificates. Use python -B."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import runpy
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "D"))
replay = runpy.run_path(str(ROOT / "budget-replay.py"))["replay"]
import roots
import rays

def verify(job):
    T,a,s,r,J=job
    assert 1<=s<=a<T and max(J)*2 <= T and T<1000
    n, rows = rays.basis(*job)
    dimacs = f"p cnf {n} {len(rows)}\n" + "".join(" ".join(map(str,row)) + " 0\n" for row in rows)
    with TemporaryDirectory(dir=ROOT) as tmp:
        proof = Path(tmp) / "proof"
        run([rays.EXE,'--lrat','--no-binary','-q','-c','100000','-',str(proof)],input=dimacs.encode(),capture_output=True)
        cnt = replay(rows, proof, n)
    return len(rows),cnt

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for name,reader in [('A',rays.table),('D',roots.table)]:
        results=[verify(job) for job in reader()]
        print(name,"PASS",len(results),*map(sum,zip(*results)))
