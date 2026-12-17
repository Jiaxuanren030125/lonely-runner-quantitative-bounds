"""Finite checks for coefficient extraction. This tests local identities only."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def modular_classes():
    checked = nonunit = 0
    for q in range(2, 19):
        units = [u for u in range(1, q) if gcd(u, q) == 1]
        rows = [(a, b) for a, b in product(range(q), repeat=2)
                if gcd(a, b, q) == 1]
        orbits = {min((a * u % q, b * u % q) for u in units) for a, b in rows}
        for a, b in orbits:
            for d, f in product(range(1, q+1), repeat=2):
                if gcd(d * a, f * b, q) != 1:
                    continue
                image = {(d * a * u % q, f * b * u % q) for u in units}
                assert len(image) == len(units)
                assert all(gcd(x, y, q) == 1 for x, y in image)
                checked += 1
                nonunit += gcd(d*f, q) > 1
    return checked, nonunit


def primitive_wedge():
    tested = soluble = 0
    vectors = [(x, y) for x, y in product(range(-2, 3), repeat=2)
               if gcd(x, y) == 1]
    shifts = ((0, 0), (0, 1), (0, 2), (1, 0), (2, 0))
    for p, q in [(2, 2), (2, 4), (2, 8), (2, 16), (3, 3),
                 (3, 9), (5, 5), (5, 25), (7, 7), (11, 11)]:
        reps = [(1, t) for t in range(q)] + [(t, 1) for t in range(0, q, p)]
        for (x, y), (z, w), (a, b) in product(vectors, vectors, shifts):
            admissible = [(u, v) for u, v in reps
                          if (u*p**a*x + v*p**b*z) % q == 0
                          and (u*p**a*y + v*p**b*w) % q == 0]
            assert len(admissible) <= 1
            if admissible and a == b:
                assert (x*w - z*y) % q == 0
            tested += 1
            soluble += bool(admissible)
    return tested, soluble


def valuation_cases():
    tested = 0
    for i, j, k, m in product(range(-3, 4), repeat=4):
        # (i,j) the known pair when all three positions are active.
        if i < m and j > i:
            assert i < min(j, k) or (i != m and k != m)
        if k >= m and min(i, j) > k:
            assert min(i, j) > m
        # Only i,j active. The known pair here is (i,k).
        if i != j:
            assert (sum(x == min(i, j, k) for x in (i, j, k)) == 1 or
                    i == k < j or j == k < i)
        if i < m and k > i:
            assert i < min(j, k) or (i != m and j != m)
        if min(i, k) > m:
            assert j < min(i, k) or (i != m and j != m)
        if sum(x != 0 for x in (i, j, k)) <= 1:
            assert max(0, min(j, k)-i) == max(0, -i)
        tested += 1
    return tested


def energy():
    tested = 0
    for bits in range(1, 128):
        X = [i+1 for i in range(7) if bits >> i & 1]
        diff = Counter(x-y for x in X for y in X)
        e = sum(d*d for d in diff.values())
        for a, b, c in product((-2, -1, 1, 2), repeat=3):
            r = Counter(a*x+b*y for x in X for y in X)
            d1 = {a*s: v for s, v in diff.items()}
            d2 = {b*s: v for s, v in diff.items()}
            assert sum(v*v for v in r.values()) == sum(
                d1[s]*d2.get(s, 0) for s in d1) <= e
            assert sum(r[-c*z] for z in range(1, 8))**2 <= 7*e
            tested += 1
    return tested


if __name__ == "__main__":
    M = 100
    c = Fraction(1, 2)-Fraction(1, 8*M)
    delta = 1-Fraction(1, 2*M)
    assert M-(2*M-1)*c < Fraction(3, 4)
    assert M*(1-delta) == Fraction(1, 2)
    assert min(1-delta, 1-2*c) > 0
    print("PASS modular_classes, nonunit", modular_classes())
    print("PASS wedge tests, soluble", primitive_wedge())
    print("PASS valuations", valuation_cases())
    print("PASS energy", energy())
    print("PASS coefficients", 1-delta, 1-2*c, M-(2*M-1)*c)
