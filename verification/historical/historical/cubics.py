"""Taylor coefficients on cubic forms at even, odd and composite moduli."""
from collections import defaultdict
from itertools import product
from math import comb, gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")


def hasse(coeffs, x):
    d = defaultdict(int)
    for e, c in coeffs.items():
        for j in product(*(range(i+1) for i in e)):
            d[j] += c*prod(comb(r, s)*t**(r-s) for r, s, t in zip(e, j, x))
    return d


def multiply(f, i, j, a, b):
    out = defaultdict(int)
    for e, c in f.items():
        for l, v in [(i, a), (j, b)]:
            m = list(e)
            m[l] += 1
            out[tuple(m)] += c*v
    return out


def cubic():
    seed = Random(115225)
    cases = nonscalar = mzero = small = dev = 0
    for G in (2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 25, 27, 30, 32, 35, 49, 60, 72, 90, 105, 125):
        units = [j for j in range(-13, 14) if gcd(j, G) == 1]
        for mode in range(3):
            for _ in range(20):
                U = tuple(seed.choice(units) for _ in range(4))
                f = defaultdict(int)
                types = [((0, 1), (0, 2), (1, 3)), ((0, 1), (0, 3), (1, 2)), ((0, 1), (0, 1), (2, 3))]
                for typ in (types if mode else [types[-1]]):
                    h = {(0, 0, 0, 0):seed.choice([-2, -1, 1, 2])}
                    for i, j in typ:
                        h = multiply(h, i, j, U[j]+G*seed.randint(-1, 1), -U[i]+G*seed.randint(-1, 1))
                    for e, c in h.items():
                        f[e] += c
                # Mode 2 perturbs terms outside the two M terms by multiples of G**3.
                for e in product(range(3), range(3), range(2), range(2)):
                    if mode == 2 and sum(e) == 3 and sum(e[2:]) <= 1:
                        f[e] += G**3*seed.randint(-1, 1)
                if not any(f.values()):
                    continue
                assert all(a%G**(3-sum(e)) == 0 for e, a in hasse(f, U).items())
                a, b = f[1, 0, 1, 1], f[0, 1, 1, 1]
                if (a, b) != (0, 0):
                    lam = a*pow(U[1], -1, G)%G
                    Y = (-b, a, lam*U[2], lam*U[3])
                    assert all((v-u*lam)%G == 0 for v, u in zip(Y, U))
                    D = hasse(f, Y)
                    assert all(c%G**(3-sum(e)) == 0 for e, c in D.items())
                    P = D[0, 0, 1, 0]
                    Q = D[0, 0, 0, 1]
                    assert P%G**2 == Q%G**2 == 0
                    T = -b*a*(-b*f[2, 1, 0, 0]+a*f[1, 2, 0, 0])
                    assert D[0, 0, 0, 0] == T+lam*(U[2]*P+U[3]*Q)
                    if T%G**3:
                        dev += 1
                    nonscalar += gcd(lam, G) > 1
                else:
                    for p, q in ((1, 0), (0, 1), (1, 1)):
                        a, b, c = (p*f[i, 2-i, 1, 0]+q*f[i, 2-i, 0, 1] for i in range(3))
                        assert (b*b-4*a*c)%G**2 == 0
                    mzero += 1
                small += G%2 == 0
                cases += 1
    assert (cases, small, nonscalar, mzero, dev) == (1500, 900, 518, 504, 436)
    print("Cubics, even moduli, nonunit scales, M=0", cases, small, nonscalar, mzero)
    print("Cases requiring the P and Q terms before exact vanishing", dev)


if __name__ == '__main__':
    cubic()
