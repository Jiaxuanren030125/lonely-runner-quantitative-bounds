"""Finite and rational pieces for the explicit odd-speed bound."""
from fractions import Fraction as F
from math import prod
from prime_window import isprime, tiny

if not __debug__:
    raise SystemExit('Run without -O')

small=[]
for n in range(2,17):
    edges,nodes=tiny(n,1)
    assert nodes>0
    small.append(nodes)
print('2..16 hitting checks, branch counts',small)

n=17
ps=[]
while n<4_000_000_000:
    p=9*n//4
    while not isprime(p):
        p-=1
    assert 129*n<64*p<=144*n
    ps.append(p)
    n=(64*p-1)//129+1
print('intervals, first p, last p, last N',len(ps),ps[0],ps[-1],n-1)

pr=[q for q in range(2,101) if isprime(q)]
assert prod(pr[:10])>10**9
assert prod(F(p-1,p) for p in pr[:9])>F(4,25)
s=prod(1+(F(p,p-1)**8-1)/p for p in pr)
assert s<4320 and 8*F(101,100)**9<9
assert 4320*F(100,91)<5000
assert 33*5000 < 6**7
print('rational constants PASS')
