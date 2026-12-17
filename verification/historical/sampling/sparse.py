"""Enumerate the signed blocker statistic Xi on finite subsets.

For each record (w, R, Q), the contribution is w if a query set misses R
and meets Q. All assignments of centres are frozen on the full tables.
The last experiment uses abstract labels, including label 0.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import factorial, gcd, lcm
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

stats = Counter()
M = F(5, 2)


def near(z):
    return (z + F(1, 2)) // 1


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
            good[last[i]] = F(i, grid)
            gaps.append((F(i, grid), F(j, grid)))
    return good, gaps


def high(a, b, N, D):
    return max(a, b) > N * D * gcd(a, b)


def real_records(N, B, V, Y, D=1, delta=F(1, 32)):
    """Use all C for exits, all Y for probes and radius parameter r_y = 1."""
    C = B + V
    assert 2 * M < N and len(C + Y) == len(set(C + Y)) <= N
    jB, _ = ends(N, B)
    jC, _ = ends(N, C)
    records = []
    for x in C:
        for m in range(x):
            if owner(C, den(m, x)) != x:
                continue
            t = F(m * N + 1, N * x)
            idx = {v: near(v * t) for v in C}
            phase = {v: N * (v * t - idx[v]) for v in C}
            R = frozenset(
                v for v in B if x in B and v != x and
                (-1 <= phase[v] < 1 or (phase[v] == 1 and v < x))
            )
            assert (not R) == ((x, m) in jB if x in B else True)
            for y in Y:
                if not high(x, y, N, D) or m * y % x == 0:
                    continue
                n = near(y * t)
                d = den(n, y)
                if owner(Y, d) != y:
                    continue
                v0 = owner(C, d)
                theta = F(y, v0) if v0 else F(0)
                u = N * (y * t - n)
                if not theta + delta <= abs(u) <= M - delta:
                    continue
                Q = frozenset(
                    v for v in C if v != x and (x in V or v in V)
                    and high(x, v, N, D) and high(v, y, N, D)
                    and abs(phase[v]) <= 1 - delta and owner(C, den(idx[v], v)) == v
                    and len({F(m, x) % 1, F(n, y) % 1, F(idx[v], v) % 1}) == 3
                )
                assert not R & Q
                h = (x, m) in jB if x in B else True
                assert bool(Q and not R) == bool(Q and h and (x, m) not in jC)
                w = (1 if u > 0 else -1) * (min(1, abs(u)) - abs(u) / M) / (N * y)
                records.append((w, R, Q))
                stats["records"] += 1
                stats["with_Q"] += bool(Q)
                stats["both"] += bool(Q and R)
                stats["two_Q"] += len(Q) >= 2
    return records


def xi(rows, E):
    return sum((w for w, R, Q in rows if not R & E and Q & E), F(0))


def poly(rows, z):
    return sum((w * z**len(R) * (1 - z**len(Q)) for w, R, Q in rows), F(0))


def subsets(C):
    return [frozenset(E) for i in range(len(C) + 1) for E in combinations(C, i)]


def finite(C, rows):
    X = {E: xi(rows, E) for E in subsets(C)}
    bound = sum(abs(w) for w, R, Q in rows)
    infl = {v: sum(abs(w) for w, R, Q in rows if v in R | Q) for v in C}
    assert poly(rows, F(0)) == X[frozenset(C)]
    assert poly(rows, F(1)) == 0
    for E in X:
        for v in C:
            assert abs(X[E] - X[E ^ {v}]) <= infl[v]
            stats["changes"] += 1
    for p in (F(1, 2), F(1, 3), F(2, 5), F(1, 7)):
        probs = {E: p**len(E) * (1 - p)**(len(C) - len(E)) for E in X}
        mean = sum(X[E] * probs[E] for E in X)
        var = sum((X[E] - mean)**2 * probs[E] for E in X)
        assert sum(probs.values()) == 1 and mean == poly(rows, 1 - p)
        assert 0 <= var <= 4 * bound * max(infl.values())
        stats["means_vars"] += 1
    stats["systems"] += 1
    stats["nonzero_full"] += bool(X[frozenset(C)])
    return X


def reversal():
    """The full statistic is positive but the mean for p = 1/10 is negative."""
    C = (11, 25, 13)
    rows = real_records(8, C[:2], C[2:], (41,))
    expected = [
        (F(27, 18040), (), (13,)),
        (F(-9, 18040), (25,), (13,)),
        (F(51, 41000), (), (13,)),
        (F(-9, 8200), (), (13,)),
        (F(-3, 21320), (), (25,)),
        (F(-7, 4264), (), (25,)),
        (F(3, 21320), (), (25,)),
    ]
    assert [(w, tuple(R), tuple(Q)) for w, R, Q in rows if Q] == expected
    X = finite(C, rows)
    for z in (F(0), F(1, 2), F(9, 10), F(1), F(8, 2925)):
        direct = sum(v * (1 - z)**len(E) * z**(3 - len(E)) for E, v in X.items())
        assert direct == poly(rows, z) == (1 - z) * (F(1, 732875) - F(9, 18040) * z)
    assert poly(rows, F(9, 10)) == F(-5249, 117260000)
    assert poly(rows, F(0)) == F(1, 732875)
    assert all(v % 2 for v in C + (41,))
    print(f"PASS full value {poly(rows, F(0))}, mean at p = 1/10 {poly(rows, F(9, 10))}")
    stats["actual_tables"] += 1


def fixed_size():
    """Check the marginal law of every prescribed block of the permutation."""
    C = (0, 1, 2, 3, 4, 5)
    rows = [
        (F(3), frozenset(), frozenset([0])),
        (F(-2), frozenset(), frozenset([1, 2])),
        (F(2), frozenset([0, 2]), frozenset([3, 4])),
    ]
    X = finite(C, rows)
    assert poly(rows[:2], 0) > 0 and poly(rows[:2], F(4, 5)) < 0
    for r in (2, 4, 6):
        for s in (-r**4, -1, 0, 1, r**4):
            a = [0]
            c = F(0)
            for k in range(r):
                p = F(1, r) + (-1)**k * F(s, r**6)
                c += p
                a.append(int(len(C) * c))
                assert abs(a[-1] - a[-2] - p * len(C)) <= 1
            assert a[-1] == len(C)
            bins = [Counter() for _ in range(r)]
            for order in permutations(C):
                for k in range(r):
                    E = frozenset(order[a[k]:a[k + 1]])
                    bins[k][E] += 1
                stats["permutations"] += 1
            for k, H in enumerate(bins):
                size = a[k + 1] - a[k]
                assert set(H) == {E for E in X if len(E) == size}
                assert set(H.values()) == {factorial(size) * factorial(len(C) - size)}
                stats["marginals"] += 1


def main():
    rng = Random(18075)
    for N in (8, 11):
        for _ in range(30):
            table = rng.sample(range(1, 115), 8)
            B, V, Y = table[:3], table[3:5], table[5:]
            finite(B + V, real_records(N, B, V, Y))
            stats["actual_tables"] += 1
    finite([202, 31], real_records(10, [202], [31], [100]))
    stats["actual_tables"] += 1
    reversal()
    fixed_size()
    assert stats == dict(
        actual_tables=62, both=1440, changes=10016, marginals=60, means_vars=252,
        nonzero_full=63, permutations=10800, records=21309, systems=63,
        two_Q=1730, with_Q=8933,
    )
    print(f"PASS {stats['actual_tables']} speed tables, {stats['records']} records, "
          f"{stats['means_vars']} moment checks, {stats['permutations']} permutation trials")


if __name__ == "__main__":
    main()
