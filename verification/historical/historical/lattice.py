"""Exact finite verification of the auxiliary and actual integer projections."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd


if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def cross(x, y):
    return tuple(x[i]*y[j]-x[j]*y[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def div(x, k):
    assert all(i%k == 0 for i in x)
    return tuple(i//k for i in x)


def egcd(a, b):
    if b == 0:
        return abs(a), 1 if a >= 0 else -1, 0
    g, x, y = egcd(b, a%b)
    return g, y, x-a//b*y


def minima(h, v, N):
    # A primitive kernel basis by a Bezout identity. Multiply the inner
    # product in transformed coordinates by |v|^4 to stay in Z.
    a, b, c = h
    g, x, y = egcd(a, b)
    A = (b//g, -a//g, 0)
    B = (-c*x, -c*y, g)
    assert cross(B, A) == h
    C = dot(v, v)
    def inner(m, n):
        d = dot(m, v)*dot(n, v)
        return d+N*N*C*(C*dot(m, n)-d)
    while True:
        if inner(A, A) > inner(B, B):
            A, B = B, A
        u = inner(A, A)
        t = inner(A, B)
        if 2*abs(t) <= u:
            break
        q = (2*t+u)//(2*u)
        B = tuple(b-q*a for a, b in zip(A, B))
    D = F(N*N*dot(h, h), C)
    a1 = F(inner(A, A), C*C)
    a2 = F(inner(B, B), C*C)
    assert D <= a1*a2 <= F(4, 3)*D
    assert a2*a2 >= D and a2 >= gcd(*v)**2*D
    return A, a2


def run():
    ctr = Counter()
    for N in (5, 7, 11, 17):
        for vs in combinations(range(1, 34), 3):
            v = vs[::-1]
            V = v[0]
            g = gcd(*v)
            for m0 in range(1, V):
                m = tuple((2*u*m0+V)//(2*V) for u in v)
                if not all(cross(v, m)):
                    continue
                # Positive length only. Cross-multiply instead of rounding.
                if any((N*m[i]-1)*v[j] >= (N*m[j]+1)*v[i]
                       for i in range(3) for j in range(3)):
                    continue
                h = div(cross(v, m), gcd(*cross(v, m)))
                M, L2 = minima(h, v, N)
                JM = cross(div(v, g), M)
                KM = cross(M, m)
                J, K = JM[0]//h[0], KM[0]//h[0]
                assert all(j == J*b for j, b in zip(JM, h))
                assert all(k == K*b for k, b in zip(KM, h))
                assert J**2*g**2*L2 <= F(4, 3)
                assert K**2*L2 <= 9
                ctr['cells'] += 1
                if not J:
                    ctr['parallel'] += 1
                    continue
                ctr['g>1'] += g > 1
                ctr['K=0'] += K == 0
                ctr['|J|>1'] += abs(J) > 1
                for i, j in combinations(range(3), 2):
                    k = 3-i-j
                    G = gcd(v[i], v[j])
                    d = G//g
                    assert h[k] % d == 0
                    r = h[k]//d
                    l = gcd(M[i], M[j])
                    b, a = M[i]//l, M[j]//l
                    D, rem = divmod(abs(v[i]*a-v[j]*b), G)
                    assert D and rem == 0
                    assert l*D == abs(J*r)
                    assert V*abs(h[k]) <= 2*max(map(abs, h))*v[i]
                    assert D*V*G <= 2*abs(J)*g*max(map(abs, h))*v[i]
                    assert abs(b*m[j]-a*m[i])*abs(J) == abs(K)*d*D
                    assert r%(D//gcd(D, J)) == 0
                    assert l%(abs(J)//gcd(D, J)) == 0
                    assert (v[i]*m[j]-v[j]*m[i])%(G*r) == 0
                    ctr['checks'] += 1
                    ctr['D>1'] += D > 1
                    ctr['(D,J)>1'] += gcd(D, J) > 1
                    ctr['d>1'] += d > 1
    assert ctr == {"cells": 42806, "parallel": 21162, "g>1": 104,
                   "K=0": 10293, "|J|>1": 182, "checks": 64932, "D>1": 17382,
                   "(D,J)>1": 546, "d>1": 10462}
    print("Cells, parallel directions, nonparallel pair checks",
          ctr["cells"], ctr["parallel"], ctr["checks"])
    print("Nontrivial triple gcd, zero K, large |J|, noncoprime D and J",
          ctr["g>1"], ctr["K=0"], ctr["|J|>1"], ctr["(D,J)>1"])
    assert all(ctr[k] > 0 for k in ('K=0', '(D,J)>1', 'g>1', 'd>1'))


if __name__ == '__main__':
    run()
