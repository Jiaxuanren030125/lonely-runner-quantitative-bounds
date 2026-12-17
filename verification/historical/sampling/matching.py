"""Check endpoint colours, matching charges and a finite rectangle bound.

Only the first part uses integer speeds. The matching and matrix parts
use separate finite combinatorial systems.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

stats = Counter()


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


def colour():
    """Mark one row and residue class using a rational point in each gap."""
    for N in (7, 10):
        for B in combinations(range(1, 14), 3):
            T = max(B)
            jump, gaps = ends(N, B)
            reach = dict(gaps)
            for (x, m), t in jump.items():
                for h in (Q(1, 6), Q(1, 3)):
                    step = h / (N * T)
                    w = t + min(step, reach[t] - t) / 2
                    assert all(abs(w * v - near(w * v)) * N > 1 for v in B)
                    visited = set()
                    for v in B:
                        ell = near((w - step) * v)
                        if abs((w - step) * v - ell) * N > 1:
                            continue
                        visited.add((v, ell % gcd(6, v)))
                        stats["gate_hits"] += 1
                        assert t - step <= (ell + Q(1, N)) / v <= t
                        if v == x:
                            assert ell == m
                            continue
                        if m * v == ell * x:
                            assert 0 < v - x <= h * T
                            stats["same"] += 1
                        else:
                            b = owner(B, den(ell, v))
                            assert t - step <= Q(ell, v) + Q(1, N * b) <= t
                            stats["distinct"] += 1
                            stats["changed"] += b < v
                    assert (x, m % gcd(6, x)) in visited
                    stats["gaps"] += 1

    # A marked row of another centre changes colour on replacement by
    # its slowest representative, which ties with the actual owner.
    jump, _ = ends(5, (8, 28, 35))
    t, step, p = jump[8, 1], Q(1, 525), Q(1, 7)
    w = t + step / 8
    assert t == Q(3, 20) == p + Q(1, 5 * 28)
    assert abs((w - step) * 35 - 5) * 5 < 1
    assert p == Q(5, 35) == Q(4, 28) != Q(1, 8)
    assert owner((8, 28, 35), 7) == 28
    assert t - step <= p + Q(1, 5 * 35) < t
    assert all(abs(w * v - near(w * v)) * 5 > 1 for v in (8, 28, 35))
    stats["changed"] += 1


def triple_match(plus, minus, positives, negatives):
    """At most one negative occurs at each (x,y) in these systems."""
    delta = len(positives) + len(negatives) - len(minus)
    used = set()
    matched = 0
    left = []
    for a in positives:
        x, y, d = a
        alpha = next((t for t in negatives if t not in used and t[0] == x and t[1] != y),
                     None)
        if alpha is None:
            left.append(a)
            continue
        column = [t for t in negatives if t not in used and t[0] != x and t[1] == y]
        down = [t for t in column if d % t[2] == 0]
        up = [t for t in column if t[2] % d == 0]
        pair = next(((t, w) for t in down for w in up if t[0] != w[0]), None)
        if not pair:
            left.append(a)
            continue
        b, c = pair
        assert len({alpha, b, c}) == 3 and not (used & {alpha, b, c})
        used.update((alpha, b, c))
        matched += 1
        stats["strict_both"] += b[2] < d < c[2]
    assert len(used) == 3 * matched and len(left) == len(positives) - matched
    avail = [t for t in negatives if t not in used]
    cx = Counter(x for x, y, d in avail)
    cd = Counter((y, d) for x, y, d in avail)
    # These thresholds exceed the one- and two-cell budgets, respectively.
    D = {x for x in cx if cx[x] >= 2}
    ranks = defaultdict(set)
    for (y, d), n in cd.items():
        if n >= 3:
            ranks[y].add(d)

    def inside(a):
        x, y, d = a
        return (x in D and any(d % b == 0 for b in ranks[y])
                and any(c % d == 0 for c in ranks[y]))

    assert not any(map(inside, left))
    loss = sum(not inside(a) for a in avail)
    assert loss <= len(cx) + 2 * len(cd)
    rhs = len(plus) - len(minus) + sum(map(inside, minus)) - sum(map(inside, plus))
    assert delta - 4 * matched <= loss + rhs
    stats["trials"] += 1
    stats["triples"] += matched
    stats["nonempty"] += any(map(inside, avail))
    stats["positive"] += delta > 0


def masks():
    for mask in range(512):
        positives, negatives = [], []
        for i, j in product(range(3), repeat=2):
            target = positives if mask >> (i * 3 + j) & 1 else negatives
            target.append((i, j, 1))
        triple_match(positives, negatives, positives, negatives)
    rng = Random(18074)
    for trial in range(400):
        plus, minus, positives, negatives = [], [], [], []
        for i, j in product(range(16), range(9)):
            d = rng.choice([1, 2, 3, 6])
            a = (i, j, d)
            if rng.randrange(5) < 2:
                plus.append(a)
                if rng.randrange(7) < trial % 6:
                    positives.append(a)
            else:
                minus.append(a)
                if rng.randrange(7) < 6:
                    negatives.append(a)
        triple_match(plus, minus, positives, negatives)


def hadamard():
    for size in (2, 4, 8, 16, 32):
        H = [[(-1)**((i & j).bit_count()) for j in range(size)] for i in range(size)]
        for i, j in product(range(size), repeat=2):
            assert sum(x * y for x, y in zip(H[i], H[j])) == size * (i == j)
        if size <= 8:
            for d, u in product(range(1 << size), repeat=2):
                value = sum(sum(row[j] for j in range(size) if u >> j & 1)
                            for i, row in enumerate(H) if d >> i & 1)
                assert value**2 <= size * d.bit_count() * u.bit_count()
                stats["rectangles"] += 1


def main():
    colour()
    masks()
    hadamard()
    assert stats == dict(
        changed=1, distinct=141, gaps=13792, gate_hits=13953, nonempty=441,
        positive=784, rectangles=65808, same=20, strict_both=697,
        trials=912, triples=4929,
    )
    print(f"PASS {stats['gaps']} gap readings, {stats['trials']} matching trials, "
          f"{stats['triples']} triples, {stats['rectangles']} rectangles")


if __name__ == "__main__":
    main()
