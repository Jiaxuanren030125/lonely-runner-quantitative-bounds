"""Prime folding for height at most 2*N+4. All cardinality and RUP checks are standard-library code.

python -B -u rounds/R008/A/budget4.py 31 67
CaDiCaL is a hint source only. Set CADICAL to point to a compatible version.
"""
from itertools import combinations
from math import isqrt
from pathlib import Path
import os
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("assertions are required")
ROOT = Path(__file__).resolve().parent
DEFAULT = Path.home()/'.elan/toolchains/leanprover--lean4---v4.32.0/bin/cadical.exe'
EXE = os.environ.get('CADICAL', str(DEFAULT) if DEFAULT.is_file() else 'cadical')


def budget(c):
    assert 31 <= c <= 169 and c % 2
    return c // (6 if c <= 67 else 5 if c <= 113 else 4)


def cnf(c, bound, L=17, order=3):
    assert c >= 5 and c % 2 and 2 <= L <= c
    n = 0
    rows = []

    def new():
        nonlocal n
        n += 1
        return n

    def add(*row):
        assert row and all(1 <= abs(x) <= n for x in row)
        rows.append(tuple(dict.fromkeys(row)))

    X = {i: new() for i in range(1, c)}
    Y = {i: new() for i in range(1, c, 2)}
    primes = [p for p in range(2,c+1) if all(p % i for i in range(2,isqrt(p)+1))]
    C = {}
    for p in primes:
        if p > L:
            break
        if p == 2:
            C[2,1] = new()
            C[2,3] = -C[2,1]
        else:
            vs = [new() for j in range(1,p)]
            for j,v in enumerate(vs,1):
                C[p,j] = v
            for a,b in combinations(vs,2):
                add(-a,-b)

    def guard(d,i,central):
        # Excluded when gcd(d,(P-i)/2)>1, or gcd(d,P-i)>1 on the top.
        assert 1 <= d < c
        assert i % 2 == int(central)
        ts = []
        for p in primes:
            if d % p:
                continue
            if p == 2:
                if central:
                    ts.append(C[2,i%4])
            elif i % p:
                if p > L:
                    return None
                ts.append(C[p,i%p])
        return ts

    # Fees for groups containing no exceptional index.
    fees = []
    for i in range(1,c,2):
        z = new()
        fees.append(z)
        add(-X[i],-Y[i])
        add(z,X[i],Y[i])
    odd = len(fees)
    even = set(range(2,c,2))
    while even:
        i = min(even)
        z = new()
        fees.append(z)
        group = [j for j in (i,2*i) if j in even]
        add(z,*(X[j] for j in group))
        even.difference_update(group)
    g = len(fees)-odd
    for i in range(1,(c+1)//2):
        add(-X[i],-X[2*i])

    # Top pair at d=i. The extra possible point P-i is absent by X_i.
    for i in range(2,c,2):
        if c < 2*i and 3*i < 2*c:
            add(-X[i],-X[3*i//2])

    # Missing central pair. Require D>2N+4. Even if 2u is a possible
    # speed, it is absent by Y when j>0, outside the table when j<0. Signed indices represent both members of Y.
    seen = set()
    for i in range(2-c,c,2):
        for j in range(i+2,c,2):
            if i == -j or i+j >= 2*c-8:
                continue
            d = (j-i)//2
            ts = guard(d,i,True)
            if ts is None:
                continue
            row = tuple(sorted(set([-X[d],-Y[abs(i)],-Y[abs(j)]] + ts)))
            if row not in seen:
                add(*row)
                seen.add(row)

    # Missing top pair. Require P-2i+d>2N+4.
    for d in range(2,c,2):
        for i in range((c+1)//2,(c+d-3)//2):
            j = i+d//2
            if j >= c:
                continue
            ts = guard(d,2*i,False)
            if ts is not None:
                add(-X[d],-X[i],-X[j],*ts)

    threshold = g-bound-1
    assert threshold > 0
    if order == 3:
        fees = fees[:odd][::-1] + fees[odd:][::-1]
    elif order == 2:
        fees.reverse()
    elif order == 1:
        fees = fees[odd:] + fees[:odd]
    else:
        assert order == 0
    prev = []
    for x in fees:
        now = [new() for j in range(min(len(prev)+1,threshold))]
        add(-x,now[0])
        for j,y in enumerate(prev):
            add(-y,now[j])
            if j+1 < threshold:
                add(-x,-y,now[j+1])
        prev = now
    add(-prev[-1])
    return n,rows


def check_rup(rows, path):
    proof = [None]+rows
    added = 0
    with path.open('rb') as stream:
        for raw in stream:
            fields = raw.split()
            if fields[1] == b'd':
                continue
            index,*line = map(int,fields)
            assert index >= len(proof) and line.pop() == 0
            end = line.index(0)
            new = tuple(line[:end])
            false = set(new)
            for h in line[end+1:]:
                assert 1 <= h < len(proof) and proof[h] is not None
                unit = 0
                for x in proof[h]:
                    if x not in false:
                        assert not unit or unit == x
                        unit = x
                if not unit:
                    break
                false.add(-unit)
            else:
                raise AssertionError("no conflict")
            added += 1
            if not new:
                return added
            proof.extend([None]*(index-len(proof)))
            proof.append(new)
    raise AssertionError("no empty clause")


def run(c,bound,L=17,order=3,cap=200000):
    n,rows = cnf(c,bound,L,order)
    source = ('p cnf %d %d\n'%(n,len(rows)) +
              ''.join(' '.join(map(str,r))+' 0\n' for r in rows)).encode('ascii')
    with tempfile.TemporaryDirectory(prefix='budget4-',dir=ROOT) as directory:
        path = Path(directory)/'proof.lrat'
        proc = subprocess.run([EXE,'--lrat','--no-binary','-q','-c',str(cap),'-',str(path)],
                              input=source,capture_output=True)
        if proc.returncode != 20:
            print("retry",c,bound,L,order,proc.returncode,flush=True)
            assert proc.returncode in (0,10)
            return None
        count = check_rup(rows,path)
    print("RUP",c,bound,L,order,n,len(rows),count,flush=True)
    return len(rows),count


def batch(lo=31,hi=169):
    assert lo%2 and hi%2 and 31<=lo<=hi<=169
    total = [0,0]
    misses = []
    for c in range(lo,hi+1,2):
        bound = budget(c)
        res = run(c,bound)
        if not res:
            misses.append(c)
            continue
        total[0] += res[0]
        total[1] += res[1]
    print('PASS' if not misses else 'partial',lo,hi,*total,misses,flush=True)
    assert not misses


if __name__ == '__main__':
    batch(*map(int,sys.argv[1:]))
