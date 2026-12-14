"""Second arithmetic implementation of the 915 weighted deletion checks.

Stand-alone postprocessor. Its inputs include the proven prefix reductions,
the root tables with their own SAT/RUP checks and the tighter folded bounds.
No imports from the research project or numerical libraries.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import gzip
import hashlib
import json
import math
from pathlib import Path

if not __debug__:raise RuntimeError("assertions are required")
A=Path(__file__).resolve().parent
D=A.parent/'D'

def numbers(path):
    return [tuple(map(int,row.split())) for row in path.read_text('ascii').splitlines() if row.strip()]

rays=numbers(A/'rays.txt')+numbers(D/'roots.txt')
assert len(rays)==38

@lru_cache(None)
def prime(p):
    return p>1 and all(p%d for d in range(2,math.isqrt(p)+1))

def upper(C0,valid,c):
    # DP on each doubling orbit, including unavailable elements.
    subtotal=-1
    for t in range(1,c,2):
        yes=no=0
        x=2*t
        while x<c:
            newno=max(yes,no)
            yes=(no+1) if x in valid or x>=C0 else -1
            no=newno
            x*=2
        subtotal+=max(yes,no)
    if c<=169:
        subtotal=min(subtotal,c//(6 if c<=67 else 5 if c<=113 else 4))
    return subtotal

def parse_state(path):
    state={}
    for N,*line in numbers(path):
        C=tuple(line[:4])
        assert N not in state and len(set(C))==4
        assert list(C)==sorted(C) and C[0]>=35 and 4*C[-1]<=N
        assert all(prime(2*N+c) for c in C)
        E=line[4:]
        assert E==sorted(set(E)) and E
        assert all(1<x<C[0] and x%2==0 for x in E)
        state[N]=C,set(E)
    return state

def stage(source,output,folder,fees=None):
    current=parse_state(source)
    expected={} if output is None else parse_state(output)
    extra={} if fees is None else {n:tuple(t) for n,*t in numbers(fees)}
    if fees is not None:
        assert set(extra)==set(current)
    seen=Counter()
    tight=(Fraction(1),)
    root_use=Counter()
    digest=hashlib.sha256()
    for N,(C,E) in current.items():
        data=(A/folder/(str(N)+'.json.gz')).read_bytes()
        digest.update(data)
        proof=json.loads(gzip.decompress(data))
        assert proof['n']==N and proof['base']==C[0]
        for d,W,loads in proof['rules']:
            assert type(d)==int and d in E
            demand=Counter()
            units=0
            for u,w in W:
                assert all(type(z)==int for z in (u,w))
                assert w>0 and math.gcd(d,u)==1 and 3*N<2*u<=4*N
                for t in range(u-d,u+d+1,d):
                    if 1<=t<=2*N:demand[t]+=w
                units+=w
            pay=Counter()
            level=[Counter() for c in C]
            for c,j,x,z in loads:
                assert all(type(q)==int for q in (c,j,x,z))
                assert c in C and 0<=j<len(rays) and z>0
                T,a,s,r,*J=rays[j]
                P=2*N+c
                assert x>=1 and x<=(N-c)//T and (c+x-1)//x==s
                if r!=-1:
                    assert r in range(3)
                    expect=0 if x%3==0 else (P*pow(x,-1,3))%3
                    assert r==expect
                v=P-a*x
                assert 1<=v<=2*N
                pay[v]+=z
                # Add z for each possible witness, identified by (P,y).
                for k in J:
                    assert 1<=k*x<P//2
                    level[C.index(c)][k*x]+=z
                root_use[j]+=1
            assert all(demand[t]<=pay[t] for t in demand)
            limit=[upper(C[0],E,c) for c in C]
            if fees is not None:
                assert len(extra[N])==4 and min(extra[N])>=0
                limit=[min(a,b) for a,b in zip(limit,extra[N])]
            assert min(limit)>=0
            outlay=sum(b*max(v.values(),default=0) for b,v in zip(limit,level))
            assert units>outlay
            tight=min(tight,(Fraction(units-outlay,units),N,d,units,outlay))
            seen.update({'e':1,'tests':len(W),'rules':len(loads)})
            E.remove(d)
    assert {n:t for n,t in current.items() if t[1]}==expected
    print(folder,'N',len(current),'counts',dict(seen),'tightest',tight,
          'rows used',len(root_use),'SHA256',digest.hexdigest())
    return seen

if __name__=='__main__':
    a=stage(D/'left-2.txt',A/'left-3.txt','pack')
    b=stage(A/'left-3.txt',None,'after',D/'fees.txt')
    assert (a+b)==Counter(e=915,tests=113806,rules=315063)
    print('PASS',dict(a+b))

