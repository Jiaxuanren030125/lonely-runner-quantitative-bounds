"""Reuse D/feeproof.py CNF; re-check new clauses with Q's direct unit checker."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import runpy
import sys

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/"D"))
replay=runpy.run_path(str(ROOT/"budget-replay.py"))["replay"]
import feeproof as F

def verify(N,C,U,c,b):
    n,rows=F.clauses(N,C,U,c,b)
    dimacs = f"p cnf {n} {len(rows)}\n" + "".join(" ".join(map(str,row)) + " 0\n" for row in rows)
    with TemporaryDirectory(dir=ROOT) as tmp:
        proof=Path(tmp)/"proof"
        run([F.EXE,'--lrat','--no-binary','-q','-c','12000','-',str(proof)],input=dimacs.encode(),capture_output=True)
        cnt=replay(rows,proof,n)
    print(N,c,b,len(rows),cnt,flush=True)
    return len(rows),cnt

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    results=[]
    data=(F.ROOT/"fees.txt").read_text('ascii').splitlines()
    jobs=list(F.inputs())
    assert len(data)==len(jobs)==12
    for row,(N,C,U) in zip(data,jobs):
        n,*K=map(int,row.split())
        assert N==n and len(K)==4
        for c,b in zip(C,K):
            if c>169 or b<F.budget(c):
                results.append(verify(N,C,U,c,b))
    print("PASS",len(results),*map(sum,zip(*results)))
