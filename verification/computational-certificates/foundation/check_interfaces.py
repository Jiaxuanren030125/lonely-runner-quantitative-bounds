"""Small exact checks on the proof interfaces. No asymptotic evidence is inferred."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from math import gcd, prod


def prime_average():
    primes = (2, 3, 5)
    q = prod(primes)
    a = sum(F(1, p) for p in primes)
    alpha = {p: F(1, p) / a for p in primes}
    cases = 0
    failures_of_grid_permutation = 0
    for k in range(1, 5):
        for rows in combinations(range(1, 9), k):
            grids = {y: [F(z, y) for z in range(y)] for y in rows}
            m = Counter(t for g in grids.values() for t in g)
            lhs, rhs = Counter(), Counter()
            for t in m:
                for p in primes:
                    w = p * t % 1
                    assert m[w] >= m[t]
                    lhs[w] += alpha[p]
            for y in rows:
                for z in range(q * y):
                    weight = sum(alpha[p] * p for p in primes if z % p == 0)
                    t = F(z, y) % 1
                    rhs[t] += weight / (q * m[t])
                for p in primes:
                    counts = Counter((z // p) % y for z in range(0, q * y, p))
                    assert len(counts) == y and all(v == q // p for v in counts.values())
                    failures_of_grid_permutation += int(gcd(y, p) > 1)
            assert all(lhs[t] >= rhs[t] for t in m)
            cases += 1
    return cases, failures_of_grid_permutation


def frame_transport():
    cases = 0
    for d in (1, 2, 3):
        for p in (2, 3, 5, 7):
            for q in (2, 3, 4, 5, 6):
                if gcd(p, q) > 1:
                    continue
                inv = pow(p, -1, q)
                for h in product(range(p), repeat=d):
                    for i in range(d):
                        h1 = tuple(x + q * (i == j) for j, x in enumerate(h))
                        h2 = tuple(x % p for x in h1)
                        k = tuple(x // p for x in h1)
                        # Coordinates of the bottom row for F^0 = diag(I_d,p).
                        old = tuple(x * inv % q for x in h)
                        new = tuple(x * inv % q for x in h1)
                        rebased = tuple((x * inv + t) % q for x, t in zip(h2, k))
                        assert old == new == rebased
                        cases += 1
    return cases


def common_denominator():
    cases = 0
    nonintegral = 0
    for A, B in product(range(1, 11), repeat=2):
        if gcd(A, B) != 1:
            continue
        for reduced_k in range(1, 15):
            k = B * reduced_k
            v = A * reduced_k
            assert v == F(A, B) * k
            for y in range(1, 21):
                h = gcd(A, y)
                t, y0 = A // h, y // h
                d = gcd(v, y)
                for j in range(d):
                    z, zy = j * (v // d), j * (y // d)
                    g, u = gcd(z, reduced_k), gcd(zy, y0)
                    assert g <= gcd(z, v, k)
                    assert reduced_k // g == y0 // u
                    assert F(v, y) == F(t * g, u)
                    assert max(v, y) // d <= max(t * g, u)
                    cases += 1
                    nonintegral += int(B > 1)
    return cases, nonintegral


def weights():
    cases = 0
    for d in range(1, 20):
        # Horizontal, vertical, and two auxiliary exponents for EL.
        diagonal = [3**i for i in range(d)]
        diagonal.append(-sum(diagonal))
        assert sum(diagonal) == 0 and 0 not in diagonal
        assert all(x - y + z != 0 for x, y, z in product(diagonal, repeat=3))
        ell = [(0, 0)] * d + [(1, 1), (1, 0), (-2, -1)]
        roots = [(i, j) for i, (a, b) in enumerate(ell)
                 for j, (c, e) in enumerate(ell) if a - c == b - e > 0]
        assert roots == [(d, j) for j in range(d)]
        assert all(not (-a == -b > 0) for a, b in ell)
        cases += 1
    return cases


if __name__ == "__main__":
    print("Row sets and non-permuting prime-grid incidences", prime_average())
    print("Finite-level lower-shear changes of basis", frame_transport())
    print("Common-centre coincidences and nonintegral scales", common_denominator())
    print("Dimensions checked for the coarse weight and diagonal", weights())
