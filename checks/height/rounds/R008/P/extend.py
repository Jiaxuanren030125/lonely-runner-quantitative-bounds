"""Extend the height test to 2*N+floor(N/20000), 20000<=N<=299999.
No data files other than the certified root tables. Run with assertions.
Optional arguments LO HI allow independent sharding.
"""
from pathlib import Path
from collections import Counter, defaultdict
import sys
if not __debug__:
    raise RuntimeError("assertions required")
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'D'))
import decrease as d
import decrease2 as e

def choices(N,c,k):
    # Upper bound on s>1 enforces (s-1)*x < c-floor(N/20000).
    p = 2*N+c
    result = defaultdict(list)
    for T,a,s,r,J in e.RT:
        lo = (c+s-1)//s
        hi = (N-c)//T
        if s>1:
            hi = min(hi,(c-1-N//20000)//(s-1))
        for x in range(lo,hi+1):
            if r>=0 and (p-r*x if r else x)%3:
                continue
            R = (a*x-c-1)//2
            if 4*R+2>=N:
                continue
            assert R>=0 and p-a*x==2*N-1-2*R and T*x<=N-c
            assert (s-1)*x<c-N//20000 and s*x>=c and max(J)*x<N
            result[R].append(tuple(N*k+j*x for j in J))
    frequency = Counter(y for w in result.values() for z in w for y in z)
    return {R:min((sum(frequency[y]-1 for y in z),k,z) for z in w)
            for R,w in result.items()}

def caps(N,C):
    return [c//(6 if c<=67 else 5 if c<=113 else 4)
            if N//20000<=4 and c<=169 else c//2 for c in C]

def stages(N,C,G):
    K0=caps(N,C)
    U=list(range(2,C[0],2))
    for refine in (False,True):
        limit=C[2] if refine else C[0]
        if refine:
            U+=list(range(C[0]+1,limit,2))
        beyond=list(range(limit+1,C[-1],2))
        while U:
            K=[min(d.bound(c,U+beyond),b) for c,b in zip(C,K0)]
            if min(K)<0:
                return 1,[]
            T=[a for a in U if not d.reject(N,C,a,K,G,refine)]
            if not T or T[0]>=C[0]:
                return 1,[]
            if len(T)==len(U):
                break
            U=T
    # All multiples allowed by A/rays-extra, retaining the first reduction.
    lists=[choices(N,c,k) for k,c in enumerate(C)]
    masks=[(S,e.masks(lists,S)) for S in e.SETS]
    while True:
        previous=len(U)
        for S,pair in masks:
            K=[min(d.bound(c,U+beyond),b) for c,b in zip(C,K0)]
            if min(K)<0:
                return 2,[]
            U=[a for a in U if not e.reject(N,a,K,S,pair)]
            if not U or U[0]>=C[0]:
                return 2,[]
        if previous==len(U):
            return 3,U

def scan(lo=20000,hi=299999):
    assert 20000<=lo<=hi<300000
    G=d.graph()
    s=d.sieve(2*hi+8192)
    stats=Counter()
    for N in range(lo,hi+1):
        u=2*N+N//20000
        if any(s[u+1:2*N+30]):
            stats[0]+=1
            continue
        C=[]
        for a in (1,3,5,7):
            p=u+1+(a-u-1)%8
            while not s[p]:
                p+=8
            assert p>u and p%8==a and p-2*N<=N//8
            C.append(p-2*N)
        C.sort()
        assert C[0]>=31 and all(c%2 for c in C)
        j,E=stages(N,C,G)
        stats[j]+=1
        if E:
            print("OPEN",N,C,E,flush=True)
    print("scan",lo,hi,dict(stats),flush=True)
    assert sum(stats.values())==hi-lo+1 and not stats[3]
    print("PASS")
if __name__=='__main__':
    scan(*map(int,sys.argv[1:]))
