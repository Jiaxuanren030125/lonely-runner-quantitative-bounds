"""Test full labelled fibres, local unit digits and nonzero residue lifts.

Use g = gcd(x,y), p = y/g, q = x/g and the map (m,n) -> p*m - q*n
modulo lcm(x,y). Labels retain both gcds and the residues modulo A and B.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import ceil, gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def label(m, n, x, y, A, B):
    return gcd(x, m), gcd(y, n), m % A, n % B


def fibres(x, y, A, B):
    g = gcd(x, y)
    p, q = y // g, x // g
    hist = [Counter() for _ in range(lcm(x, y))]
    for m, n in product(range(x), range(y)):
        j = (p * m - q * n) % len(hist)
        hist[j][label(m, n, x, y, A, B)] += 1
    assert all(sum(c.values()) == g for c in hist)
    return hist


def valuation(j, prime, cap):
    """The exponent truncated at cap, including j = 0."""
    d = 0
    while d < cap and j % prime == 0:
        d += 1
        j //= prime
    return d


def unit_key(j, primes):
    key = []
    for prime, e, k in primes:
        d = valuation(j, prime, e)
        unit = j // prime**d
        key.append((d, unit % prime**min(k, e - d)))
    return tuple(key)


def local_tests():
    cases = labels = states = matches = 0
    # Every prime divisor of lcm(x,y) for these ranges occurs in this list.
    primes = (2, 3, 5, 7, 11, 13, 17)
    for x, y in product(range(1, 19), repeat=2):
        period = lcm(x, y)
        for A in range(1, x + 1):
            if x % A:
                continue
            for B in range(1, y + 1):
                if y % B:
                    continue
                hist = fibres(x, y, A, B)
                cases += 1
                labels += x * y
                K = lcm(A, B)
                local = [(p, valuation(period, p, 20), valuation(K, p, 20))
                         for p in primes if period % p == 0]
                seen = {}
                for j, counts in enumerate(hist):
                    states += 1
                    key = unit_key(j, local)
                    if key in seen:
                        assert seen[key] == counts
                        matches += 1
                    else:
                        seen[key] = counts

    assert (cases, labels, states, matches) == (3364, 394384, 232268, 133375)
    print(f"PASS {cases} modulus choices, {labels} labels, "
          f"{states} fibres, {matches} shared-key comparisons")

    # At x = 45 and y = 48, the reduced relation is 16*m - 15*n = j.
    # Ordinary valuations and j mod 3 alone cannot distinguish these fibres.
    hist = fibres(45, 48, 3, 3)
    assert gcd(3, len(hist)) == gcd(-3, len(hist)) and 3 % 3 == -3 % 3
    assert hist[3] != hist[-3]
    assert unit_key(3, [(3, 2, 1)]) != unit_key(-3, [(3, 2, 1)])
    for j, expected in (
        (3, [(3, 3), (18, 19), (33, 35)]),
        (-3, [(12, 13), (27, 29), (42, 45)]),
    ):
        actual = [(m, (16 * m - j) // 15)
                  for m in range(45) if (16 * m - j) % 15 == 0]
        assert actual == expected
        assert Counter(label(m, n, 45, 48, 3, 3) for m, n in actual) == hist[j]


def lift_test(x, y, stats):
    N, M = 10, Q(5, 2)
    g = gcd(x, y)
    q, p = x // g, y // g
    A, B = gcd(x, 6), gcd(y, 10)
    direct, reconstructed = Counter(), Counter()
    for m in range(x):
        t = Q(N * m + 1, N * x)
        n = (y * t + Q(1, 2)) // 1
        u = N * (y * t - n)
        if m * y % x and -M <= u < M:
            direct[m, n, u, label(m, n, x, y, A, B)] += 1

    lo, hi = (-M * q - p) / N, (M * q - p) / N
    for j in range(ceil(lo), ceil(hi)):
        if not j:
            continue
        # Exclude every multiple of q, even when y/x exceeds N.
        if j % q == 0:
            assert Q(y, x) >= N - M
            stats["wrapped"] += g
            continue
        for m in range((pow(p, -1, q) * j) % q, x, q):
            n = (p * m - j) // q
            assert p * m - q * n == j
            u = Q(N * j + p, q)
            reconstructed[m, n, u, label(m, n, x, y, A, B)] += 1
            stats["lifts"] += 1
            stats["multiple"] += g > 1
    assert direct == reconstructed, (x, y, direct, reconstructed)
    stats["grids"] += 1
    if x >= 22 or y >= 22:
        return
    hist = fibres(x, y, A, B)
    for k in range(1 + lcm(A, B), min(len(hist), 60), lcm(A, B)):
        if gcd(k, len(hist)) == 1:
            for j in range(len(hist)):
                assert hist[j] == hist[k * j % len(hist)]
                stats["unit_tests"] += 1


def main():
    local_tests()
    stats = Counter()
    for x, y in product(range(1, 50), range(1, 54)):
        if x != y:
            lift_test(x, y, stats)
    for x, y in ((202, 100), (101, 2), (12, 225), (32, 316), (12, 119)):
        lift_test(x, y, stats)
    assert stats == dict(grids=2553, lifts=27345, multiple=8342,
                         wrapped=179, unit_tests=676550)
    print(f"PASS {stats['grids']} endpoint grids, {stats['lifts']} lifts, "
          f"{stats['unit_tests']} unit comparisons")


if __name__ == "__main__":
    main()
