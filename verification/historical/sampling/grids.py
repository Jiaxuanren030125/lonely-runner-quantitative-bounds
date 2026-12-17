"""Exact multiplicities of translated endpoint phases.

At t = (m + 1/N)/x write 1/N + d*t = s + u/N with s the nearest
integer. The first test groups m by the reduced denominator of s/d.
The second test also reads 1/N + h*t = l + w/N and requires d*l = h*s.
All comparisons use integers. Both edges of each phase window are included.
"""

from collections import Counter
from itertools import permutations
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def endpoint(N, x, d, m):
    """Return s and x*u. A tie goes to the larger integer."""
    numerator = x + d * (m * N + 1)
    s = (2 * numerator + N * x) // (2 * N * x)
    return s, numerator - s * N * x


def grouped_grid(N, x, d):
    direct = Counter()
    grouped = Counter()
    for m in range(x):
        s, xu = endpoint(N, x, d, m)
        if abs(xu) <= 3 * x:
            q = abs(d) // gcd(s, d)
            direct[q, xu] += 1

    for q in range(1, abs(d) + 1):
        if d % q:
            continue
        for i in range(q):
            if gcd(i, q) != 1:
                continue
            base = x * i // q
            # |u-1| <= 4 gives |k+1/N-x*i/q| <= 4*x/(N*|d|).
            reach = 4 * x // (N * abs(d)) + 3
            for k in range(base - reach, base + reach + 1):
                xu = x + d * (N * k + 1) - (d // q) * (N * x * i)
                if abs(xu) <= 3 * x:
                    grouped[q, xu] += 1
    assert direct == grouped, (N, x, d, direct - grouped, grouped - direct)
    return sum(direct.values())


def parallel_grid(N, x, d, h, phi):
    """Retain nonzero Delta after the parallelism test, before any height cut."""
    direct = Counter()
    counted = Counter()
    for m in range(x):
        s, xu = endpoint(N, x, d, m)
        ell, xw = endpoint(N, x, h, m)
        if abs(xu) > 3 * x or 8 * abs(xw) > 7 * x or d * ell != h * s:
            continue
        q = abs(d) // gcd(s, d)
        assert q * s % d == 0 and h % q == 0
        delta = q * m - x * (q * s // d)
        # On this finite domain, |d| < x and N >= 8.
        assert (delta == 0) == (m * (x + d) % x == 0)
        if delta:
            direct[q, delta, xu, xw] += 1

    for q in range(1, gcd(d, h) + 1):
        if d % q or h % q:
            continue
        g = gcd(x, q)
        bound = q * (4 * x + abs(d)) // (N * abs(d))
        for delta in range(-bound, bound + 1):
            if not delta or delta % g or gcd(delta // g, q // g) != 1:
                continue
            xu, xw = (x + j + (j // q) * N * delta for j in (d, h))
            if abs(xu) <= 3 * x and 8 * abs(xw) <= 7 * x:
                assert phi[q] % phi[q // g] == 0
                counted[q, delta, xu, xw] += phi[q] // phi[q // g]
    assert direct == counted, (N, x, d, h, direct - counted, counted - direct)
    return sum(direct.values()), sum(v > 1 for v in direct.values())


def main():
    cases = points = 0
    for N in (8, 14, 22, 30):
        for x in range(7, 103):
            for d in range(-min(x - 1, 22), 23):
                if d:
                    points += grouped_grid(N, x, d)
                    cases += 1
    assert (cases, points) == (16352, 379951)
    print(f"PASS {cases} single-offset cases, {points} points")

    phi = {q: sum(gcd(i, q) == 1 for i in range(q)) for q in range(1, 13)}
    offsets = [i for i in range(-12, 13) if i]
    cases = points = repeated = 0
    for N in (8, 22):
        for x in range(13, 77):
            for d, h in permutations(offsets, 2):
                count, many = parallel_grid(N, x, d, h, phi)
                cases += 1
                points += count
                repeated += many
    assert (cases, points, repeated) == (70656, 94747, 3402)
    print(f"PASS {cases} parallel cases, {points} lifts, {repeated} repeated keys")


if __name__ == "__main__":
    main()
