"""Finite stress tests for the whole-table pair implication.

Run with Python 3.10 or later. Only the standard library is needed.
All comparisons are exact. There is no random input or file access.
These finite tests do not prove the asymptotic implication.
"""

from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, gcd, lcm, prod


def check(condition, *details):
    if not condition:
        raise AssertionError(details)


def height(x, y):
    return max(x, y) // gcd(x, y)


def low(value, N):
    """The strict test value < N^(357/125), including rational N."""
    return value**125 * N.denominator**357 < N.numerator**357


def cutoff(N):
    a, b = 1, (int(N) + 1) ** 3
    while a + 1 < b:
        c = (a + b) // 2
        if low(c, N):
            a = c
        else:
            b = c
    check(low(b - 1, N) and not low(b, N), N, b)
    return b


def pair_count(rows, N):
    return 2 * sum(low(height(x, y), N) for x, y in combinations(rows, 2))


def sweep(rows, N):
    """Merge all actual intervals, without division by the common gcd.

    Return the strictly avoiding measure and existence of a time
    attaining at least the threshold, even at a single touching point.
    """
    check(N > 2 and 1 <= len(rows) <= N and len(rows) == len(set(rows)))
    p, d = N.numerator, N.denominator
    L = lcm(*rows)
    T = p * L
    arcs = []
    for v in rows:
        center_step = p * (L // v)
        radius = d * (L // v)
        for c in range(0, T + 1, center_step):
            arcs.append((max(0, c - radius), min(T, c + radius)))
    right = uncovered = 0
    weak = False
    for a, b in sorted(arcs):
        if a >= right and a > 0:
            weak = True
            uncovered += a - right
        right = max(right, b)
    check(right == T)
    return F(uncovered, T), weak


def pair_measure(x, y, N):
    """Compute the two-row measure by summing a trapezoid on a grid."""
    g = gcd(x, y)
    a, b = sorted((x // g, y // g))

    def tail(u):
        m = u // N
        return m * u - N * (m * (m + 1) // 2)

    intersection = (2 * a + 2 * (tail(a + b) - tail(b - a))) / (N * a * b)
    return 1 - F(4) / N + intersection


def threshold_checks():
    count = 0
    for base in (2, 3):
        N0, L0 = base**125, base**357
        for shift in (-1, 0, 1):
            N = N0 + F(shift, 2)
            for delta in (-1, 0, 1):
                L = L0 + delta
                is_low = shift > 0 or (shift == 0 and delta < 0)
                for g in (1, 2**256 * 3**200 * 5**91):
                    x, y = g, g * L
                    check(pair_count((x, y), N) == 2 * is_low, base, shift, delta)
                    measure = pair_measure(x, y, N)
                    check(measure == pair_measure(1, L, N) and 0 < measure < 1)
                    count += 1
    return count


def all_subsets(rows, N):
    """Compute lengths and weak endpoint counts by subset summation.

    A mask at a cell midpoint records its closed hits. A mask at an
    endpoint records its strict hits. For a selected set S we sum over
    all masks contained in the complement of S.
    """
    p, d = N.numerator, N.denominator
    L = lcm(*rows)
    T, radius = p * L, d * L
    points = {0, T}
    for v in rows:
        step, width = p * (L // v), d * (L // v)
        for c in range(0, T, step):
            points.add(c + width)
            points.add(c + step - width)
    points = sorted(points)
    M = 1 << len(rows)
    lengths, ends = [0] * M, [0] * M
    for left, right in zip(points, points[1:]):
        midpoint_mask = endpoint_mask = 0
        for i, v in enumerate(rows):
            z = (left + right) * v % (2 * T)
            if min(z, 2 * T - z) <= 2 * radius:
                midpoint_mask |= 1 << i
            y = left * v % T
            if min(y, T - y) < radius:
                endpoint_mask |= 1 << i
        lengths[midpoint_mask] += right - left
        ends[endpoint_mask] += 1
    for i in range(len(rows)):
        bit = 1 << i
        for start in range(0, M, 2 * bit):
            for j in range(start, start + bit):
                lengths[j + bit] += lengths[j]
                ends[j + bit] += ends[j]
    check(lengths[-1] == T and ends[-1] == len(points) - 1)
    return T, lengths, ends


def exhaustive(N):
    h = cutoff(N)
    rows = (*range(1, 7), *range(h - 2, h + 4), *range(2 * h - 2, 2 * h + 2))
    check(len(set(rows)) == 16)
    T, lengths, ends = all_subsets(rows, N)
    p, d = N.numerator, N.denominator
    full = (1 << len(rows)) - 1
    neighbours = [0] * len(rows)
    for j, i in combinations(range(len(rows)), 2):
        x, y = rows[i], rows[j]
        if height(x, y) < h:
            neighbours[i] |= 1 << j
        index = full ^ (1 << i) ^ (1 << j)
        check(F(lengths[index], T) == pair_measure(x, y, N), x, y, N)
    counts = [0] * (full + 1)
    total = zero_pairs = zero_measure = equality_only = tight = 0
    joint_zeros = []
    best = best_free = None
    for mask in range(1, full + 1):
        n = mask.bit_count()
        if n > int(N):
            continue
        total += 1
        i = mask.bit_length() - 1
        prev = mask ^ (1 << i)
        P = counts[mask] = counts[prev] + 2 * (neighbours[i] & prev).bit_count()
        complement = full ^ mask
        value = lengths[complement]
        weak = ends[complement] > 0
        check(P <= n * (n - 1) and not P % 2)
        check(p * value >= (p - 2 * d * n) * T and (weak or not value))
        if value == 0:
            zero_measure += 1
            equality_only += int(weak)
            if n + 1 == N:
                check(weak, N, mask)
                tight += 1
        if P == 0:
            zero_pairs += 1
            if value == 0:
                joint_zeros.append(mask)
            if best_free is None or value < best_free[0]:
                best_free = value, mask
        objective = max(value * p**2, P * d**2 * T)
        if best is None or objective < best[0]:
            best = objective, mask
    check(total == sum(comb(16, n) for n in range(1, int(N) + 1)))

    def validate(mask):
        selected = tuple(v for i, v in enumerate(rows) if (mask >> i) & 1)
        actual, weak = sweep(selected, N)
        check(actual == F(lengths[full ^ mask], T))
        check(weak == bool(ends[full ^ mask]))
        P = pair_count(selected, N)
        check(P == counts[mask])
        return selected, actual, P

    S, G, P = validate(best[1])
    U, G0, P0 = validate(best_free[1])
    joint_records = []
    for mask in joint_zeros:
        rows_zero, G_zero, P_zero = validate(mask)
        check(G_zero == P_zero == 0)
        joint_records.append((rows_zero, bool(ends[full ^ mask])))
    check(P0 == 0 and G0 == F(best_free[0], T))
    minimum = F(best[0], T * p**2)
    check(minimum == max(G, F(P) / N**2))
    frequencies = (total, zero_pairs, zero_measure, equality_only, tight, len(joint_zeros))
    return frequencies, (minimum, S, G, P), (G0, U), joint_records


def consecutive_checks():
    count = 0
    for m in range(3, 17):
        N = F(m)
        for scale in (1, 6, 30):
            for n in (m - 2, m - 1, m):
                rows = tuple(scale * j for j in range(1, n + 1))
                G, weak = sweep(rows, N)
                check((G > 0) == (n == m - 2) and weak == (n <= m - 1))
                check((G, weak) == sweep(tuple(range(1, n + 1)), N))
                check(pair_count(rows, N) == n * (n - 1))
                count += 1
    return count


def independent_rotation(n):
    """Exact integration in the free phase and rotation, for N=n.

    Breaks occur when two centers coincide or their distance reaches
    the full arc length. Between breaks the uncovered length is affine.
    """
    breaks = {F(0), F(1)}
    width = F(2, n)
    for j in range(1, n):
        for k in range(j + 1):
            for delta in (-width, F(0), width):
                u = (k + delta) / j
                if 0 < u < 1:
                    breaks.add(u)
    nodes = sorted(breaks)
    integral = F(0)
    for a, b in zip(nodes, nodes[1:]):
        u = (a + b) / 2
        points = sorted(i * u % 1 for i in range(n)) + [F(1)]
        integral += (b - a) * sum(max(0, y - x - width) for x, y in zip(points, points[1:]))
    return integral


def translated_checks():
    count = 0
    rotations = []
    for n in range(3, 19):
        free = independent_rotation(n)
        check(0 < free < 1)
        rotations.append(free)
        if n > 12:
            continue
        cases = [(1, 1), (1, 7), (13, 5), (37, 3), (13, 113), (113, 13), (39, 15)]
        if n <= 6:
            cases.extend([(n**5, 1), (1, n**4)])
        for A, D in cases:
            rows = tuple(A + i * D for i in range(n))
            G, _ = sweep(rows, F(n))
            g = gcd(A, D)
            a, d = A // g, D // g
            discrepancy = min(F(n * (n - 1), 2 * a), F(n, d))
            check(abs(G - free) <= discrepancy, n, A, D, G, free)
            if n <= 6 and (A, D) in ((n**5, 1), (1, n**4)):
                check(G > 0 and pair_count(rows, F(n)) == 0)
            count += 1
    return count, tuple(rotations)


def reciprocal_measure(ds, N):
    """Integrate the conditional CRT product, with pairwise coprime ds."""
    check(all(gcd(a, b) == 1 for a, b in combinations(ds, 2)))
    breaks = {F(0), F(1)}
    radii = [F(d) / N for d in ds]
    for r in radii:
        breaks.update((r % 1, 1 - r % 1))
    nodes = sorted(breaks)
    integral = F(0)
    for a, b in zip(nodes, nodes[1:]):
        u = (a + b) / 2
        counts = [(r - u) // 1 + (r + u) // 1 + 1 for r in radii]
        check(all(0 <= c <= d for c, d in zip(counts, ds)))
        integral += (b - a) * prod(F(d - c, d) for c, d in zip(counts, ds))
    return integral


def reciprocal_checks():
    count = 0
    for ds in ((2, 3), (2, 3, 5), (3, 4, 5), (3, 5, 7, 8), (4, 9, 5, 7, 11)):
        M = prod(ds)
        rows = tuple(M // d for d in ds)
        for n in range(max(3, len(ds)), 13):
            N = F(n)
            check(sweep(rows, N)[0] == reciprocal_measure(ds, N), ds, n)
            check(pair_count(rows, N) == pair_count(ds, N))
            count += 1
    large = 0
    for n in (4, 8, 16, 32, 64):
        N = F(n)
        step = factorial(n) * n**3
        ds = tuple(1 + i * step for i in range(1, n + 1))
        M = prod(ds)
        rows = tuple(M // d for d in ds)
        check(gcd(*rows) == 1 and min(ds) >= cutoff(N))
        for i, j in combinations(range(n), 2):
            check(height(rows[i], rows[j]) == ds[j])
        G = reciprocal_measure(ds, N)
        check(G > 0 and abs(G - (1 - 2 / N) ** n) <= sum(F(1, d) for d in ds))
        large += 1
    return count, large


def main():
    thresholds, consecutive = threshold_checks(), consecutive_checks()
    check(thresholds == 36 and consecutive == 126)
    print("Strict threshold checks", thresholds)
    print("Consecutive and scaled controls", consecutive)
    count, rotations = translated_checks()
    check(count == 78 and len(rotations) == 16)
    print("Translated controls", count)
    print("Integrated rotations for n=N from 3 through 18", *rotations)
    reciprocal = reciprocal_checks()
    check(reciprocal == (47, 5))
    print("Reciprocal controls, direct and CRT-only", *reciprocal)
    totals = [0] * 6
    joint_zeros = []
    best = best_free = None
    print("N tables P_zero G_zero equality_only tight_at_n_plus_one joint_zeros min_max min_G_if_P_zero")
    for p in range(6, 25):
        N = F(p, 2)
        counts, joint, free, records = exhaustive(N)
        joint_zeros.extend((N, *record) for record in records)
        check(len(records) == {3: 15, 4: 4}.get(N, 0))
        totals = [a + b for a, b in zip(totals, counts)]
        print(N, *counts, joint[0], free[0])
        if best is None or joint[0] < best[0]:
            best = (joint[0], N, *joint[1:])
        if best_free is None or free[0] < best_free[0]:
            best_free = (free[0], N, free[1])
    check(totals == [590502, 5574, 204, 139, 10, 19])
    check((3, (1, 24, 25), False) in joint_zeros)
    check((4, (1, 53, 54, 55), True) in joint_zeros)
    print("Totals", *totals)
    print("Minimum max(G,P/N^2), N, speeds, G, P", *best)
    print("Minimum G with P=0, N, speeds", *best_free)
    print("All joint zeros, N, speeds and existence of a weak witness")
    for record in joint_zeros:
        print(*record)
    print("PASS for the stated finite inputs only")


if __name__ == "__main__":
    main()
