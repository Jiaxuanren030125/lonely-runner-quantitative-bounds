"""Prime and overlap proof of the height window for 300000 <= N <= 20000000.
Python standard library only. Integer primality sieve. No randomness or floats.
"""
from bisect import bisect_right,insort
from fractions import Fraction
from functools import lru_cache
from math import isqrt
from collections import Counter
from ray import J
if not __debug__:
    raise RuntimeError("assertions required")
LIMIT=3001
DEN=20000

def sieve(n):
    s=bytearray(b'\1')*(n+1)
    s[:2]=b'\0\0'
    for i in range(2,isqrt(n)+1):
        if s[i]:
            s[i*i::i]=bytearray((n-i*i)//i+1)
    return s

def profiles():
    # C is odd. Compress an even missing b to b or b/2 of odd 2-valuation.
    phi=list(range(LIMIT+1))
    for p in range(2,LIMIT+1):
        if phi[p]==p:
            for i in range(p,LIMIT+1,p):
                phi[i]-=phi[i]//p
    current=[]
    out={1:()}
    for c in range(3,LIMIT+1,2):
        b=c-1
        if (b&-b).bit_length()%2==0:
            insort(current,Fraction(phi[b],b))
        for i,r in enumerate(current):
            # For a prefix of size i+1, W <= i and R >= r.
            assert 25*i*r.denominator<=17*c*r.numerator
        out[c]=tuple(current)
    return out

@lru_cache(128)
def top(X,L):
    # Sum of the k largest multiplicities, for all k <= LIMIT.
    m=bytearray(60*X+1)
    for j in J:
        for y in range(j*(L+1),j*X+1,j):
            m[y]+=1
    total=[0]
    for t in range(max(m),0,-1):
        for _ in range(min(m.count(t),LIMIT+1-len(total))):
            total.append(total[-1]+t)
        if len(total)>LIMIT:
            break
    total.extend([total[-1]]*(LIMIT+1-len(total)))
    return total

def criterion(N,C,P):
    h=C[-1]
    if C[0]==1:
        return 'empty'
    # X=(N-h)/120. In the first branch 3X/4>2h.
    if N>321*h and 25*(N-h-60*(4*h-C[0]))>60*21*17*sum(C):
        return 'seven'
    X=(N-h)//120
    if X<=2*h:
        return None
    for a,d in [(1,4),(4,10),(55,100),(70,100),(0,1),(1,2),(2,3),(3,4),(8,10)]:
        L=max(2*h,a*X//d)
        count=8*(X-L-1)+1-4*h+C[0]
        if count<=0:
            continue
        T=top(X,L)
        for r in sorted(set(P[h]),reverse=True):
            sizes=[bisect_right(P[c],r)-1 for c in C]
            if min(sizes)<0:
                continue
            cost=sum(T[k] for k in sizes)
            if count*r.numerator<=3*cost*r.denominator:
                break
        else:
            return 'sorted'
    return None

def check(lo=300000,hi=20000000):
    P=profiles()
    s=sieve(2*hi+hi//DEN+LIMIT)
    n=lo
    blocks=0
    stats=Counter()
    high=0
    ps=[1,3,5,7]
    while n<=hi:
        u=2*n+n//DEN
        for k in range(4):
            if ps[k]<=u:
                z=u+1+(2*k-u)%8
                while not s[z]:
                    z+=8
                ps[k]=z
            assert ps[k]>u and ps[k]%8==2*k+1 and s[ps[k]]
        last=min(hi,(min(ps)*DEN-1)//(2*DEN+1))
        assert n<=last and min(ps)>2*last+last//DEN
        C=tuple(sorted(p-2*n for p in ps))
        high=max(high,C[-1])
        assert C[-1]<=LIMIT
        result=criterion(n,C,P)
        assert result is not None,(n,last,C)
        stats[result]+=last-n+1
        blocks+=1
        n=last+1
    assert sum(stats.values())==hi-lo+1
    print("N",lo,hi,"blocks",blocks,"max offset",high,"totals",dict(stats))
    print("PASS")

if __name__=='__main__':
    check()
