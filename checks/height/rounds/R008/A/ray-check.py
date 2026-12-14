"""R008-A independent check of the P/ray arithmetic and proof trace.

This code does not import P/ray.py. It recognizes each input clause from
its literals and recomputes all 509 unit-propagation conflicts while
ignoring every supplied hint. Only standard-library Python is needed.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
P = Path(__file__).resolve().parents[1] / "P"
J = set(range(1,29)) | {30,31,32,34,36,40,42,46,48,50,52,54,60}
primes = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]
guard = [(ell, res) for ell in primes for res in range(1,ell)]
assert len(guard) == 739-256
assert primes == [p for p in range(2,65) if all(p%i for i in range(2,p))]

def classify(xs):
    row = set(xs)
    assert len(row) == len(xs) and all(1 <= abs(t) <= 739 for t in row)
    if row == {136}:
        return "fixed B8"
    if len(xs) == 2 and max(row) < -256:
        pair = [guard[-t-257] for t in row]
        assert pair[0][0] == pair[1][0] and pair[0][1] != pair[1][1]
        return "exclusive guards"
    if len(xs) == 2 and min(row) > 0 and max(row) <= 128:
        a,b = sorted(xs)
        assert b == 2*a <= 120
        return "low"
    if len(xs) == 3 and max(row) < 0:
        for j in J:
            fixed = {-2*j, -128-2*j}
            if row == fixed | {-j}:
                return "repeat A"
            if row == fixed | {-128-j}:
                return "repeat B"
        raise ValueError(xs)
    # The remaining positive clause contains exactly one low literal.
    assert min(xs) > 0
    j, = [t for t in row if t<=128]
    assert 1 <= j <= 64
    high = {t-128 for t in row if 129 <= t <= 256}
    assert len(high) in (2,3)
    i = max(high)-j
    assert i>=1 and i+j <= 120
    assert high == {i+k*j for k in (-1,0,1) if i+k*j > 0}
    expected = {(ell,i%ell) for ell in primes if not j%ell and i%ell}
    assert {guard[t-257] for t in row if t>256} == expected
    return "high"

def conflict(rows, claim):
    # Assign each variable in the claim the truth value that falsifies it.
    val = [0]*740
    for x in claim:
        wanted = -1 if x>0 else 1
        if val[abs(x)] == -wanted:
            return True
        val[abs(x)] = wanted
    while True:
        changed = False
        for clause in rows:
            hole = 0
            for x in clause:
                v = val[abs(x)] * (1 if x>0 else -1)
                if v>0:
                    break
                if not v:
                    if hole:
                        break
                    hole = x
            else:
                if not hole:
                    return True
                val[abs(hole)] = 1 if hole>0 else -1
                changed = True
        if not changed:
            return False

def resolution():
    data = (P/"ray.cnf").read_text("ascii").splitlines()
    assert data.pop(0).split() == ["p","cnf","739","412"]
    rows = []
    kinds = Counter()
    for line in data:
        *row,end = map(int,line.split())
        assert end == 0
        kinds[classify(row)] += 1
        rows.append(tuple(row))
    assert len(rows)==len({frozenset(x) for x in rows})==412
    print("Input clauses", sorted(kinds.items()))
    print("Input literals",sum(map(len,rows)), "variables",len({abs(x) for r in rows for x in r}))
    proofs = (P/"ray.rup").read_text("ascii").splitlines()
    for ln in proofs:
        ident,*tail = map(int,ln.split())
        assert ident==len(rows)+1
        claim = tuple(tail[:tail.index(0)])
        assert all(1<=abs(t)<=739 for t in claim)
        assert len(claim)==len({abs(t) for t in claim})
        assert conflict(rows,claim), ident
        rows.append(claim)
    assert len(proofs)==509 and len(rows)==921 and not rows[-1]
    print("All RUP claims checked without hints",len(proofs),"final clause",len(rows))

def arithmetic():
    h = F(1,4000)
    X = (1-h)/120
    for c,x in product([0,h],[3*X/4,X]):
        p = 2+c
        assert x>2*h
        for j in range(1,61):
            d = j*x
            D = p-d
            assert 2*d<=1-h and 1<D<2 and 4-D>p
            assert D-d>=D-1 and 3-D>=3*d and 3*d<D
        for j in range(1,65):
            for i in range(1,121-j):
                u = p-i*x
                assert 1+c+h+j*x<=u<2 and 2*u-j*x>p
                assert (u+j*x>=p)==(i<=j)
        for j in J:
            assert 0<j*x<p/2
    left,right=2+2*h-8*X,2-h-6*X
    assert F(3,2)<left<right<=2
    assert 2-(right+h)==6*X and 2+h-(left-h)==8*X
    assert right-left-h==2*X-4*h
    # Search group intersections at the possible lower endpoint of an interval.
    overlaps = {j:sum(3*j<4*k for k in J if k<=j) for j in J}
    assert max(overlaps.values())==7
    print("Max multiplicity at",sorted(j for j in J if overlaps[j]==7))
    err0 = F(45*20*11*20,10*10**8)
    assert err0<F(1,1000) and F(8,3)**19>10**8
    qsum = sum(F(1,p*(p-1)) for p in primes if 7<=p<23)+F(1,22)
    assert qsum<F(19,200)
    # Recount the 15 residue classes, without a precomputed weight table.
    weights = [F(3,2)**(not a%3)*F(5,4)**(not a%5) for a in range(15)]
    eta = F(51,500)
    def weighted(t):
        return sum(t if t<=w else min(t,eta*w*t/(t-w)) for w in weights)/15
    peaks = [(1+eta)*w for w in sorted(set(weights))]
    print("Weighted peaks",list(map(weighted,peaks)))
    ratio = F(2,3)*F(1001,1000)*max(map(weighted,peaks))
    assert ratio<F(37,50)
    margin = (right-left-h)-3*4*max(overlaps.values())*h*F(37,50)
    assert margin==F(49,400000)
    print("Ratio upper bound",ratio,"margin",margin)
    assert F(5,2)**38>4000*10**8
    for threshold,d in [(38,0),(63,F(1,10000)),(187,F(1,5000))]:
        # Coefficients of N in the guaranteed theta differences.
        result = (h-d)/4-F(584,10**6)*(4+h+d)/threshold
        assert result>0
        print("theta difference lower coefficient",threshold,result)
    print("PASS")

if __name__=="__main__":
    resolution()
    arithmetic()
