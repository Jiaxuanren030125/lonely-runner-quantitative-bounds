"""Confirm compact 8x and 4x ray certificates with exact finite RUP verification."""
from itertools import combinations
from pathlib import Path
import subprocess
import tempfile
from budget import EXE, check_rup

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("assertions are required")


def table():
    for line in (ROOT/'rays.txt').read_text('ascii').splitlines():
        if not line.strip():
            continue
        T,a,s,r,*J = map(int,line.split())
        assert a in (4,8) and r in (-1,0,1,2) and 1<=s<=a<T
        assert J == sorted(set(J)) and 1<=min(J)<=max(J)<=T//2
        yield T,a,s,r,tuple(J)


def basis(T,a,s,r,J):
    # 1..2T and 2T+1..4T represent A(jx), A(P-jx).
    B = lambda i: 2*T+i
    n = 4*T
    clauses = [(B(a),)]
    for i in range(1,s):
        clauses.append((-B(i),))
    primes = [q for q in range(2,T+1) if all(q % d for d in range(2,q))]
    tags = {}
    for q in primes:
        if q > 31 or (q==3 and r>=0):
            continue
        for m in range(1,q):
            n += 1
            tags[q,m] = n
        for u,v in combinations(range(1,q),2):
            clauses.append((-tags[q,u],-tags[q,v]))
    for j in range(1,T+1):
        if 2*j<=T:
            clauses.append((j,2*j))
        if j in J:
            clauses.append((-j,-2*j,-B(2*j)))
            clauses.append((-B(j),-2*j,-B(2*j)))
        if j>=s:
            clauses.append((j,B(j),B(2*j)))
        for i in range(s,(2*T-j)//2+1):
            extra = []
            for q in primes:
                if j % q or i % q == 0:
                    continue
                if q==3 and r>=0:
                    if r == i % q:
                        break
                elif q > 31:
                    break
                else:
                    extra.append(tags[q,i%q])
            else:
                terms = [j,B(i),B(i+j)]
                if i>j:
                    terms.append(B(i-j))
                clauses.append(tuple(terms+extra))
    assert all(1<=abs(x)<=n for row in clauses for x in row)
    return n,clauses


def prove(T,a,s,r,J):
    n,rows = basis(T,a,s,r,J)
    source = ('p cnf %d %d\n'%(n,len(rows)) +
              ''.join(' '.join(map(str,row))+' 0\n' for row in rows)).encode('ascii')
    with tempfile.TemporaryDirectory(prefix='rays-',dir=ROOT) as directory:
        path = Path(directory)/'proof.lrat'
        proc = subprocess.run([EXE,'--lrat','--no-binary','-q','-c','100000','-',str(path)],
                              input=source,capture_output=True)
        assert proc.returncode==20
        count = check_rup(rows,path)
    print("RUP",T,a,s,r,len(J),n,len(rows),count,flush=True)
    return len(rows),count


if __name__ == '__main__':
    jobs = tuple(table())
    assert len(jobs)==16
    rows = tuple(prove(*v) for v in jobs)
    print("PASS",len(rows),sum(x for x,y in rows),sum(y for x,y in rows))

