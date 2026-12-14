"""Review of A/budget.py via an alternative RUP checker. Use python -B."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "A"))
import budget as A

def replay(db, path, n):
    known = dict(enumerate(db, 1))
    last = count = 0
    with path.open("rb") as proof:
        for ln in proof:
            f = ln.split()
            if f[1] == b'd':
                continue
            ident, *xs = map(int, f)
            assert ident > last and ident not in known
            last = ident
            assert xs.pop() == 0
            sep = xs.index(0)
            clause, hints = xs[:sep], xs[sep+1:]
            assert all(1 <= abs(i) <= n for i in clause)
            truth = {-x for x in clause}
            for hint in hints:
                seen = known[hint]
                assert all(x not in truth for x in seen)
                rest = {x for x in seen if -x not in truth}
                if not rest:
                    break
                assert len(rest) == 1
                truth.update(rest)
            else:
                raise AssertionError("RUP conflict not verified")
            known[ident] = clause
            count += 1
            if not clause:
                return count
    raise AssertionError("Empty clause missing")

def one(c):
    b = c // (6 if c < 68 else 5 if c < 114 else 4)
    n, rows = A.cnf(c, b)
    dimacs = f"p cnf {n} {len(rows)}\n" + "".join(" ".join(map(str,row)) + " 0\n" for row in rows)
    with TemporaryDirectory(dir=ROOT) as tmp:
        proof = Path(tmp) / "proof"
        run([A.EXE,'--lrat','--no-binary','-q','-c','200000','-',str(proof)],input=dimacs.encode(),capture_output=True)
        cnt = replay(rows, proof, n)
    return len(rows),cnt

if __name__ == "__main__":
    assert __debug__
    if not __debug__:
        raise RuntimeError("asserts are needed")
    todo = range(35,170,2)
    total = [0,0]
    for c in todo:
        counts = one(c)
        for i,x in enumerate(counts): total[i] += x
        if c%10 == 9: print(c,*total,flush=True)
    print("PASS",len(todo),*total)
