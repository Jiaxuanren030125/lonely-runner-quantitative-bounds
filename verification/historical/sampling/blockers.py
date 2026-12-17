"""Test the union of blockers, the smoothed jump identity and divisor matching.

B is the background, V the other exit rows and C their disjoint union.
The probe rows Y are disjoint from C. Here the kernel radius is 1 for
odd y and 3/4 for even y. The smoothing length is 1/3.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

stats = Counter()
M = Q(5, 2)
delta = Q(1, 3)


def near(z):
    return (z + Q(1, 2)) // 1


def den(m, x):
    """Reduced denominator of m/x."""
    return x // gcd(x, m)


def owner(rows, d):
    """Slowest representative of a centre with reduced denominator d."""
    return min((v for v in rows if v % d == 0), default=None)


def ends(N, rows):
    """Recover right endpoint owners from open gaps on the exact event grid."""
    grid = N * lcm(*rows)
    good = {}
    cuts = {0, grid}
    last = {}
    for x in rows:
        for m in range(x):
            t = (N * m + 1) * (grid // (N * x))
            cuts.update((t, ((N * m - 1) * (grid // (N * x))) % grid))
            last[t] = min((x, m), last.get(t, (x, m)))
    gaps = []
    cuts = sorted(cuts)
    for i, j in zip(cuts, cuts[1:]):
        u = i + j
        if all(min((u * v) % (2 * grid), (-u * v) % (2 * grid)) * N > 2 * grid
               for v in rows):
            good[last[i]] = Q(i, grid)
            gaps.append((Q(i, grid), Q(j, grid)))
    return good, gaps


def primitive(u, r, theta):
    sign = (u > 0) - (u < 0)
    kernel = min(abs(u), r) - r * min(abs(u), M) / M
    ramp = min(Q(1), max(Q(0), (abs(u) - theta) / delta))
    return -sign * kernel * ramp


def derivative(u, r, theta):
    """Derivative on an open piece of the smoothed quadratic."""
    v = abs(u)
    if v >= M or v <= theta:
        return Q(0)
    return -((int(v < r) - r / M) * min(Q(1), (v - theta) / delta)
             + (min(v, r) - r * v / M) * int(v < theta + delta) / delta)


def gate(y, n, Y, C, a):
    d = den(n, y)
    first = owner(C, d)
    return owner(Y, d) == y and (first is None or Q(y, first) < a)


def test(N, B, V, Y):
    C = B + V
    assert len(set(C + Y)) == len(C) + len(Y) <= N and 2 * M < N
    jB, gaps = ends(N, B)
    jC, _ = ends(N, C)
    jump = integral = net = base = actual = Q(0)
    for x in C:
        for m in range(x):
            t = Q(m * N + 1, N * x)
            slow = owner(C, den(m, x)) == x
            h = ((x, m) in jB if x in B else slow)
            j = (x, m) in jC
            assert not j or h
            # A hit beginning exactly at t blocks the outgoing arc.
            stops = []
            for v in C:
                a = N * (v * t - near(v * t))
                if abs(a) < 1 or a == -1 or (a == 1 and v < x):
                    stops.append(v)
            assert bool(stops) == (not j)
            for y in Y:
                r = Q(1) if y % 2 else Q(3, 4)
                n = near(y * t)
                u = N * (y * t - n)
                d = den(n, y)
                if owner(Y, d) != y or abs(u) >= M:
                    continue
                v0 = owner(C, d)
                theta = Q(y, v0) if v0 else Q(0)
                if (x, m) in jB:
                    jump += primitive(u, r, theta) / (N * y)
                if not h or m * y % x == 0 or theta >= abs(u):
                    continue
                wt = ((u > 0) - (u < 0)) * (min(abs(u), r) - r * abs(u) / M) / (N * y)
                base += wt
                actual += wt * j
                net += wt * bool(stops)
                stats["reads"] += 1
                if not stops:
                    continue
                stats["blocked"] += 1
                stats["multi"] += len(stops) > 1
                if not slow:
                    stats["same_x"] += 1
                    continue
                v = min(stops)
                k = near(v * t)
                assert v == owner(C, den(k, v))
                assert x not in B or v in V
                assert len({Q(m, x) % 1, Q(k, v) % 1, Q(n, y) % 1}) == 3
                stats["three_centres"] += 1
    assert base - actual == net
    stats["positive"] += net > 0
    stats["negative"] += net < 0

    # Exact midpoint integration on every linear piece of the derivative.
    for y in Y:
        r = Q(1) if y % 2 else Q(3, 4)
        for n in range(y + 1):
            d = den(n, y)
            if owner(Y, d) != y:
                continue
            v0 = owner(C, d)
            theta = Q(y, v0) if v0 else Q(0)
            if theta >= M:
                continue
            knots = {Q(0), r, M, theta, min(M, theta + delta)}
            for lo, hi in gaps:
                a, b = max(-M, N * (y * lo - n)), min(M, N * (y * hi - n))
                if b <= a:
                    continue
                c = sorted({a, b} | {z for z in knots | {-v for v in knots} if a < z < b})
                for l, u in zip(c, c[1:]):
                    integral += (u - l) * derivative((u + l) / 2, r, theta) / (N * y)
                    stats["cells"] += 1
        for n, a, p in product(range(y), (Q(1, 2), Q(1), Q(3, 2), M), (2, 3, 5, 6)):
            assert gate(y, p * n, Y, C, a) <= gate(y, n, Y, C, a)
            stats["monotone"] += 1
    assert integral == -2 * jump
    stats["nonzero"] += jump != 0
    stats["tables"] += 1


def hall():
    """Test all binary multiplicities on both sides of the divisors of 12."""
    D = [1, 2, 3, 4, 6, 12]
    parts = [tuple(x for j, x in enumerate(D) if mask >> j & 1)
             for mask in range(1 << len(D))]
    ups = [u for u in parts if all(b in u for a in u for b in D if b % a == 0)]
    for neg, pos in product(parts, repeat=2):
        deficit = max(len(set(neg) & set(u)) - len(set(pos) & set(u)) for u in ups)
        used = {}

        def augment(x, seen):
            for y in pos:
                if y % x or y in seen:
                    continue
                seen.add(y)
                if y not in used or augment(used[y], seen):
                    used[y] = x
                    return 1
            return 0

        assert sum(augment(x, set()) for x in neg) == len(neg) - deficit
        stats["matching"] += 1


def main():
    for selected in combinations(range(1, 9), 5):
        for Y in combinations(selected, 2):
            C = tuple(x for x in selected if x not in Y)
            for V in combinations(C, 1):
                B = tuple(x for x in C if x not in V)
                test(8, B, V, Y)
    test(10, (202,), (31,), (100,))
    test(10, (1, 4), (8,), (9, 17))
    test(11, (7, 11, 13), (3, 5, 9), (2, 4, 8, 12))
    hall()
    assert stats == dict(
        blocked=2229, cells=66824, matching=4096, monotone=244352, multi=13,
        negative=790, nonzero=1655, positive=68, reads=12996, same_x=240,
        tables=1683, three_centres=1989,
    )
    print(f"PASS {stats['tables']} tables, {stats['cells']} integral pieces, "
          f"{stats['blocked']} blocked records, {stats['matching']} matching cases")


if __name__ == "__main__":
    main()
