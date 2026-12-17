"""Exact checks of the integer examples in the residual discrepancy article.

Run with Python 3.10+ and no external packages. The obstruction test bounds all
cuts of the displayed finite constructions by one common estimate. It does not
enumerate cuts, prove the limiting estimates or test a near-cover hypothesis.
"""

from fractions import Fraction as F
from math import gcd, floor, ceil
from itertools import combinations_with_replacement


def sidon(count):
    """A deterministic greedy realization using small offsets from the origin."""
    values = []
    sums = set()
    candidate = 0
    while len(values) < count:
        new = {candidate + x for x in values}
        new.add(2 * candidate)
        if sums.isdisjoint(new):
            values.append(candidate)
            sums.update(new)
        candidate += 1
    return values


def count_closed_hits(x, v, N):
    """All m modulo x such that N ||v (m+1/N)/x|| <= 1."""
    g = gcd(x, v)
    q = x // g
    shift = F(v, N * x)
    return g * (floor(q * (F(1, N) - shift))
                - ceil(q * (-F(1, N) - shift)) + 1)


def count_probe_window(x, y, N):
    """The nonzero labels of J=[-1/8,1/8) on the full x-grid."""
    g = gcd(x, y)
    h = F(x // g, 8 * N)
    return g * (ceil(h) - ceil(-h) - 1)


def signed_phase(t):
    return t - floor(t + F(1, 2))


def rounded_down(value, places):
    scaled = floor(value * 10 ** places)
    integer, fraction = divmod(scaled, 10 ** places)
    return f"{integer}.{fraction:0{places}d}"


def grid_checks():
    cases = 0
    for N in (4, 7, 10, 12):
        for x in range(1, 41):
            for y in range(1, 44):
                hit = probe = 0
                for m in range(x):
                    h = N * signed_phase(F(y * (N * m + 1), N * x))
                    hit += abs(h) <= 1
                    u = N * signed_phase(F(y * m, x))
                    probe += u != 0 and -F(1, 8) <= u < F(1, 8)
                assert hit == count_closed_hits(x, y, N)
                assert probe == count_probe_window(x, y, N)
                cases += 1
    print("Direct checks of the two grid counts", cases)


def obstruction(N):
    assert N % 100 == 0
    a = N // 100
    T = N ** 6
    z = 35 * a
    size_y = 15 * a
    S = tuple(T + v for v in sidon(26 * a))
    assert S[-1] <= T + N ** 4
    sums = [x + y for x, y in combinations_with_replacement(S, 2)]
    assert len(set(sums)) == len(sums)
    P = tuple(10 * T + 20 * N ** 4 + i for i in range(5 * a))
    fast = set(S) | {2 * y for y in S} | set(P)
    W = fast | set(range(1, z + 1))
    size_x = len(fast) - size_y
    assert (size_x, len(W), size_y + z) == (42 * a, 92 * a, N // 2)
    for y in S:
        for v in W - {y, 2 * y}:
            assert 40 * max(v, y) >= N ** 2 * gcd(v, y)
    bound = F(0)
    min_mark = F(1)
    for x in P:
        # Any possible X has size size_x, and all its other members are fast.
        blocks = sorted((count_closed_hits(x, v, N) for v in fast - {x}),
                        reverse=True)
        mark = 1 - F(sum(blocks[:size_x - 1]), x)
        assert mark > F(15, 100)
        min_mark = min(min_mark, mark)
        window = min(count_probe_window(x, y, N) for y in S)
        assert all(F(1, 4) + F(2 * y, x) <= F(3, 4) for y in S)
        bound += size_y * mark * F(window, x)
    # At most z(z+1)/2 slow avoidance intervals. Each fast group has
    # period <= 1/T and contributes at most one partial-period error per gap.
    blank = F(3, 10) * (1 - F(3 * len(S) + 2 * len(P), N))
    blank -= F((len(S) + len(P)) * z * (z + 1), 2 * T)
    assert bound / N > F(1, 4000)
    assert blank > F(359, 10000)
    print(f"N={N} |W|={len(W)} |S|={len(S)} |Y|={size_y} |P|={len(P)}",
          f"min mean >= {rounded_down(min_mark, 8)}",
          f"negative magnitude/N >= {rounded_down(bound/N, 9)}",
          f"avoidance >= {rounded_down(blank, 12)}")


def unit_digits():
    fibres = []
    for j in (3, -3):
        pairs = [(m, (16 * m - j) // 15) for m in range(45)
                 if (16 * m - j) % 15 == 0]
        fibres.append(pairs)
    assert fibres == [[(3, 3), (18, 19), (33, 35)],
                      [(12, 13), (27, 29), (42, 45)]]
    assert [[n % 3 for m, n in pairs if m % 9 == 0] for pairs in fibres] == [[1], [2]]
    print("Unit-digit example", fibres)


def flip():
    N, x, y, v = 10, 202, 100, 31
    results = []
    for m in (14, 6):
        t = F(N * m + 1, N * x)
        n = floor(t * y + F(1, 2))
        l = floor(t * v + F(1, 2))
        assert len({F(m, x) % 1, F(n, y) % 1, F(l, v) % 1}) == 3
        assert (gcd(m, x), gcd(n, y), m % 2, n % 2) == (2, 1, 0, 1)
        u = N * signed_phase(t * y)
        w = N * signed_phase(t * v)
        assert N * signed_phase(t * x) == 1
        results.append((m, n, u, w, int(abs(w) > 1)))
    assert results == [(14, 7, -F(20, 101), F(331, 202), 1),
                       (6, 3, F(20, 101), -F(129, 202), 0)]
    print("Matching and blocking example", results)


if __name__ == "__main__":
    grid_checks()
    for size in (100, 200, 300, 400):
        obstruction(size)
    unit_digits()
    flip()
