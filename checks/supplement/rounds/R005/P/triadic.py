"""Finite prime certificate for triadic.md, sections 1 and 2."""
from math import isqrt
import sys
from collections import Counter

def primes(limit):
    A=bytearray(b'\x01')*(limit+1)
    for x in range(2,isqrt(limit)+1):
        if A[x]:
            A[x*x::x]=bytes((limit-x*x)//x+1)
    for p in range(5,limit+1,2):
        if A[p]:
            yield p

def stage(p):
    w=(p-1)//((p-1)&(1-p))
    b=pow(-2,w,p)
    if b==1:
        return -1
    k=w
    while b!=p-1:
        b=b*b%p
        k*=2
    h=9
    while h<p:
        s=sum(pow(i,k,p)+pow(-i-1,k,p) for i in range(h//3+1,h,3))
        if s%p: return h
        h*=3
    return 0

def run(limit):
    rem=[]; cnt=Counter()
    for p in primes(limit):
        a=stage(p)
        cnt[a]+=1
        if a==0: rem.append(p)
    print(limit,sorted(cnt.items()),rem[:100])
    if limit == 10**8:
        assert rem == [5,7,17,23,53] and sum(cnt.values()) == 5761453
        for p,h,u,k,order,target in [(17,9,4,4,8,14),(23,9,4,11,22,2),(53,27,10,26,52,2)]:
            assert next(i for i in range(1,p) if pow(-2,i,p)==1)==order
            assert pow(-2,k,p)==p-1
            v = (pow(u,k,p)+pow(u-h,k,p))%p
            assert v == target
            print('exception resolved',p,h,u,k,order,v)

if __name__=='__main__':
    if not __debug__: raise RuntimeError("use assertions")
    run(int(sys.argv[1]) if len(sys.argv)>1 else 10**8)
