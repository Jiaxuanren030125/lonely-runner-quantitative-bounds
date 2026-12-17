"""Finite checks of the centre and digit identities. Run with Python 3.10+.

The checks use exact arithmetic. They do not test convergence, Haar laws,
the inverse theorem, or the general lonely runner conjecture.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def retained(t, x, table):
    return all((y * t).denominator != 1 for y in table if y < x)


def check_multiplication():
    tables = rows = changes = 0
    for n in range(1, 9):
        for table in combinations(range(1, 9), n):
            tables += 1
            for x in table:
                for prime in (2, 3, 5):
                    rows += 1
                    period = 30
                    original = sum(
                        retained(Fraction(j, x), x, table)
                        for j in range(0, x * period, prime)
                    )
                    after = 0
                    for r in range(x):
                        old = retained(Fraction(prime * r, x), x, table)
                        new = retained(Fraction(r, x), x, table)
                        assert old <= new
                        after += old
                        changes += new - old
                    assert original * prime == period * after
    assert changes > 0
    print(f"Slowest rule: {tables} tables, {rows} row-prime cases, "
          f"{changes} strict changes.")


def check_branches():
    # remote:branches with common p,q valuation pair. Extra slower
    # rows can remove centres even though they are outside the group.
    n = 31
    tests = branches = mixed = 0
    for a, b in product(range(4), repeat=2):
        delta = 2**a * 3**b
        for axes in ((1, 5, 7), (5, 11, 13), (7, 11, 35, 55)):
            group = tuple(z * delta for z in axes)
            table = sorted(set(group).union((2, 3, 4, 5, 6, 10, 14, 15, 21)))
            radii = {x: Fraction(1 + x % 3, n * x) for x in group}
            original = {
                t: 2 * radii[x]
                for x in group
                for j in range(x)
                if retained(t := Fraction(j, x), x, table)
            }
            centres = {Fraction(j, z) for z in axes for j in range(z)}
            weights = Counter()
            for t in centres:
                d = t.denominator
                modulus = delta * 6**2
                numerator = modulus * ((t.numerator * pow(modulus, -1, d)) % d)
                representative = Fraction(numerator, d)
                assert (representative - t).denominator == 1
                for j in range(delta):
                    point = ((representative + j) / delta) % 1
                    denominator = d * delta // gcd(j, delta)
                    branches += 1
                    assert point.denominator == denominator
                    x = min(y for y in table if y % denominator == 0)
                    if x in group:
                        assert point in original
                        weights[point] += 2 * delta * radii[x]
                        mixed += 1
                    else:
                        assert point not in original
            assert set(weights) == set(original)
            assert all(weights[t] == delta * original[t] for t in original)
            assert sum(weights.values()) == delta * sum(original.values())
            tests += 1
    print(f"Division: {tests} groups, {branches} lifted centres, "
          f"{mixed} retained.")


def check_digit_faces():
    tests = accepted = 0
    for base, half in ((5, 1), (9, 2), (11, 2)):
        points = tuple(product(range(-half, half + 1), range(-2, 3)))
        encoding = {a: a[0] + base * a[1] for a in points}
        decoded = {value: a for a, value in encoding.items()}
        assert len(decoded) == len(points)
        for x, y, z in product(points, repeat=3):
            tests += 1
            w = decoded.get(encoding[y] + encoding[z] - encoding[x])
            affine = tuple(v + u - q for v, u, q in zip(y, z, x))
            assert w == (affine if affine in encoding else None)
            accepted += w is not None
    # A face whose low digit wraps at base 3. The encoded face closes
    # even though its two coordinatewise sums do not agree.
    points = ((-1, 0), (1, 0), (0, 0), (-1, 1))
    x, y, z, w = (a + 3 * b for a, b in points)
    assert x + w == y + z and points[0][0] + points[3][0] != 1
    print(f"Integer digit faces: {tests} triples, {accepted} closed faces, "
          "one wraparound example outside the hypothesis.")


if __name__ == "__main__":
    check_multiplication()
    check_branches()
    check_digit_faces()
