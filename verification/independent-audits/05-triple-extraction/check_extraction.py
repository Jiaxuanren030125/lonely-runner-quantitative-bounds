"""Finite arithmetic checks of the weak-coefficient reduction.

Run with Python 3.10 or later, without -O. No file input, network, or randomness.
Small examples test individual identities only. No asymptotic hypothesis is
inferred from these data.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, gcd, isqrt, lcm, prod

if not __debug__:
    raise RuntimeError("Use Python without -O to keep assertions enabled.")

SLOTS = (0, 1, 2)
TABLES = (
    (5, 7, 11, 13, 17, 19, 23, 29),
    (12, 15, 20, 22, 26, 33, 35, 39),
    (18, 21, 24, 27, 30, 33, 36, 39),
    (5, 6, 7, 8, 10, 12, 15, 17, 19),
)
STEPS = 4


def other(i):
    return tuple(j for j in SLOTS if j != i)


def divisors(n):
    n = abs(n)
    assert n > 0
    return {d for i in range(1, isqrt(n) + 1) if n % i == 0
            for d in (i, n // i)}


def normalized_pair(a, b, q):
    assert gcd(a, b, q) == 1
    return min((a * u % q, b * u % q) for u in range(1, q + 1)
               if gcd(u, q) == 1)


def nearest(v, t):
    x = v * t
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)


def normal(e, m):
    raw = tuple(e[i] * m[j] - e[j] * m[i]
                for i, j in ((1, 2), (2, 0), (0, 1)))
    if 0 in raw:
        return None
    g = gcd(*raw) * (1 if raw[0] > 0 else -1)
    return tuple(x // g for x in raw)


def weights(table, n, stats):
    """Choose one normal per increasing triple, then cap all three slot pairs."""
    cuts = sorted({F(0), F(1)} | {
        F(n * j + sign, n * v)
        for v in table for j in range(v + 1) for sign in (-1, 1)
        if 0 < n * j + sign < n * v})
    cells, choices = [], defaultdict(set)
    for left, right in zip(cuts, cuts[1:]):
        stats["time cells"] += 1
        t = (left + right) / 2
        hit = {v: nearest(v, t) for v in table
               if n * abs(v * t - nearest(v, t)) <= 1}
        rows = {}
        for e in combinations(hit, 3):
            m = tuple(hit[x] for x in e)
            h = normal(e, m)
            if h is not None:
                choices[e].add(h)
                rows[e] = (h, m)
        cells.append((right - left, rows))
    hmap = {e: min(vectors, key=lambda h: (max(map(abs, h)), sum(map(abs, h)), h))
            for e, vectors in choices.items()}
    stats["triples with several candidate normals"] += sum(
        len(hs) > 1 for hs in choices.values())
    stats["chosen triples"] += len(hmap)
    w = Counter()
    for length, rows in cells:
        live = [e for e, (h, m) in rows.items() if h == hmap[e]]
        keys = {e: [(k, e[i], e[j]) for k in SLOTS for i, j in [other(k)]]
                for e in live}
        counts = Counter(key for e in live for key in keys[e])
        total = Counter()
        for e in live:
            h, m = rows[e]
            assert all(sum(a * b for a, b in zip(h, v)) == 0 for v in (e, m))
            cap = max(counts[key] for key in keys[e])
            stats["fractionally weighted occurrences"] += cap > 1
            for key in keys[e]:
                total[key] += F(1, cap)
            w[e] += n * n * length / cap
            g = gcd(*e)
            for k in SLOTS:
                i, j = other(k)
                d = gcd(e[i], e[j]) // g
                assert h[k] % d == 0
                delta = (e[j] * m[i] - e[i] * m[j]) // gcd(e[i], e[j])
                assert delta != 0 and delta % (h[k] // d) == 0
                assert gcd(e[k], m[k]) % gcd(h[i], h[j]) == 0
                stats["time divisibility pairs"] += 1
        assert all(p <= 1 for p in total.values())
    assert w and set(w) == set(hmap)
    return w, hmap


def check_congruences(w, hmap, stats):
    joint = Counter()
    for e, mass in w.items():
        h, g = hmap[e], gcd(*e)
        assert 0 < mass <= F(4, max(map(abs, h)))
        for k in SLOTS:
            i, j = other(k)
            a, b = e[i], e[j]
            for q in divisors(h[k]):
                key = ("class", k, a, b, normalized_pair(h[i], h[j], q), q)
                joint[key] += mass
            for q in divisors(h[k] // (gcd(a, b) // g)):
                joint["difference", k, a, b, q] += mass
            for q in divisors(gcd(h[i], h[j])):
                joint["numerator", k, e[k], a, q] += mass
    for key, total in joint.items():
        assert total * key[-1] <= 4
        stats["joint congruence bounds"] += 1
        stats["bounds at modulus above one"] += key[-1] > 1


def check_walks(w, hmap, stats):
    """Enumerate both orientations in every labelled component at each anchor."""
    total = sum(w.values())
    for x in SLOTS:
        y, z = other(x)
        adj = defaultdict(list)
        degree = Counter()
        labels = {}
        for e, mass in w.items():
            h = hmap[e]
            g = gcd(*e)
            d = tuple(gcd(e[i], e[j]) // g for i, j in map(other, SLOTS))
            r = tuple(a // b for a, b in zip(h, d))
            assert tuple(a * b for a, b in zip(r, d)) == h
            key = (e[x], gcd(e[x], e[y]), gcd(e[x], e[z]))
            X = e[x] // (g * d[y] * d[z])
            assert gcd(key[1], key[2]) == g
            assert labels.setdefault(key, (g, d[y], d[z], X)) == (g, d[y], d[z], X)
            for u, v in ((y, z), (z, y)):
                start = (key, u, e[u])
                end = (key, v, e[v])
                U, V = e[u] // gcd(e[x], e[u]), e[v] // gcd(e[x], e[v])
                assert gcd(U, X) == gcd(V, X) == 1
                assert h[x] * X + r[u] * U + r[v] * V == 0
                assert r[u] % gcd(X, r[v]) == 0
                adj[start].append((end, e, r[u], r[v]))
                degree[start] += mass
        stats["anchor labels"] += len(labels)
        assert sum(degree.values()) == 2 * total
        edge_marginals = [Counter() for _ in range(STEPS)]
        ratios = defaultdict(set)

        def explore(start, at, length, P, Q, ratio, prob, rev, first_gam, bound):
            key, u, row = at
            X = labels[key][-1]
            U0 = start[2] // gcd(key[0], start[2])
            for end, e, a, b in adj[at]:
                p = prob * w[e] / degree[at]
                rp = rev * w[e] / degree[end]
                assert p == rp * degree[end] / (2 * total)
                edge_marginals[length][e, u] += p
                new_ratio = ratio * F(-a, b)
                num, den = new_ratio.numerator, new_ratio.denominator
                P1, Q1 = P * abs(a), Q * abs(b)
                s = gcd(P1, Q1)
                assert (s * abs(num), s * den) == (P1, Q1)
                Uend = end[2] // gcd(key[0], end[2])
                assert s * (num * U0 - den * Uend) % X == 0
                bound1 = bound * gcd(a, b)
                assert gcd(X, s) <= bound1
                stats["oriented prefixes"] += 1
                stats["nonunit cancellations"] += gcd(X, s) > 1
                stats["congruences failing without the cancelled factor"] += bool(
                    (num * U0 - den * Uend) % X)
                f = abs(a) // gcd(a, Q)
                assert abs(num) * gcd(P, b) * gcd(a, b) >= abs(ratio.numerator) * f
                if length:
                    assert Q % first_gam == 0
                    assert f <= abs(a) // gcd(a, Q // first_gam)
                ratios[start, end, length].add((num, den, gcd(X, s)))
                if length + 1 < STEPS:
                    explore(start, end, length + 1, P1, Q1, new_ratio, p, rp,
                            first_gam if length else abs(b), bound1)

        for start, deg in degree.items():
            explore(start, start, 0, 1, 1, F(1), deg / (2 * total), F(1), 1, 1)
        for marginal in edge_marginals:
            assert len(marginal) == 2 * len(w)
            for e in w:
                assert marginal[e, y] == marginal[e, z] == w[e] / (2 * total)
                stats["edge marginal pairs"] += 1
        for (start, end, length), fractions in ratios.items():
            X = labels[start[0]][-1]
            for (a, b, g), (c, d, h) in combinations(fractions, 2):
                det = a * d - b * c
                if det:
                    assert det % (X // lcm(g, h)) == 0
                    stats["distinct fraction comparisons"] += 1


def check_tables():
    stats = Counter()
    for table in TABLES:
        n = len(table)
        w, hmap = weights(table, n, stats)
        check_congruences(w, hmap, stats)
        check_walks(w, hmap, stats)
    assert stats["congruences failing without the cancelled factor"] > 0
    assert stats["fractionally weighted occurrences"]
    # A single positive-length hit shows why cancelling s modulo X fails.
    e, t, n = (12, 33, 35), F(20, 47), 8
    assert set(e) <= set(TABLES[1]) and len(TABLES[1]) == n
    m = tuple(nearest(x, t) for x in e)
    assert m == (5, 14, 15)
    assert all(n * abs(x * t - y) < 1 for x, y in zip(e, m))
    assert normal(e, m) == (5, -5, 3)
    assert 5 * (12 - 33) % 35 == 0 and (12 - 33) % 35 != 0
    return stats

def prime_factors(n):
    return {p for p in divisors(n) if p > 1 and len(divisors(p)) == 2}


def stopped_sampling():
    """Check likelihood ratios exactly after cancelling Z and raising to 167."""
    i, j, U = 127, 179, 51
    pool = {(a, b): prime_factors(a * i + b * j)
            for a, b in product(range(1, 6), repeat=2) if gcd(a, b) == 1}
    assert all(prod(ps) > U and i not in ps and j not in ps for ps in pool.values())
    R = Counter({i: F(1), j: F(1)})
    for ps in pool.values():
        for p in ps:
            R[p] += F(1, len(pool))
    assert len(pool) == 19
    stats = Counter({"slopes": len(pool)})
    for (a, b), (u, v) in combinations(pool, 2):
        det = abs(a * v - b * u)
        assert 0 < det < U
        common = pool[a, b] & pool[u, v]
        assert det % prod(common) == 0
        stats["slope comparisons"] += 1
        stats["comparisons sharing primes"] += bool(common)
    # Enclose p^(-67/167) between adjacent dyadic rationals using integers.
    bits = 2**36
    bounds = {}
    for p in R:
        lo, hi = 0, bits
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if mid**167 * p**67 <= bits**167:
                lo = mid
            else:
                hi = mid
        bounds[p] = F(lo, bits), F(hi, bits)
    Zlo = sum(R[p] * bounds[p][0] for p in R)
    Zhi = sum(R[p] * bounds[p][1] for p in R)
    assert 0 < Zlo < Zhi
    successes = {}
    upper_sum = F(0)
    for slope, ps in pool.items():
        sum_tilted = F(0)
        for size in range(1, len(ps) + 1):
            for seq in permutations(ps, size):
                m = prod(seq)
                if not (prod(seq[:-1]) <= U < m):
                    continue
                assert m <= U * max(ps)
                assert seq not in successes
                successes[seq] = slope
                # First compute the successive probabilities directly.
                remaining = set(ps)
                tilted = F(1)
                for p in seq:
                    tilted *= R[p] / sum(R[z] for z in remaining)
                    remaining.remove(p)
                # Compute available weight a second way from the full list.
                mass = sum(R[p] for p in ps)
                B = prod(mass - sum(R[p] for p in seq[:s]) for s in range(size))
                # Original stopped probability multiplied by Z^size and
                # raised to 167 has the following rational value.
                unnormalized = prod(R[p] for p in seq)**167 / m**67
                assert unnormalized / tilted**167 == B**167 / m**67
                upper_sum += prod(R[p] * bounds[p][1] / Zlo for p in seq)
                sum_tilted += tilted
                stats["stopped sequences"] += 1
                stats["multistep stops"] += size > 1
        assert sum_tilted == 1
    for seq in successes:
        assert not any(seq[:r] in successes for r in range(len(seq)))
    assert 0 < upper_sum < 1
    return stats


def valuation(n, p):
    assert n != 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def vector_classes():
    """Use nonparallel vectors g_i (1,z_i) with signed rational valuations."""
    scale = (F(1, 2), F(1, 4), F(3, 2), F(5, 2), F(1), F(2), F(3), F(1, 3),
             F(2, 3), F(5, 3), F(1, 5), F(2, 5), F(3, 5), F(1, 7), F(1, 11), F(13))
    factors = (1, 2, 3, 5, 2, 3, 1, 1, 2, 2, 2, 3, 6, 7, 2, 1)
    rows = tuple(range(len(scale)))
    z = {i: i + 1 for i in rows}
    # The functional L*(1,17) realizes D_i*v_i on each vector.
    L = lcm(*((scale[i] / factors[i]).denominator for i in rows))
    v = {i: L * (1 + 17 * z[i]) * scale[i] / factors[i] for i in rows}
    assert len(set(v.values())) == len(v) and all(s.denominator == 1 for s in v.values())
    primes = sorted(set().union(*(prime_factors(g.numerator * g.denominator) for g in scale)))
    s = {(i, p): valuation(g.numerator, p) - valuation(g.denominator, p)
         for i, g in enumerate(scale) for p in primes}
    rare = {p for p in primes if sum(s[i, p] != 0 for i in rows) == 1}
    E = {i: prod(p**max(-s[i, p], 0) for p in rare) for i in rows}
    classes, stats = {}, Counter()
    for e in combinations(rows, 3):
        h0 = {i: (z[j] - z[k]) * factors[i] / scale[i]
              for i, j, k in (e, e[1:] + e[:1], e[2:] + e[:2])}
        den = lcm(*(v.denominator for v in h0.values()))
        h1 = {i: int(h0[i] * den) for i in e}
        g = gcd(*h1.values())
        h = {i: h1[i] // g for i in e}
        if any(h[i] % factors[i] for i in e):
            continue
        stats["primitive triples"] += 1
        f = {i: h[i] // factors[i] for i in e}
        assert sum(h[i] * v[i] for i in e) == 0
        assert sum(f[i] * scale[i] for i in e) == 0
        assert sum(f[i] * scale[i] * z[i] for i in e) == 0
        for k in e:
            i, j = (u for u in e if u != k)
            b = {p: p**max(min(s[i, p], s[j, p]) - s[k, p], 0) for p in primes}
            assert prod(b[p] for p in rare) == E[k]
            assert f[k] % prod(b.values()) == 0
            r = f[k] // prod(b.values())
            stats["nontrivial extracted factors"] += E[k] > 1
            for p in prime_factors(r):
                if s.get((i, p), 0) == s.get((j, p), 0):
                    assert (z[i] - z[j]) % p**valuation(r, p) == 0
                    stats["wedge divisibilities"] += 1
            for q in divisors(r):
                if q == 1:
                    continue
                key = (i, j, q)
                val = (normalized_pair(f[i], f[j], q), normalized_pair(h[i], h[j], q))
                stats["coefficient classes"] += 1
                stats["repeated class keys"] += key in classes
                stats["nonunit row factors"] += gcd(factors[i] * factors[j], q) > 1
                assert classes.setdefault(key, val) == val
    assert stats["nonunit row factors"] and stats["repeated class keys"]
    return stats


def integer_entropies():
    """Check the conditional entropy inequality by products of integer counts."""
    stats = Counter()
    # Uniform samples of these lists include unequal distributions.
    lists = ((0, 1), (0, 0, 3), (-2, 1, 4))
    for X, Y in product(lists, repeat=2):
        for n in (2, 3, 4):
            hist = [Counter() for _ in range(5)]
            for seq in product(product(X, Y), repeat=n):
                x, y = seq[-1]
                S = sum((-1)**i * a for i, (a, b) in enumerate(seq))
                T = sum((-1)**i * b for i, (a, b) in enumerate(seq))
                prev = S - T - (-1)**(n - 1) * (x - y)
                for counts, val in zip(hist, (prev, x - y, S - T, (x - y, S, T), (S, T))):
                    counts[val] += 1
            # H(prev)+H(x-y)+H(S,T) >= H(S-T)+H(x-y,S,T).
            # With common sample size m, m H(U) = log(m^m / prod c^c).
            m = (len(X) * len(Y))**n
            a, b, c, d, e = [prod(k**k for k in counts.values()) for counts in hist]
            assert m**m * c * d >= a * b * e
            stats["entropy inequalities"] += 1
            stats["sample tuples"] += m
    return stats


def check_scalar():
    """Interpolate the quartics on the manuscript's six subintervals."""
    low = lambda b: b * (F(9, 10) - F(2, 5) * b)
    high = lambda b: b - b * b / 4
    data = (
        (7, 4, 0, F(1, 4), low, 112000, (2048, 2048, 1033, 333, 788)),
        (7, 4, F(1, 4), 1, low, 112000, (788, 2153, 13913, 58748, 119648)),
        (7, 2, 0, F(1, 2), low, 28000, (512, 592, 137, 2937, 9542)),
        (7, 2, 0, F(1, 2), high, 224000, (4096, 20736, 20576, 16116, 9731)),
        (9, 2, F(1, 2), 1, low, 18000, (3592, 11627, 21602, 35042, 49552)),
        (9, 2, F(1, 2), 1, high, 216000, (33969, 62814, 64184, 52704, 24624)))
    smallest = F(1)
    for k, ell, a, c, func, den, coeffs in data:
        K, H = (k + 2)**2 // 4, (ell + 1)**2 // 4
        for z in (F(0), F(1, 9), F(2, 7), F(5, 6), F(1)):
            b = (1 - z) * a + z * c
            m, w = F(8, 5) - b, func(b)
            y = (K - (K - H) * w) / (2 * k)
            value = (k * y**2 - (k - ell) * b * m**2 - m**3
                     + K * ((1 - w) * (1 - y) - F(2, 25)) - H * y * w)
            assert den * value == sum(q * comb(4, i) * z**i * (1 - z)**(4 - i)
                                      for i, q in enumerate(coeffs))
        smallest = min(smallest, F(min(coeffs), den))
    assert smallest == F(333, 112000) and smallest > F(1, 400)
    assert 100000**2 * (F(1, 400) - F(7, 4000))**2 > 28**2 * 3
    return {"Bernstein coefficients": 30, "minimum": str(smallest)}


if __name__ == "__main__":
    for test in (check_tables, stopped_sampling, vector_classes, integer_entropies, check_scalar):
        print(test.__name__, dict(sorted(test().items())))

