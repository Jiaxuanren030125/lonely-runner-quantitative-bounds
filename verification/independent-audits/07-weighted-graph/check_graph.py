"""Private exact spot checks for the graph audit. No external dependencies."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, lcm, prod


def divisors(m):
    return [i for i in range(1, m + 1) if m % i == 0]


def cells(v, N):
    """Positive-length hit cells as intervals in units of 1/D."""
    D = N * lcm(*v)
    cuts = {0, D}
    for x in v:
        for i in range(x + 1):
            for h in (-1, 1):
                j = (N * i + h) * (D // (N * x))
                if 0 < j < D:
                    cuts.add(j)
    cuts = sorted(cuts)
    for a, b in zip(cuts, cuts[1:]):
        m = tuple((x * (a + b) + D) // (2 * D) for x in v)
        if all(N * abs(x * (a + b) - 2 * D * j) <= 2 * D for x, j in zip(v, m)):
            yield m, F((b - a) * N * N, D)


def cross(v, m):
    return tuple(v[i] * m[j] - v[j] * m[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def time_checks(stats):
    for N in (3, 5, 7, 11):
        for x, y in permutations(range(1, 17), 2):
            counts = Counter()
            for (i, j), wt in cells((x, y), N):
                delta = (y * i - x * j) // gcd(x, y)
                if delta:
                    for r in divisors(abs(delta)):
                        counts[r] += wt
            assert all(wt * r <= 8 for r, wt in counts.items())
            stats["pair divisor events"] += len(counts)
        for v in permutations(range(1, 13), 3):
            counts = Counter()
            g = gcd(*v)
            reduced_v = tuple(t // g for t in v)
            d = tuple(gcd(reduced_v[i], reduced_v[j]) for i, j in ((1, 2), (2, 0), (0, 1)))
            for m, wt in cells(v, N):
                c = cross(reduced_v, m)
                if 0 in c:
                    continue
                factor = gcd(*c) * (1 if c[0] > 0 else -1)
                h = tuple(t // factor for t in c)
                counts[h] += wt
                assert abs(factor) * N * max(map(abs, h)) <= 2 * max(reduced_v)
                for k, (j, l) in enumerate(((1, 2), (2, 0), (0, 1))):
                    diff = (v[l] * m[j] - v[j] * m[l]) // gcd(v[j], v[l])
                    assert h[k] % d[k] == 0
                    assert diff == -factor * (h[k] // d[k]) != 0
                stats["distinct-centre cells"] += 1
            for h, wt in counts.items():
                assert wt * max(map(abs, h)) <= 8
                assert all(a % b == 0 for a, b in zip(h, d))
                r = tuple(a // b for a, b in zip(h, d))
                X = tuple(a // (prod(d) // b) for a, b in zip(reduced_v, d))
                assert gcd(*r) == 1 and sum(a * b for a, b in zip(X, r)) == 0
                for k, (j, l) in enumerate(((1, 2), (2, 0), (0, 1))):
                    assert gcd(X[j], X[l]) == 1
                    assert gcd(X[k], r[j]) == gcd(X[k], r[l]) == gcd(r[j], r[l])
                stats["weighted triple classes"] += 1


def modulus_checks(stats):
    for x, y, z in permutations(range(1, 17), 3):
        if any(gcd(i, j) != 1 for i, j in combinations((x, y, z), 2)):
            continue
        for ry, rz in product((*range(-6, 0), *range(1, 7)), repeat=2):
            num = -(y * ry + z * rz)
            if not num or num % x or gcd(num // x, ry, rz) != 1:
                continue
            d0 = gcd(ry, rz)
            assert gcd(x, ry) == gcd(x, rz) == d0
            q = x // d0
            if q < 2:
                continue
            for dy, dz in product(divisors(abs(ry)), divisors(abs(rz))):
                uy, uz = dy // gcd(dy, d0), dz // gcd(dz, d0)
                assert ry % (d0 * uy) == rz % (d0 * uz) == 0
                A, B = -rz // (d0 * uz), ry // (d0 * uy)
                assert gcd(A, B) == gcd(q, y * z * uy * uz * A * B) == 1
                assert (A * z * uz - B * y * uy) % q == 0
                stats["signed label choices"] += 1
                if gcd(q, d0) > 1:
                    stats["q sharing a factor with d0"] += 1
                    if gcd(q, dy * dz) > 1:
                        stats["unadjusted nonunits"] += 1
    assert stats["unadjusted nonunits"] > 0
    for q in range(2, 97):
        for u in range(1, q):
            if gcd(u, q) != 1:
                continue
            # For each positive denominator, take both nearest candidates.
            # (0,q) bounds the norm of a shortest vector.
            vectors = [(u * y - q * k, y) for y in range(1, q + 1)
                       for k in (u * y // q, u * y // q + 1)]
            n = min(x * x + y * y for x, y in vectors)
            for x, y in vectors:
                if x * x + y * y != n:
                    continue
                h = gcd(x, y)
                M = q // gcd(q, h)
                assert (x // h - u * (y // h)) % M == 0
                assert M * M * 2 >= q * (max(abs(x), y) // h) ** 2
                stats["shortest directions"] += 1
                if (x // h - u * (y // h)) % q:
                    stats["lost full modulus"] += 1
    assert stats["lost full modulus"] > 0


def matrix_checks(stats):
    for G in range(2, 17):
        units = [i for i in range(G) if gcd(i, G) == 1]
        for r, s in product(range(G), repeat=2):
            u = (-r - s) % G
            if gcd(G, r, s, u) != 1:
                continue
            a, b, c = (gcd(G, i) for i in (r, s, u))
            assert G % (a * b * c) == 0
            for i, j, k in product(units, repeat=3):
                if any(v % G for v in (r*i+s*j+u*k, r+u*j+s*k, s+u*i+r*k, u+s*i+r*j)):
                    continue
                for x, y, den in ((1, i, b*c), (1, j, a*c), (1, k, a*b),
                                  (i, j, a*b), (i, k, a*c), (j, k, b*c)):
                    assert 2 * (x - y) % (G // den) == 0
                    if (x - y) % (G // den):
                        stats["cannot drop factor two"] += 1
                assert lcm(G // gcd(G, 2*a*c), G // gcd(G, 2*a*b)) == G // gcd(G, 2*a)
                assert lcm(G // gcd(G, 2*a), G // gcd(G, 2*b*c)) == G // gcd(G, 2)
                stats["relative modular solutions"] += 1
    pairs = tuple(combinations(range(4), 2))
    for t in product((-2, -1, 1, 2), repeat=4):
        if t[0] < 0 or gcd(*t) > 1:
            continue
        products = tuple(t[i] * t[j] for i, j in pairs)
        for c5 in product(range(-2, 3), repeat=5):
            m = -sum(a * b for a, b in zip(c5, products))
            if m % products[-1] or abs(m) > 2 * abs(products[-1]):
                continue
            coeff = (*c5, m // products[-1])
            if gcd(*coeff) != 1:
                continue
            values = [0] * 4
            for (i, j), h in zip(pairs, coeff):
                values[i] += h * t[j]
                values[j] += h * t[i]
            g = gcd(*values)
            for G in (divisors(g) if g else (2, 3, 4, 5, 6, 8)):
                if G < 2 or gcd(G, prod(t)) != 1:
                    continue
                w = [h * v for h, v in zip(coeff, products)]
                assert all((w[i] - w[-1-i]) % G == 0 for i in range(3))
                A, B, C = (coeff[i] * coeff[-1-i] for i in range(3))
                P = C - A - B
                assert P % (gcd(G, w[0]) * gcd(G, w[1])) == 0
                det = P*P - 4*A*B
                assert det % (G * G) == 0
                stats["singular witnesses" if det == 0 else "nonsingular witnesses"] += 1


def exponent_checks(stats):
    for i, j in product(range(21), repeat=2):
        if not i + j:
            continue
        r, s = sorted((F(i, 20), F(j, 20)))
        k = 1
        while (k//2)*r + ((k+1)//2)*s <= 1:
            k += 1
        assert ((k+1)//2)*r + (k//2)*s <= 1 + r
        stats["first crossings"] += 1
    for order in (4, 5):
        top = F(".072") if order == 4 else F(".003")
        for lam in (0, top):
            remaining = F(".144") - 2*lam
            for ell, c in {(0, 0), (remaining, 0), (0, remaining/2)}:
                b = 1-lam-ell-c
                d = 2-2*lam-ell-c
                Q0 = F("2.856")-ell
                beta = d-Q0/2
                assert F(".59")-beta >= F(".018")
                assert 2*(b-F(".59"))-beta >= F(".032")
                assert d-F("1.6") >= F(".256")
                L = 1-order*lam-(ell+c)/F(2)
                sigma = (F(".57")-ell/F(5))/8
                assert L-beta >= F(".212")
                for E in (0, 3-Q0):
                    g = Q0 + E
                    j = F("1.421") + ell + 5*c + 4*E + (4*lam if order == 4 else 0)
                    assert 4*(min(L/F(2), L-beta+sigma)-3*d/F(2)+g) >= j
                    gamma = g-j+F(".0001")
                    assert 3*b-max(2*gamma, 6*gamma-2*g) > F(".09")
                    stats["parameter vertices"] += 1
    lo, hi = F(".58945"), F(".58946")
    assert 2*lo**2+9*lo-6 < 0 < 2*hi**2+9*hi-6
    B_hi = (1+hi)*(1-lo/3)-F(1,2)
    C_hi = (1-2*lo/3+hi*hi/6)/2
    assert F(".1")*hi-F(".056") < F(".003")
    assert lo*(F(8,3)-hi) > B_hi > 0
    assert (1-C_hi)/2 > B_hi/3
    assert (1+lo)*(1-hi/3)-C_hi/2 > B_hi


if __name__ == "__main__":
    counts = Counter()
    time_checks(counts)
    modulus_checks(counts)
    matrix_checks(counts)
    exponent_checks(counts)
    for name in sorted(counts):
        print(name, counts[name])
