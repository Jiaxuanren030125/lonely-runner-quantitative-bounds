"""Exact verifier for the finite packing argument, without a numerical solver."""
from collections import Counter, defaultdict
from math import gcd,isqrt
from pathlib import Path
import json,gzip,sys
from budget import budget
from rays import table

ROOT=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('assertions are required')

def read_table():
    jobs = list(table())
    for row in (ROOT.parent/'D/roots.txt').read_text('ascii').splitlines():
        if row.strip():
            T,a,s,r,*J=map(int,row.split())
            jobs.append((T,a,s,r,tuple(J)))
    return jobs

JOBS = read_table()

def prime(p):
    return p>=2 and all(p%q for q in range(2,isqrt(p)+1))

def capacity(c,U,base):
    assert 35<=base<=c and base%2 and c%2
    selected=set()
    for i in range(2,c,2):
        if (i>=base or i in U) and (i%4 or i//2 not in selected):
            selected.add(i)
    return min(len(selected)-1,budget(c) if c<=169 else c//2)

def hit(n,c,j,x):
    T,a,s,r,J=JOBS[j]
    p=2*n+c
    assert x>0 and T*x<=n-c and (s-1)*x<c<=s*x
    assert r==-1 or (r==0 and x%3==0) or (r in (1,2) and (p-r*x)%3==0)
    return p-a*x,[b*x for b in J]

def assert_cert(n,base,U,cert,extra=None):
    d,tests,rules=cert
    assert d in U and d%2==0 and 2<=d<base
    demand=Counter()
    charge=defaultdict(Counter)
    score=0
    for u,w in tests:
        assert all(type(z) is int for z in (u,w))
        assert w>0 and 3*n<2*u<=4*n and gcd(u,d)==1
        for v in (u-d,u,u+d):
            if v<=2*n:
                demand[v]+=w
        score+=w
    for c,j,x,w in rules:
        assert all(type(z) is int for z in (c,j,x,w))
        assert base<=c<=n//4 and prime(2*n+c)
        assert 0<=j<len(JOBS) and w>0
        v,H=hit(n,c,j,x)
        demand[v]-=w
        for t in H:
            charge[c][t]+=w
    assert max(demand.values(),default=0)<=0
    K={c:capacity(c,U,base) for c in charge}
    if extra is not None:
        for c,limit in extra.items():
            if c in K:K[c]=min(K[c],limit)
    cost=sum(max(rows.values())*K[c] for c,rows in charge.items())
    assert score>cost
    return d,score-cost

def inputs(name='left-2.txt'):
    D={}
    for line in (ROOT.parent/'D'/name).read_text('ascii').splitlines():
        if not line.strip():continue
        n,a,b,c,d,*U=map(int,line.split())
        assert n not in D and U==sorted(set(U))
        assert all(2<=e<a and e%2==0 for e in U)
        assert prime(2*n+a) and 35<=a<=n//4
        D[n]=(a,b,c,d),set(U)
    return D

def verify_file(n,C,U,path,extra=None):
    data=json.loads(gzip.decompress(Path(path).read_bytes()))
    assert n==data['n'] and C[0]==data['base']
    count=Counter()
    for cert in data['rules']:
        d,gap=assert_cert(n,C[0],U,cert,extra)
        U.remove(d)
        count.update({'e':1,'tests':len(cert[1]),'rules':len(cert[2])})
    return count

def verify(prefix='pack',generate=False):
    remaining={}
    total=Counter()
    jobs=inputs()
    for n,(C,U) in sorted(jobs.items()):
        path=ROOT/prefix/('%d.json.gz'%n)
        cnt=verify_file(n,C,U,path)
        total.update(cnt)
        if U:remaining[n]=[*C,*sorted(U)]
    rows=''.join(' '.join(map(str,[n,*vs]))+'\n' for n,vs in remaining.items())
    print('N',len(jobs),'totals',dict(total),'left',len(remaining),
          'even',sum(len(v)-4 for v in remaining.values()),flush=True)
    if generate:
        (ROOT/'left-3.txt').write_text(rows,encoding='ascii')
    assert rows==(ROOT/'left-3.txt').read_text('ascii')
    print('PASS')

if __name__=='__main__':
    verify()

