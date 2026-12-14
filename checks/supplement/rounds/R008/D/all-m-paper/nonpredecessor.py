"""Finite integer checks for the non-predecessor part of single-replacement.tex.

Run from the project root with
python -B -X utf8 rounds/R008/D/all-m-paper/nonpredecessor.py
No prime or numerical libraries are required.
"""
from bisect import bisect_left, bisect_right
from fractions import Fraction as Q
from math import gcd, isqrt

LIMIT = 1_000_000
cap = 4*LIMIT//3 + 10
sieve = bytearray([1])*(cap+1)
sieve[:2] = b'\0\0'
for i in range(2, isqrt(cap)+1):
    if sieve[i]:
        sieve[i*i::i] = b'\0'*((cap-i*i)//i+1)
primes = [i for i in range(2,cap+1) if sieve[i]]

def count(lo,hi):
    return bisect_right(primes,hi)-bisect_left(primes,lo)

def finite_windows():
    R = [0]*(LIMIT+1)
    short = []
    for d in range(2,LIMIT+1):
        p = primes[bisect_left(primes,d)]
        f = p//2
        f -= (f-d) % 2
        assert 0 <= f < d
        if f >= 2:
            R[d] = 1+R[f]
        if d >= 33:
            assert count(d,5*d//4) >= 2
        if count(d,4*d//3) < 5+R[d]:
            short.append(d)
    assert len(short)==168 and max(short)==202
    assert all(d in short for d in range(2, 9))
    print("Prime windows OK, 2..1000000, short list",len(short),"largest",max(short))
    return short

def far_small():
    checked = 0
    for H in range(3,33):
        for d in range(2,H):
            for J in range(2,H):
                T = J*d
                if 4*T < 5*H:
                    continue
                U = min(T,2*H)
                # Units are forced for each of these prime indices.
                w = sum((Q(H,p)-Q(1,2) for p in primes[bisect_left(primes,H):bisect_left(primes,U)]),Q())
                competitor = min(Q(1,2), Q(d*d//4,d*J*(J+1)))
                for x in range(H,U):
                    if J*(H-d) % x:
                        continue
                    ell = J*(H-d)//x
                    if 2*(ell+1)<J or (2*(ell+1)==J and T<=2*H):
                        continue
                    b = x//gcd(x,J)
                    if b>=d:
                        continue
                    # If p divides both x and H-d it cannot divide m-d.
                    if any((H-d)%p==0 and x%p==0 and (p<=J or p>=d)
                           for p in primes[:bisect_left(primes,T)]):
                        continue
                    checked += 1
                    assert w>competitor, (H,d,J,x,w,competitor)
    assert checked==106
    print("Far case OK, H=3..32, admissible supersets",checked)

def near_small(short):
    checked = 0
    for d in short:
        for b in range(4*d//5+1,d):
            # b>1 and every prime divisor of b exceeds J.
            assert b>1
            least = next(p for p in primes if b%p==0)
            for J in range(2,least):
                for a in range(J//2,J-1):
                    if gcd(a,J)!=1:
                        continue
                    H = d+a*b
                    T = J*d
                    if H>J*b or 4*T>=5*H:
                        continue
                    checked += 1
                    assert count(H,T-1)>=2,(d,J,b,a,H,T)
    assert checked==251740
    print("Near case OK, configurations",checked)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    exceptions = finite_windows()
    far_small()
    near_small(exceptions)
