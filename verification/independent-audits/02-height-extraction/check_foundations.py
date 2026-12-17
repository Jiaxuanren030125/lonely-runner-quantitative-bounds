"""Small exact tests for the reduction to polynomial height.

Run with Python 3.10 or later, without optimization. No external packages.
These tests use integers and fractions. They do not test a limiting theorem.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, lcm, prod


@cache
def divisors(n):
    return tuple(i for i in range(1, n + 1) if n % i == 0)


@cache
def prime_powers(n):
    result = {}
    for p in range(2, n + 1):
        if n % p == 0:
            power = 1
            while n % p == 0:
                n //= p
                power *= p
            result[p] = power
    return result


@cache
def mobius(n):
    powers = prime_powers(n)
    return 0 if prod(powers) != n else (-1) ** len(powers)


def check_budget():
    """A stronger, integral form of the inequality on logarithms."""
    count = 0
    for k, maximum in ((3, 19), (4, 11), (5, 7)):
        for row in product(range(1, maximum + 1), repeat=k):
            if gcd(*row) != 1:
                continue
            charge = 1
            for i, b in enumerate(row):
                others = row[:i] + row[i + 1:]
                g = gcd(*others)
                support = prod(c // g for c in others)
                free = prod(power for p, power in prime_powers(b).items()
                            if support % p != 0)
                charge *= g ** (k - 1) * free
            assert prod(row) % charge == 0, row
            count += 1
    print("Primitive coefficient vectors", count)


def check_retention():
    """Compare exact simultaneous hits and the divisor expansion, including endpoints."""
    count = 0
    for N in (13, 20, 29):
        for y in range(1, 61):
            prior = []
            for v in range(y + 1, 101):
                g = gcd(v, y)
                a, d = v // g, y // g
                if 4 * a < N:
                    prior.append((v, a, d))
            delta = lcm(*(d for _, _, d in prior))
            assert y % delta == 0
            points = {F(0), F(1), F(-1)}
            for _, a, d in prior:
                points.update((F(d, a), F(-d, a)))
            points = sorted(points)
            tests = points + [(u + v) / 2 for u, v in zip(points, points[1:])]
            for u in tests:
                H = {b: int(all(b % d or a * abs(u) > d for _, a, d in prior))
                     for b in divisors(delta)}
                expansion = {e: sum(mobius(e // b) * H[b] for b in divisors(e))
                             for e in divisors(delta)}
                for k in range(y):
                    # The time lift can be negative and can straddle zero.
                    t = (k + u / N) / y
                    direct = int(all(N * abs(v * t - round(v * t)) > 1
                                     for v, _, _ in prior))
                    via_atoms = sum(a for e, a in expansion.items() if k % e == 0)
                    assert direct == H[gcd(k, delta)] == via_atoms, (N, y, k, u)
                    count += 1
    print("Retained-hit tests", count)


def check_reduced_projections():
    """Test the two-dimensional projection by enumerating all increments."""
    count = outside = 0
    for R in range(2, 25):
        for q in divisors(R)[1:]:
            for a, b in product(range(-3, 4), repeat=2):
                if gcd(q, a, b) != 1:
                    continue
                w1, w2 = R * a // q, R * b // q
                for e in divisors(gcd(w1, w2)):
                    g = gcd(a, b, e)
                    A, B, Q = a // g, b // g, q * e // g
                    assert R % Q == 0 and gcd(A, B, Q) == 1
                    assert (w1 // e, w2 // e) == (R * A // Q, R * B // Q)
                    for L in divisors(R):
                        # A prescribed initial residue just translates this law.
                        increments = range(0, R, L)
                        law = Counter((A * x + B * y) % Q
                                      for x, y in product(increments, repeat=2))
                        d = gcd(Q, L)
                        assert set(law) == set(range(0, Q, d))
                        assert len(set(law.values())) == 1
                        count += 1
                        outside += R % e != 0
    # The enlarged gcd alone does not specify whether a row conflicts.
    assert gcd(2 * 3, 2) == gcd(2 * 6, 2) and gcd(3, 2) != gcd(6, 2)
    print("Conditional residue laws", count, "including e not dividing R", outside)


def check_scalar_projection():
    count = 0
    for D in range(1, 51):
        den = [D // gcd(D, h) for h in range(D)]
        for r in range(1, D + 1):
            for h in range(D):
                symbol = sum(mobius(d // e)
                             for d in divisors(D) if d <= r
                             for e in divisors(d) if (h * e) % D == 0)
                assert symbol == int(den[h] <= r)
                count += 1
        for h, k in product(range(D), repeat=2):
            assert den[(h * k) % D] == den[h] // gcd(den[h], k)
            assert lcm(den[h], den[k]) % den[(h - k) % D] == 0
    print("Scalar projection symbols", count)


@cache
def atoms(u, r, N):
    result = []
    for m in range(-r // N - 1, u + r // N + 2):
        left = max(F(0), F(m * N - r, N * u))
        right = min(F(1), F(m * N + r, N * u))
        if left < right:
            result.append((m, left, right))
    return tuple(result)


@cache
def pair_probability(R, D, r, s, i, j):
    """Split the components in D and retain the same residue modulo B."""
    B = R // D
    assert gcd(B, D) == 1
    good = sum((x - y) % B == 0
               for x in range(i, R, r) for y in range(j, R, s))
    direct = F(good, B * D * D)
    h, k = gcd(r, B), gcd(s, B)
    expected = (F(1, lcm(h, k) * (r // h) * (s // k))
                if (i - j) % gcd(h, k) == 0 else F(0))
    assert direct == expected, (R, D, r, s, i, j)
    return direct


def check_overwrite():
    """Integrate the cost of resampling a common prime by full enumeration."""
    count = previous = 0
    largest = F(0)
    for r, s in product(range(2, 19), repeat=2):
        R = lcm(r, s)
        powers = prime_powers(R)
        for p in prime_powers(gcd(r, s)):
            overlap = prime_powers(gcd(r, s))[p]
            # A previous split is allowed only at a different prime of row two.
            for D0 in [1] + [powers[q] for q in prime_powers(s) if q != p]:
                D = D0 * powers[p]
                for u, v in product(range(1, 5), repeat=2):
                    if gcd(u, r) != 1 or gcd(v, s) != 1 or u * s == v * r:
                        continue
                    for N in (8, 11, 17):
                        conflict = before = after = F(0)
                        for (m, a, b), (n, c, d) in product(atoms(u, r, N), atoms(v, s, N)):
                            length = min(b, d) - max(a, c)
                            if length <= 0:
                                continue
                            i, j = (-m * pow(u, -1, r)) % r, (-n * pow(v, -1, s)) % s
                            first = pair_probability(R, D0, r, s, i, j)
                            second = pair_probability(R, D, r, s, i, j)
                            if (i - j) % overlap:
                                assert m * v != n * u and first == 0
                                conflict += length * second
                            else:
                                assert first >= second
                            before += length * first
                            after += length * second
                        assert after - before <= conflict <= F(8, N * N)
                        largest = max(largest, N * N * conflict)
                        count += 1
                        previous += D0 > 1
    print("Prime resampling cases", count, "including previous splits", previous)
    print("Largest N^2 times integrated conflict cost", largest)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O or -OO so that assertions are active.")
    check_budget()
    check_retention()
    check_reduced_projections()
    check_scalar_projection()
    check_overwrite()
    print("All finite checks passed.")
