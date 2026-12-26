"""Small exact pulse and generating-function checks for Appendix B."""

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

from fractions import Fraction as F
from math import gcd
from random import Random
rng = Random(425)
tests = cells = 0
for _ in range(24):
    N = rng.randrange(4,9)
    W = rng.sample(range(1,13),N-1)
    m = rng.randrange(1,N)
    U,A = W[:m],W[m:]
    b = {i:rng.randrange(1,10) for i in U}
    d = {i:b[i]//gcd(i,b[i]) for i in U}
    D = {i:{j for j in W if j%b[i]}|{i} for i in U}
    grid = {F(0),F(1)}
    pulses = []
    for i in W:
        q = i*d.get(i,1)
        for k in range(q):
            c,r = F(k,q),F(1,N*i)
            pulses.append((i,c,r,(i*c).denominator==1))
            grid.update(((c+r)%1,(c-r)%1))
    mu = F(2*len(U),N)
    delta = sum(F(2,N*d[i]) for i in U)
    h = 2*mu
    ell = eta = H = first = second = diff = F(0)
    fs = {F(j,4):F(0) for j in range(5)}
    dfs = fs.copy()
    for lo,hi in zip(sorted(grid),sorted(grid)[1:]):
        t,dt = (lo+hi)/2,hi-lo
        cells += 1
        z,w,phi = {},{},{}
        for i,c,r,raw in pulses:
            if min((t-c)%1,(c-t)%1)>r:
                continue
            if i in U:
                phi[c] = phi.get(c,0)+F(1,d[i])
                if raw:
                    z[c] = z.get(c,0)+1
            elif raw:
                w[c] = w.get(c,0)+1
        k = sum(z.values())
        ell += dt*(k-len(z))
        eta += dt*sum(v for c,v in z.items() if c in w)
        H += dt*sum(v*min(v,h) for v in phi.values())
        first += dt*sum(v*min(phi[c],h) for c,v in z.items())
        second += dt*sum(phi[c] for c in z)
        diff += dt*(sum(phi.values())**2-sum(v*v for v in phi.values()))
        if not w:
            for x in fs:
                fs[x] += dt*x**k
                if k:
                    dfs[x] += dt*k*x**(k-1)
    assert H<=first<=h*ell+second and second<=2*ell+delta and diff<=mu**2
    for x,p in fs.items():
        L = F(4,N*N)*sum(len(D[i]&set(A))+(1-x)*len(D[i]&set(U)) for i in U)
        val = dfs[x]-mu*p
        assert max(0,val-L-(1-x)*delta)**2<=(1-p)*H
        assert max(0,-val-L-eta-(2*ell if x!=1 else 0))**2<=p*H
        tests += 1
assert (cells,tests)==(3382,120)
print("PASS",cells,"time cells and",tests,"generating-function checks")
