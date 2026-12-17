"""Compare exact time and subset averages for two signed probe statistics.

At each time every hit row counts, including rows with the same centre.
H_i contains all neighbours of i with reduced height at most D, including i.
The retained set E is a subset of the remaining rows. The statistics use
avoidance and max(number of hits - 1, 0), respectively.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

TABLES = (
    (1, 2, 3, 4),
    (2, 4, 7, 9, 13),
    (3, 5, 8, 10, 17),
    (11, 13, 17, 19, 23),
    (6, 10, 15, 21, 35),
)


def height(x, y):
    return max(x, y) // gcd(x, y)


def cells(rows, N):
    """Return the full distribution of hit sets under uniform time."""
    den = N * lcm(*rows)
    points = {0, den}
    for v in rows:
        for j in range(v):
            for sign in (-1, 1):
                points.add(((N * j + sign) * (den // (N * v))) % den)
    points = sorted(points)
    hist = Counter()
    for a, b in zip(points, points[1:]):
        active = frozenset(
            v for v in rows if abs(((a + b) * v + den) % (2 * den) - den) * N <= 2 * den
        )
        hist[active] += b - a
    assert sum(hist.values()) == den
    return {s: Q(m, den) for s, m in hist.items()}


def powerset(rows):
    return [frozenset(s) for k in range(len(rows) + 1)
            for s in combinations(sorted(rows), k)]


def check_neighbours(N, W, hist, H):
    """Test the derivative inequality for every nonempty remaining set I."""
    checks = 0
    mu = Q(2, N)
    for I in powerset(W)[1:]:
        A = W - I
        for z in (Q(0), Q(2, 5), Q(1)):
            lhs = sum(
                t * ((i in s) - mu) * z**len(s & (I - H[i]))
                for i in I for s, t in hist.items() if not s & (A - H[i])
            )
            rhs = Q(0)
            for s, t in hist.items():
                if not s & A:
                    k = len(s & I)
                    derivative = k * z**(k - 1) if k else 0
                    rhs += t * (derivative - len(I) * mu * z**k)
            cost = Q(4 * max(map(len, H.values())), N)
            assert lhs >= rhs - cost
            checks += 1
    return checks


def check_subset_law(N, i, V, D, hist, cov):
    """Compare both means, the linear correction and three variances."""
    mu = Q(2, N)
    p = {v: Q(v % 4 + 1, 7) for v in V}
    U = sum(N * t * ((i in s) - mu) * prod(1 - p[v] for v in V & s)
            for s, t in hist.items())
    T = U + N * sum(p[v] * cov[i, v] for v in V)
    mass = mean_a = mean_b = aa = bb = diff_sq = Q(0)
    count = 0
    for E in powerset(V):
        weight = prod(p[v] if v in E else 1 - p[v] for v in V)
        a = sum(N * t * ((i in s) - mu) for s, t in hist.items() if not s & E)
        b = sum(N * t * ((i in s) - mu) * max(0, len(s & E) - 1)
                for s, t in hist.items())
        assert b - a == N * sum(cov[i, v] for v in E)
        mass += weight
        mean_a += weight * a
        mean_b += weight * b
        aa += weight * a * a
        bb += weight * b * b
        diff_sq += weight * (b - a)**2
        count += 1
    assert mass == 1 and (mean_a, mean_b) == (U, T)
    var_a = aa - U**2
    var_b = bb - T**2
    var_diff = diff_sq - (T - U)**2
    assert var_diff == sum(p[v] * (1 - p[v]) * (N * cov[i, v])**2 for v in V)
    assert 0 <= var_diff <= Q(16 * len(V), D**2)
    assert 0 <= var_a <= 4 * (Q(8, N) + Q(2, D))
    assert 0 <= var_b <= 2 * (var_a + var_diff)
    return count


def main():
    tables = pairs = diagonal = inequalities = probes = subsets = 0
    for N in (5, 9, 14):
        for rows in TABLES:
            tables += 1
            W, mu = frozenset(rows), Q(2, N)
            hist = cells(W, N)
            for i in W:
                assert sum(t for s, t in hist.items() if i in s) == mu
            cov = {
                (x, y): sum(t for s, t in hist.items() if x in s and y in s) - mu**2
                for x in W for y in W
            }
            for (x, y), c in cov.items():
                assert abs(c) <= Q(4, N * height(x, y))
                diagonal += x == y
                pairs += 1
            for D in (1, 2, 4):
                H = {i: frozenset(v for v in W if height(i, v) <= D) for i in W}
                assert all(i in H[i] and len(H[i]) <= D**2 for i in W)
                inequalities += check_neighbours(N, W, hist, H)
                for i in W:
                    subsets += check_subset_law(N, i, W - H[i], D, hist, cov)
                    probes += 1

    assert (tables, pairs, diagonal, inequalities, probes) == (15, 348, 72, 3753, 216)
    print(f"PASS {tables} tables, {pairs} covariance entries including {diagonal} diagonal, "
          f"{inequalities} inequalities, {probes} probe laws, {subsets} subsets")


if __name__ == "__main__":
    main()
