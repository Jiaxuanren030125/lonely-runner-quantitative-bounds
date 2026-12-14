"""Check both batches of A's integer packing certificates. No imports from R008."""
import json, gzip, math
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
def lines(file):
    for line in (ROOT/file).read_text('ascii').splitlines():
        if line.strip(): yield list(map(int,line.split()))

def candidate(file):
    rows={}
    for n,*xs in lines(file):
        assert n not in rows and 4<len(xs)
        assert xs[4:]==sorted(set(xs[4:]))
        assert all(2<=d<xs[0] and d%2==0 for d in xs[4:])
        rows[n]=(xs[:4], set(xs[4:]))
    return rows

rays=list(lines('A/rays.txt'))+list(lines('D/roots.txt'))
assert len(rays)==38

def bound(c,b,U,extra):
    assert c%2 and 35<=b<=c
    # Direct dynamic program on consecutive 2-adic levels, using every odd part.
    total=0
    for start in range(2,c,4):
        j=start
        z,o=0,0
        while j<c:
            z,o=max(z,o),z+int(j>=b or j in U)
            j*=2
        total+=max(z,o)
    b0=c//(6 if c<=67 else 5 if c<=113 else 4 if c<=169 else 2)
    return min(b0,total-1,extra.get(c,c))

def verify(stage,source,fees=None):
    final={}
    stats=[0,0,0]
    minslack=None
    for N,(C,U) in source.items():
        b=C[0]
        extra={} if fees is None else dict(zip(C,fees[N],strict=True))
        data=json.loads(gzip.decompress((ROOT/f'A/{stage}/{N}.json.gz').read_bytes()))
        assert data['n']==N and data['base']==b
        for d,T,R in data['rules']:
            assert type(d) is int and d in U and 4*d<N
            need=defaultdict(int)
            caps=defaultdict(lambda:defaultdict(int))
            score=0
            for u,w in T:
                assert type(u) is type(w) is int and w>0 and 3*N<2*u<=4*N and math.gcd(d,u)==1
                score+=w
                for v in [u,u+d,u-d]:
                    if v<=2*N: need[v]+=w
            for c,num,x,w in R:
                assert all(type(z) is int for z in [c,num,x,w])
                assert 0<=num<len(rays) and w>0 and b<=c<=N//4
                p=2*N+c
                assert all(p%z for z in range(2,math.isqrt(p)+1))
                t,a,s,r,*J=rays[num]
                assert x>=1 and t*x+c<=N and (c-1)//x+1==s
                assert r==-1 or r==0 and x%3==0 or r in (1,2) and (p-r*x)%3==0
                need[p-a*x]-=w
                for j in J: caps[c][j*x]+=w
            assert all(v<=0 for v in need.values())
            cost=sum(bound(c,b,U,extra)*max(ys.values()) for c,ys in caps.items())
            gap=score-cost
            assert gap>=1
            minslack=gap if minslack is None else min(gap,minslack)
            U.remove(d)
            stats=[stats[0]+1,stats[1]+len(T),stats[2]+len(R)]
        if U: final[N]=(C,U)
    print(stage,len(source),stats,"minimum integer slack",minslack,"remaining",len(final),sum(len(u) for c,u in final.values()))
    return final

if __name__=="__main__":
    if not __debug__: raise RuntimeError("assertions required")
    left=verify('pack',candidate('D/left-2.txt'))
    assert left==candidate('A/left-3.txt')
    fees={n:k for n,*k in lines('D/fees.txt')}
    assert set(fees)==set(left)
    assert not verify('after',left,fees)
    print("PASS")
