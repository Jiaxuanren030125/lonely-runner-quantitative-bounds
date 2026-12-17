"""Check endpoint ownership, shifts, signed Fourier phases and centred lifts.

All tests use integers or rational values except the final sine evaluation
at each frequency. The coefficient comparison is also checked exactly by
matching the signed multiplicities of its rational phases.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import ceil, gcd, lcm, pi, sin

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def signed(a, b):
    """Return twice the centred remainder of a modulo b."""
    return (2 * a + b) % (2 * b) - b


def clear(t, N, rows):
    return all(abs(signed(t.numerator * x, t.denominator)) * N > 2 * t.denominator
               for x in rows)


def check_events(N, rows, counts):
    T = max(rows)
    period = N * lcm(*rows)
    events = defaultdict(list)
    for x in rows:
        for m in range(x):
            for sign in (-1, 1):
                tick = ((m * N + sign) * (period // (N * x))) % period
                events[tick].append((x, m, sign))
    ticks = sorted(events)
    assert 0 < ticks[0] <= ticks[-1] < period
    turns = [0] + ticks + [period]
    gaps = [(a, b) for a, b in zip(turns, turns[1:]) if clear(Q(a + b, 2 * period), N, rows)]
    assert all(a and b < period for a, b in gaps)
    marked = set()
    for a, b in gaps:
        for tick, side in ((a, 1), (b, -1)):
            marked.add(min((x, m, s) for x, m, s in events[tick] if s == side))
    found = set()
    for tick, opts in events.items():
        counts["ties"] += len(opts) > 1
        for x, m, sign in opts:
            c = N * m + sign
            residuals = [(v, signed(v * c, N * x)) for v in rows]
            if not any(abs(r) < 2 * x or r == -sign * 2 * x or (r == sign * 2 * x and v < x)
                       for v, r in residuals):
                found.add((x, m, sign))
            counts["endpoints"] += 1
            for a, b in ((-3, 5), (1, 7), (9, 4)):
                den = N * x * T * b
                lhs = all(abs(signed(v * (T * b * c + a * x), den)) > 2 * x * T * b
                          for v in rows)
                rhs = clear(Q(tick, period) + Q(a, b * N * T), N, rows)
                assert lhs == rhs
                counts["shifts"] += 1
    assert found == marked
    for y in (T + 1, 2 * T, 3 * T + 1):
        for x in rows:
            q = x // gcd(x, y)
            bins = Counter(m * y % x for m in range(x))
            assert len(bins) == q and set(bins.values()) == {x // q}
            counts["grids"] += 1
        for k in (1, N, 3 * N + 1):
            h = k * y
            # Integrating the cosine on a gap contributes the sine at its
            # end minus the sine at its start. The right endpoint of a
            # closed arc starts a gap, hence its sign is negative here.
            from_cells = Counter()
            from_jumps = Counter()
            for a, b in gaps:
                from_cells[h * b % period] += 1
                from_cells[h * a % period] -= 1
            for x, m, sign in found:
                phase = (h * (N * m + sign)) % (N * x)
                from_jumps[phase * (period // (N * x))] -= sign
            assert from_cells == from_jumps
            f1 = sum(sin(2 * pi * ((h * b) % period) / period)
                     - sin(2 * pi * ((h * a) % period) / period) for a, b in gaps)
            f2 = -sum(s * sin(2 * pi * ((h * (N * m + s)) % (N * x)) / (N * x))
                      for x, m, s in found)
            assert abs(f1 - f2) < 2e-10
            counts["frequencies"] += 1
    counts["tables"] += 1


def flags(N, T, rows, x, steps):
    """Mark right endpoints for x using the entire row set."""
    z = N * x
    marks = []
    for m in range(x):
        a = N * m + 1
        for v in rows:
            residue = v * a % z
            if residue < x or residue >= z - x or (residue == x and v < x):
                break
            for h in steps:
                den = z * h.denominator * T
                u = v * (a * h.denominator * T + h.numerator * x) % den
                if min(u, den - u) <= x * h.denominator * T:
                    break
            else:
                continue
            break
        else:
            marks.append(1)
            continue
        marks.append(0)

    # Compare with a direct open-cell reading just to the right. All
    # endpoints are on the grid of denominator N*lcm(rows).
    for m, mark in enumerate(marks):
        t = Q(N * m + 1, N * x)
        unique = all(v >= x or v * t % 1 != Q(1, N) for v in rows)
        right = clear(t + Q(1, 2 * N * lcm(*rows)), N, rows)
        expected = unique and right and all(clear(t + h / (N * T), N, rows) for h in steps)
        assert mark == expected
    return marks


def score(N, T, X, Y, lo, hi, steps=(), D=0, read=None):
    """Score nonzero lifts with N times the centred phase in [lo, hi)."""
    assert -Q(N, 2) <= lo < hi <= Q(N, 2)
    assert len(set(X + Y)) == len(X) + len(Y)
    assert read is None or set(read).issubset(X)
    total = Q(0)
    pairs = lifts = positive = negative = 0
    for x in X:
        if read is not None and x not in read:
            continue
        marks = flags(N, T, X, x, steps)
        count = sum(marks)
        for y in Y:
            g = gcd(x, y)
            if max(x, y) <= D * N * g:
                continue
            q, p = x // g, y // g
            pairs += 1
            selected = []
            if q > 1:
                inv = pow(p, -1, q)
                for j in range(ceil(lo * q / N), ceil(hi * q / N)):
                    if j:
                        selected.extend(range((inv * j) % q, x, q))
            assert sorted(selected) == [
                m for m in range(x) if m * y % x and lo <= Q(N * signed(m * y, x), 2 * x) < hi
            ]
            lifts += len(selected)
            value = Q(x * sum(marks[m] for m in selected) - count * len(selected), x * x)
            total += value
            positive += value > 0
            negative += value < 0
    return total, pairs, lifts, positive, negative


def main():
    counts = Counter()
    for N in range(4, 13):
        for size in range(1, min(4, N // 2) + 1):
            for X in combinations(range(1, 10), size):
                check_events(N, X, counts)
    assert counts == dict(tables=1623, endpoints=50130, shifts=150390, grids=15039,
                          ties=1008, frequencies=14607)
    print(f"PASS {counts['tables']} tables, {counts['endpoints']} endpoints, "
          f"{counts['frequencies']} exact phase and numerical sine comparisons")

    cases = 0
    for N in range(4, 13):
        for X in combinations(range(2, 10), 2):
            for lo, hi in ((Q(-1, 4), Q(2, 3)), (Q(-N, 2), Q(N, 2)), (Q(-1), Q(0))):
                for steps in ((), (Q(1, 5), Q(2, 3))):
                    score(N, 10, X, (1, 10, 11, 12), lo, hi, steps)
                    cases += 1
    assert cases == 1512
    args = (10, 100, (2, 101), (1,), Q(-1, 8), Q(1, 8))
    assert score(*args)[0] < 0
    restricted = score(*args, read=(101,))
    shifted = score(8, 17, (5, 7, 13), (9, 11, 17), Q(-3, 2), Q(3, 2),
                    (Q(1, 5), Q(3, 4)), D=1, read=(7, 13))
    assert restricted == (Q(-162, 10201), 1, 2, 0, 1)
    assert shifted == (Q(1269, 8281), 6, 18, 5, 1)
    print(f"PASS {cases} residue cases, signed examples {restricted[0]} and {shifted[0]}")


if __name__ == "__main__":
    main()
