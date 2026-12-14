"""Second range reduction. Reads D/left-1.txt, A/rays.txt and D/roots.txt.

All conflict checks use integer masks. The returned e list need only be
a superset of the actual missing even numbers below the first offset.
"""
from collections import Counter, defaultdict
from math import gcd
from decrease import ROOT,bound,cap,lines
from roots import rays,table

if not __debug__:
    raise RuntimeError("assertions required")
RT = tuple(rays.table()) + tuple(table())
SETS = ((0,), (0,1), (0,2), (1,2), (0,1,2), (0,3), (1,3), (2,3),
        (0,1,3), (0,2,3), (1,2,3), (0,1,2,3))

def all_options(N,c,k):
    # v = 2N-1-2R. Each assignment is a list of labels (k,y) = kN+y.
    p = 2*N+c
    result = defaultdict(list)
    for T,a,s,t,J in RT:
        lo = (c+s-1)//s
        hi = (N-c)//T
        if s>1:
            hi = min(hi,(c-1)//(s-1))
        for x in range(lo,hi+1):
            if t>=0 and (p-t*x if t else x)%3:
                continue
            R = (a*x-c-1)//2
            if 4*R+2>=N:
                continue
            assert R>=0 and p-a*x==2*N-1-2*R and T*x<=N-c
            assert (c+x-1)//x==s and max(J)*x<N
            result[R].append(tuple(N*k+j*x for j in J))
    return result

def options(N,c,k):
    result = all_options(N,c,k)
    frequency = Counter(y for w in result.values() for z in w for y in z)
    return {R:min((sum(frequency[y]-1 for y in z),k,z) for z in w)
            for R,w in result.items()}

def masks(lists,S):
    f = {}
    for k in S:
        for R,entry in lists[k].items():
            if R not in f or entry<f[R]:
                f[R] = entry
    W = defaultdict(int)
    allr = 0
    for R,(_,k,z) in f.items():
        allr |= 1<<R
        for y in z:
            W[y] |= 1<<R
    G = [0]*allr.bit_length()
    for R,(_,k,z) in f.items():
        for y in z:
            G[R] |= W[y]
    return G,allr

def reject(N,e,K,S,pair):
    G,allr = pair
    b = e//2
    pool = allr & (allr<<b) & (allr>>b)
    target = sum(K[k] for k in S)
    if pool.bit_count()<=target:
        return False
    pool0 = pool
    choices = []
    while pool:
        R = pool.bit_length()-1
        pool ^= 1<<R
        if gcd(2*N-1-2*R,e)>1:
            continue
        M = G[R] | G[R-b] | G[R+b]
        M = M | (M<<b) | (M>>b)
        choices.append(((M&pool0).bit_count(),R,M))
    if len(choices)<=target:
        return False
    pool = pool0
    count = 0
    for _,R,M in sorted(choices):
        if pool & (1<<R):
            count += 1
            if count>target:
                return True
            pool &= ~M
    return False

def eliminate(N,C):
    U = list(range(2,C[0],2))
    beyond = list(range(C[0]+1,C[-1],2))
    lists = [options(N,c,k) for k,c in enumerate(C)]
    for S in SETS:
        K = [min(bound(c,U+beyond),cap(c)) for c in C]
        assert min(K)>=0
        pair = masks(lists,S)
        U = [e for e in U if not reject(N,e,K,S,pair)]
        if not U:
            break
    return U

def inputs(name):
    for row in (ROOT/name).read_text('ascii').splitlines():
        N,*C = map(int,row.split())
        yield N,C[:4],C[4:]

def second():
    remaining = []
    for N,C,_ in inputs('left-1.txt'):
        U = eliminate(N,C)
        if U:
            remaining.append((N,C+U))
    print('left',len(remaining),'last',remaining[-1],
          'even candidates',sum(len(z)-4 for _,z in remaining))
    return remaining

if __name__=='__main__':
    leftovers = second()
    assert len(leftovers)==62 and leftovers[-1][0]==26198
    assert lines(leftovers)==(ROOT/'left-2.txt').read_text('ascii')
    print('PASS')
