"""First range reduction for U <= 2N, 7842 <= N < 300000.

The root table J is certified by P/ray.py. See the height article for the budgets.
Use Python 3.10+, standard library, assertions enabled. No input list.
"""
from collections import defaultdict, Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("assertions required")
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/'P'))
from ray import J
from ray_finite import sieve

XMAX = 2500

def graph():
    rows = defaultdict(int)
    for x in range(1,XMAX+1):
        for j in J:
            rows[j*x] |= 1<<x
    G = [0]*(XMAX+1)
    for x in range(1,XMAX+1):
        for j in J:
            G[x] |= rows[j*x]
    return G

@lru_cache(None)
def digits(e,r):
    return sum(1<<z for z in range(XMAX+1) if gcd(r-8*z,e)==1)

def reject(N,C,e,K,G,refine):
    # u = 2N-r-8z. Candidate v = u-t for t in 0,e,-e.
    roles = []
    for r in (1,3,5,7):
        T = []
        lo,hi = 0,(N-C[0])//120
        for t in (0,e,-e):
            k = next(k for k,c in enumerate(C) if (r+t+c)%8==0)
            c = C[k]
            d = (r+t+c)//8
            # v = (2N+c)-8(z+d) and c <= z+d <= (N-c)/120.
            lo = max(lo,c-d)
            hi = min(hi,(N-c)//120-d)
            T.append((k,d))
        if lo>hi:
            continue
        assert 2*(2*N-r-8*hi)>3*N and hi<=XMAX
        assert all(1<=lo+d<=hi+d<=XMAX for k,d in T)
        target = sum(K[k] for k in set(k for k,d in T))
        pool = digits(e,(2*N-r)%e)&((1<<(hi+1))-(1<<lo))
        if pool.bit_count()>target:
            roles.append((Fraction(target,pool.bit_count()),pool,target,T))

    for _,orig,target,T in sorted(roles):
        # z and z' conflict if G[z+d] contains z'+q in the same class.
        steps = [(d,q) for k,d in T for i,q in T if k==i and K[k]]
        pool = orig
        count = 0
        while pool:
            z = pool.bit_length()-1
            count += 1
            if count>target:
                return True
            pool ^= 1<<z
            for d,q in steps:
                mask = G[z+d]
                pool &= ~(mask>>q if q>=0 else mask<<(-q))
            if pool.bit_count()+count<=target:
                break
        if not refine or N<20000:
            continue
        # Retry by increasing size of the forbidden neighborhood.
        pool = orig
        scores = []
        while pool:
            z = pool.bit_length()-1
            pool ^= 1<<z
            neighbors = 0
            for d,q in steps:
                mask = G[z+d]
                neighbors |= mask>>q if q>=0 else mask<<(-q)
            scores.append(((neighbors&orig).bit_count(),-z,neighbors))
        count,pool = 0,orig
        for _,neg,neighbors in sorted(scores):
            if pool & (1<<(-neg)):
                count += 1
                if count>target:
                    return True
                pool &= ~neighbors
    return False

def cap(c):
    assert 35<=c and c%2
    return c//(6 if c<=67 else 5 if c<=113 else 4 if c<=169 else 2)

def bound(c,allowed):
    # Select alternating vertices on each chain of consecutive doublings.
    used = set()
    for j in allowed:
        if j>=c:
            break
        if j%4 or j//2 not in used:
            used.add(j)
    return len(used)-1

def eliminate(N,C,G,refine):
    limit = C[2] if refine else C[0]
    U = list(range(2,limit,2))
    beyond = list(range(limit+1,C[-1],2))
    while U:
        K = [min(bound(c,U+beyond),cap(c)) for c in C]
        if min(K)<0:
            return True
        T = [e for e in U if not reject(N,C,e,K,G,refine)]
        if not T or T[0]>=C[0]:
            return True
        if len(T)==len(U):
            return False
        U = T
    return True

def all_n(lo=7842,hi=299999):
    s = sieve(2*hi+8192)
    for N in range(lo,hi+1):
        # The R004 offsets cover every smaller first offset.
        if any(s[2*N+1:2*N+34:2]):
            continue
        C = []
        for j in (1,3,5,7):
            c = j
            while not s[2*N+c]:
                c += 8
            C.append(c)
        C.sort()
        assert 35<=C[0]<=C[-1]<=N//4
        assert sorted(c%8 for c in C)==[1,3,5,7]
        yield N,C

def first():
    G = graph()
    stats = Counter()
    remaining = []
    for N,C in all_n():
        if eliminate(N,C,G,False):
            stats['descending'] += 1
        elif eliminate(N,C,G,True):
            stats['refined'] += 1
        else:
            remaining.append((N,C))
    print('checked',sum(stats.values())+len(remaining),'counts',dict(stats),
          'left',len(remaining),'last',remaining[-1],flush=True)
    return remaining

def lines(rows):
    return ''.join(' '.join(map(str,(n,*c)))+'\n' for n,c in rows)

if __name__=='__main__':
    leftovers = first()
    assert len(leftovers)==335 and leftovers[-1][0]==60864
    assert lines(leftovers)==(ROOT/'left-1.txt').read_text('ascii')
    print('PASS')
