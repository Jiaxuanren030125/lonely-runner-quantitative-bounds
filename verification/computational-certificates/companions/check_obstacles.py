"""Small exact checks for Current Bottlenecks. Run with Python 3.10+.

Each check uses only integers and rational numbers. No proof of a
limiting statement, search over unrestricted tables or random run occurs.
"""

from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd, isqrt


def near(t):
    return (t + F(1, 2)) // 1


def dist(t):
    return abs(t - near(t))


def height(x, y):
    return max(x, y) // gcd(x, y)


def owner(rows, d):
    return min((v for v in rows if v % d == 0), default=None)


def check_lifts():
    N, x, y, j = 8, 15, 21, 1
    q, p = x // gcd(x, y), y // gcd(x, y)
    lifts = []
    for m in range(x):
        t = F(N * m + 1, N * x)
        n = near(y * t)
        if p * m - q * n != j:
            continue
        assert N * (y * t - n) == F(N * j, q) + F(y, x)
        lifts.append((m, n, F(n, y).denominator))
    assert lifts == [(3, 4, 21), (8, 11, 21), (13, 18, 7)]
    return len(lifts)


def check_xi():
    N, y, M, delta = 8, 41, F(5, 2), F(1, 32)
    base, residual = {11, 25}, {13}
    C = base | residual
    records = []
    for x in sorted(C):
        assert height(x, y) > N
        for m in range(x):
            if m * y % x == 0 or owner(C, F(m, x).denominator) != x:
                continue
            t = F(N * m + 1, N * x)
            n = near(y * t)
            u = N * (y * t - n)
            if not delta <= abs(u) <= M - delta:
                continue
            c = owner(C, F(n, y).denominator)
            if abs(u) < (F(y, c) if c else 0) + delta:
                continue
            Q, R = set(), set()
            for v in C - {x}:
                l = near(v * t)
                phase = N * (v * t - l)
                if x in base and v in base:
                    if -1 <= phase < 1 or (phase == 1 and v < x):
                        R.add(v)
                    continue
                if min(height(x, v), height(y, v)) <= N:
                    continue
                if abs(phase) > 1 - delta:
                    continue
                centres = {z % 1 for z in (F(m, x), F(n, y), F(l, v))}
                if len(centres) == 3 and owner(C, F(l, v).denominator) == v:
                    Q.add(v)
            if Q:
                sign = 1 if u > 0 else -1
                w = sign * (min(abs(u), 1) - min(abs(u), M) / M) / (N * y)
                records.append((x, m, n, u, R, Q, w))

    expected = [
        (11, 5, 19, F(9, 11), set(), {13}, F(27, 18040)),
        (11, 10, 38, F(-23, 11), {25}, {13}, F(-9, 18040)),
        (25, 17, 28, F(17, 25), set(), {13}, F(51, 41000)),
        (25, 23, 38, F(-3, 5), set(), {13}, F(-9, 8200)),
        (13, 2, 7, F(-31, 13), set(), {25}, F(-3, 21320)),
        (13, 3, 10, F(-15, 13), set(), {25}, F(-7, 4264)),
        (13, 4, 13, F(1, 13), set(), {25}, F(3, 21320)),
    ]
    assert records == sorted(expected)
    samples = []
    for k in range(len(C) + 1):
        total = F(0)
        for choice in combinations(C, k):
            E = set(choice)
            value = sum((w for *_, R, Q, w in records if E & Q and not E & R), F(0))
            samples.append((k, value))
            total += value
        formula = sum(
            w * (comb(len(C - R), k) - comb(len(C - (R | Q)), k))
            for *_, R, Q, w in records
        )
        assert total == formula
    for j in range(11):
        p = F(j, 10)
        z = 1 - p
        direct = sum(v * p**k * z**(len(C) - k) for k, v in samples)
        poly = sum(w * (z**len(R) - z**len(Q | R)) for *_, R, Q, w in records)
        assert direct == poly == p * (F(1, 732875) - F(9, 18040) * z)
        if j == 1:
            assert direct < 0
        if j == 10:
            assert direct > 0
    return len(records), len(samples)


def check_grids():
    count, lifts = 0, 0
    for p in (3, 5, 7):
        for q in (3, 5, 7):
            D = p * q
            N = 2 * D - 1
            L = 4 * D**2 + 1
            h = p + q - 2
            speeds = []
            targets = [(0, F(1, 2))] * (N - 1 - h)
            targets += [(q, F(-j, p)) for j in range(2, p)]
            targets += [(1, -F(2 * a * p + 1, 2 * D)) for a in range(q)]
            for b, theta in targets:
                u = b + D * (((near(L * theta) - b) * pow(D, -1, L)) % L)
                if u % 2 == 0:
                    u += L * D
                while u in speeds:
                    u += 2 * D * L
                assert u > 0 and u % 2 == 1 and dist(F(u, L) - theta) <= F(1, 2 * L)
                speeds.append(u)
            assert len(set(speeds)) == N - 1 and gcd(*speeds) == 1
            assert gcd(*speeds[:2]) == D and sum(v % D != 0 for v in speeds) == h
            assert 2 * h <= N - 1
            for d in range(2, D + 1):
                if D % d:
                    continue
                for k in range(d):
                    t = F(1, L) + F(k, d)
                    phases = [(v, N * dist(v * t)) for v in speeds]
                    assert all(z > 1 for v, z in phases if v % d == 0)
                    assert sum(z < 1 for v, z in phases if v % d != 0) == 1
                    lifts += 1
            count += 1
    return count, lifts


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


def check_layers(s):
    """Produce a rational dual vector by its two integer inner products."""
    N = 4 * s**2
    b1, b2 = (s, 1, s + 1), (0, s, s + 1)
    b = s**5 // 1000
    v = tuple((b + 1) * x + b * y for x, y in zip(b1, b2))
    m = tuple(x + y for x, y in zip(b1, b2))
    h = cross(b1, b2)
    assert cross(v, m) == h == (1 - s**2, -s * (s + 1), s**2)
    assert gcd(*h) == 1 and sum(map(abs, h)) < N
    H2, R2 = dot(h, h), dot(v, v)
    A2 = F(R2, H2 * N**2)
    last = isqrt((3 * A2) // 1)
    assert len(set(v)) == 3 and 2 * (last + 3) < N
    assert 16 * min(v)**2 > R2
    speeds = []
    for d in range(1, last + 1):
        # Round to the required residue, then certify the exact inequalities.
        def inner(direction, residue):
            mid = F(3 * d * dot(direction, v), 320 * isqrt(R2))
            mid += F(17 * dot(direction, cross(h, v)), 24 * N * H2)
            return residue + d * near((mid - residue) / d)

        z1, z2 = inner(b1, -b), inner(b2, b + 1)
        zv, zm = (b + 1) * z1 + b * z2, z1 + z2
        assert zv % d == 0 and (zm - 1) % d == 0
        u = zv // d
        assert u > 0 and (80 * u)**2 <= R2 <= (160 * u)**2
        ratio = N * (zm - F(zv * dot(m, v), R2))
        assert F(2, 3) <= ratio <= F(3, 4)
        assert F(zv**2, R2) + ratio**2 * A2 < A2
        speeds.append(u)
    assert len(set(speeds) | set(v)) == last + 3
    checked = 0
    for k in range(1, isqrt(A2 // 4) + 1):
        t = F(k * dot(m, v), R2)
        assert all(abs(t * x - k * a) * N <= 1 for x, a in zip(v, m))
        hits = [d for d, u in enumerate(speeds, 1) if N * dist(u * t) <= 1]
        assert hits == [k]
        checked += 1
    assert checked > 0
    return N, last, checked



def check_denominators():
    # A finite illustration of the construction with fixed L=2, K=5.
    N, H, L, X = 997, 30, 2, 5 * 997 // 4
    J = 2 * H
    Q = (N - 1) * J + 1
    t = F(J, Q)
    rows = {d * H for d in range(1, X // L + 1)}
    rows.update(q for q in range(1, X + 1) if gcd(q, H) == 1)
    rows.add(N * H)
    rows = {s if N * dist(s * t) > 1 else J * s for s in rows}
    assert all(any(s % q == 0 for s in rows) for q in range(1, X + 1))
    count = len(rows)
    assert count < N - 1
    for i in range(1, N - 1):
        if len(rows) == N - 1:
            break
        rows.add(i)
    assert len(rows) == N - 1 and gcd(*rows) == 1
    assert min(dist(s * t) for s in rows) >= F(J, Q) > F(1, N)
    return count, X


def check_small_tables():
    tables = 0
    for N in range(2, 10):
        for speeds in combinations(range(1, N + 3), N - 1):
            success = False
            for v in speeds:
                for j in range(v):
                    for sign in (-1, 1):
                        z, mod = N * j + sign, N * v
                        good = all(v <= (u * z) % mod <= mod - v for u in speeds)
                        assert good == (min(dist(F(z * u, mod)) for u in speeds) >= F(1, N))
                        success |= good
            assert success
            tables += 1
    return tables


def check_cost_one():
    count = 0
    h, a = (2, 1, -1), (1, 1, 0)
    assert dot(a, a) - F(dot(a, h)**2, dot(h, h)) == F(1, 2)
    for N in (4, 10, 100, 10**4):
        for s in (4 * N, N**3, N**7):
            triple, u = (s, s + 1, 3 * s + 1), 2 * s + 1
            assert dot(h, triple) == 0 and dot(a, triple) == u
            assert all(gcd(u, v) == 1 for v in triple)
            rows = triple + (u,)
            labels = tuple(near(F(v, s)) for v in rows)
            assert labels == (1, 1, 3, 2)
            assert len({F(m, v) for m, v in zip(labels, rows)}) == 4
            assert all(N * dist(F(v, s)) < 1 for v in rows)
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization so that assertions remain enabled.")
    print("Cost-one examples", check_cost_one())
    print("Layer examples (N, fourth rows, tested positive layer midpoints)")
    for s in (250, 500):
        print(check_layers(s))
    print("Label lifts", check_lifts())
    print("Signed union (contributing records, subsets)", check_xi())
    print("Grid examples (tables, lifted times)", check_grids())
    print("Short denominators (blocking rows, denominator cutoff)", check_denominators())
    print("Boundary scan (tables)", check_small_tables())
    print("All finite checks passed.")

