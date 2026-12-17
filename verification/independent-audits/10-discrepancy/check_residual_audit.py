"""Exact finite tests for the residual-discrepancy audit.

Run with Python 3.10 or later, without -O.  No packages or data are needed.
These tests concern identities and boundary conventions, not asymptotics.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm


def subsets(rows):
    for k in range(len(rows) + 1):
        yield from combinations(rows, k)


def centre_data(N, v, t):
    """Lift nearest integer and signed phase with ties on the negative side."""
    m = (v * t + F(1, 2)) // 1
    return m, N * (v * t - m)


def kernel(u, r, M):
    return (1 if u > 0 else -1) * (min(abs(u), r) - r / M * min(abs(u), M))


def owner_by_residue(N, C, x, m):
    for v in C:
        a = v * (N * m + 1) % (N * x)
        if 2 * a >= N * x:
            a -= N * x
        if abs(a) < x or a == -x or (a == x and v < x):
            return False
    return True


@lru_cache(maxsize=None)
def sweep(N, C):
    """Merge real closed arcs in [0,1], grouping left and right ties first."""
    events = {}
    for v in C:
        for m in range(v + 1):
            for sign in (-1, 1):
                t = F(N * m + sign, N * v)
                if 0 < t < 1:
                    events.setdefault(t, [[], []])[sign == 1].append((v, m))
    # Each row covers zero with a single arc.
    active = len(C)
    gaps, owners = [], set()
    previous = F(0)
    ties = contacts = 0
    for t, (starts, ends) in sorted(events.items()):
        if active == 0:
            gaps.append((previous, t))
        active -= len(ends)
        assert active >= 0
        if active == 0 and ends:
            if starts:
                contacts += 1
            else:
                ties += int(len(ends) > 1)
                owners.add(min(ends))
        active += len(starts)
        previous = t
    assert active == len(C)
    if not C:
        gaps.append((F(0), F(1)))
    marked = {(x, m) for x in C for m in range(x)
              if owner_by_residue(N, C, x, m)}
    assert marked == owners
    return gaps, owners, ties, contacts


def representative(U, v, m):
    den = v // gcd(m, v)
    return min(w for w in U if w % den == 0) == v


@lru_cache(maxsize=None)
def direct_at_row(N, C, y, r, M):
    """Integrate each possible probe centre against the actual open gaps."""
    gaps = sweep(N, C)[0]
    values = [F(0) for _ in range(y)]
    for n in range(y + 1):
        c = F(n, y)
        for w, coeff in ((r, 1), (M, -r / M)):
            half = F(w, N * y)
            for lo, hi in gaps:
                length = min(hi, c + half) - max(lo, c - half)
                if length > 0:
                    values[n % y] += coeff * length
    return values


def identity(N, C, Y, Y1, M=3):
    """The probe allocation is made in Y before omitting any rows."""
    direct = via_ends = F(0)
    for y in Y1:
        r = F(1) if y % 2 == 0 else F(7, 8)
        values = direct_at_row(N, C, y, r, M)
        for n, value in enumerate(values):
            # Test centre sharing directly by rational multiplication here.
            c = F(n, y)
            if not any(w < y and (w * c).denominator == 1 for w in Y):
                direct += value
        for x, m in sweep(N, C)[1]:
            t = F(N * m + 1, N * x)
            n, u = centre_data(N, y, t)
            if representative(Y, y, n):
                via_ends -= F(2, N * y) * kernel(u, r, M)
    assert direct == via_ends, (N, C, Y, Y1, direct, via_ends)
    return direct


def endpoints():
    n_cases = n_owners = n_ties = n_contacts = 0
    for N in (7, 8, 12):
        for scale in (1, 3):
            rows = tuple(scale * v for v in (1, 2, 3, 4, 6, 8))
            for C in subsets(rows):
                if not C:
                    continue
                _, _, ties, contacts = sweep(N, C)
                n_ties += ties
                n_contacts += contacts
                n_owners += sum(C)
                for Y in subsets(tuple(v for v in rows if v not in C)):
                    if not Y:
                        continue
                    identity(N, C, Y, Y)
                    n_cases += 1
                    if len(Y) > 1:
                        identity(N, C, Y, Y[1:])
                        n_cases += 1
    assert n_ties and n_contacts
    # A zero residue need not give a nonpositive summand on a slow row.
    assert identity(7, (1,), (6,), (6,)) == F(2, 63)
    # Reselecting after deletion changes an actual integral.
    assert identity(7, (3,), (1, 2), (2,)) == F(4, 63)
    assert identity(7, (3,), (2,), (2,)) == 0
    print("endpoint labels", n_owners, "owned ties", n_ties, "contacts", n_contacts)
    print("integral comparisons", n_cases, "plus three specific boundary tests")


def height(x, y):
    return max(x, y) // gcd(x, y)


def records(N, C, Y, probes, delta=F(1, 8), M=3):
    """Record list before choosing the partition of C or sampling E."""
    for x in C:
        for m in range(x):
            if not representative(C, x, m):
                continue
            t = F(N * m + 1, N * x)
            blockers = {v for v in C if v != x and
                        not owner_by_residue(N, (x, v), x, m)}
            for y in probes:
                if height(x, y) <= N or (m * y) % x == 0:
                    continue
                n, u = centre_data(N, y, t)
                if not representative(Y, y, n):
                    continue
                den = y // gcd(y, n)
                theta = max((F(y, v) for v in C if v % den == 0),
                            default=F(0))
                if not theta + delta <= abs(u) <= M - delta:
                    continue
                w = kernel(u, F(1), M) / (N * y)
                eligible = set()
                for v in C:
                    if min(height(x, v), height(y, v)) <= N:
                        continue
                    j, phase = centre_data(N, v, t)
                    if (abs(phase) <= 1 - delta and representative(C, v, j)
                            and len({F(m, x) % 1, F(n, y) % 1, F(j, v) % 1}) == 3):
                        eligible.add(v)
                # Independent reconstruction from all nearby real centres.
                direct = set()
                for v in C:
                    if min(height(x, v), height(y, v)) <= N:
                        continue
                    for j in range(v + 1):
                        c = F(j, v)
                        if abs(t - c) * v * N > 1 - delta:
                            continue
                        if any(z < v and (z * c).denominator == 1 for z in C):
                            continue
                        if c % 1 not in (F(m, x) % 1, F(n, y) % 1):
                            direct.add(v)
                assert eligible == direct and eligible <= blockers
                yield x, y, m, w, blockers, eligible


def reversal():
    N, C, Y, B = 8, (11, 13, 25), (41,), {11, 25}
    values = {}
    for x, y, m, w, blockers, eligible in records(N, C, Y, Y, F(1, 32), F(5, 2)):
        R = B & blockers if x in B else set()
        Q = eligible - B if x in B else eligible
        if Q:
            values[x, m] = (w, R, Q)
    assert values == {
        (11, 5): (F(27, 18040), set(), {13}),
        (11, 10): (-F(9, 18040), {25}, {13}),
        (25, 17): (F(51, 41000), set(), {13}),
        (25, 23): (-F(9, 8200), set(), {13}),
        (13, 2): (-F(3, 21320), set(), {25}),
        (13, 3): (-F(7, 4264), set(), {25}),
        (13, 4): (F(3, 21320), set(), {25}),
    }
    for p in (F(1), F(1, 10)):
        mean = sum(w * (1 - p) ** len(R) * (1 - (1 - p) ** len(Q))
                   for w, R, Q in values.values())
        assert mean == p * (F(1, 732875) - F(9, 18040) * (1 - p))
        assert (mean > 0) == (p == 1)
    for k, expected in ((1, -F(2917, 17589000)), (2, -F(2909, 17589000))):
        samples = list(combinations(C, k))
        mean = sum(w for E in samples for w, R, Q in values.values()
                   if R.isdisjoint(E) and not Q.isdisjoint(E)) / len(samples)
        assert mean == expected
    print("four-speed reversal", len(values), "records with an eligible witness")


def joint_fibres():
    """All labelled fibres from independent residues versus actual lifts."""
    configurations = fibres = unit_checks = 0
    for x in range(1, 13):
        for y in range(1, 13):
            if x == y:
                continue
            g, period = gcd(x, y), lcm(x, y)
            q, p = x // g, y // g
            for A in range(1, x + 1):
                if x % A:
                    continue
                for B in range(1, y + 1):
                    if y % B:
                        continue
                    configurations += 1
                    K = lcm(A, B)
                    law = [Counter() for _ in range(period)]
                    for m in range(x):
                        for n in range(y):
                            law[(p * m - q * n) % period][
                                gcd(m, x), gcd(n, y), m % A, n % B] += 1
                    for j, hist in enumerate(law):
                        fibres += 1
                        assert sum(hist.values()) == g
                        for k in (j, j - period):
                            lifted = Counter()
                            m0 = pow(p, -1, q) * k % q if q > 1 else 0
                            for m in range(m0, x, q):
                                n = (p * m - k) // q
                                assert p * m - q * n == k
                                lifted[gcd(m, x), gcd(n, y), m % A, n % B] += 1
                            assert hist == lifted
                        for unit in range(1, period, K):
                            if gcd(unit, period) == 1:
                                assert hist == law[unit * j % period]
                                unit_checks += 1
    # The extra unit digits can be necessary even when j mod K agrees.
    for j, expected in ((3, [(3, 3), (18, 19), (33, 35)]),
                        (-3, [(12, 13), (27, 29), (42, 45)])):
        fibre = [(m, n) for m in range(45) for n in range(48)
                 if 16 * m - 15 * n == j]
        assert fibre == expected
        assert [n % 3 for m, n in fibre if m % 9 == 0] == [1 if j > 0 else 2]
    # A concrete label-preserving switch at two actual endpoints.
    for m, expected in ((14, (7, -F(20, 101), F(331, 202), True)),
                        (6, (3, F(20, 101), -F(129, 202), False))):
        t = F(10 * m + 1, 2020)
        n, u = centre_data(10, 100, t)
        j, z = centre_data(10, 31, t)
        owns = (202, m) in sweep(10, (31, 202))[1]
        assert (n, u, z, owns) == expected
        assert (gcd(m, 202), gcd(n, 100), m % 2, n % 2) == (2, 1, 0, 1)
        assert len({F(m, 202), F(n, 100), F(j, 31)}) == 3
    print("joint configurations", configurations, "fibres", fibres,
          "unit comparisons", unit_checks)


def signed_tests():
    N = 11
    C, Y = (13, 17, 19, 23, 24, 31), (14, 18, 20, 21, 25)
    recs = list(records(N, C, Y, Y[1:]))
    # All sums in this block use a common integer scaling.
    scale = lcm(*(w.denominator for _, _, _, w, _, _ in recs))
    sets = [frozenset(e) for e in subsets(C)]
    probabilities = [F(0), F(3, 16), F(5, 16), F(1, 2), F(1)]
    both = multiple = reversed_sign = tests = polynomial = 0
    for B in sets:
        tests_by_record = []
        influence = dict.fromkeys(C, 0)
        for x, y, m, w, blockers, eligible in recs:
            R = B & blockers if x in B else frozenset()
            Q = eligible - B if x in B else eligible
            assert R.isdisjoint(Q)
            both += int(bool(R and Q))
            multiple += int(len(Q) > 1)
            weight = int(w * scale)
            for v in R | Q:
                influence[v] += abs(weight)
            tests_by_record.append((x, m, weight, R, Q))
        totals = {}
        for E in sets:
            score = 0
            for x, m, weight, R, Q in tests_by_record:
                rows = tuple(sorted((E & B) | {x}))
                owns = x not in B or (x, m) in sweep(N, rows)[1]
                assert owns == E.isdisjoint(R)
                used = owns and not E.isdisjoint(Q)
                if E == C:
                    actual = (x, m) in sweep(N, C)[1]
                    assert int(used) == (int(owns) - int(actual)) * bool(Q)
                if used:
                    score += weight
            totals[E] = score
            tests += 1
        for E in sets:
            if totals[frozenset(C)] > 0 and totals[E] < 0:
                reversed_sign += 1
            for v in C:
                assert abs(totals[E] - totals[E ^ {v}]) <= influence[v]
        for p in probabilities:
            z = 1 - p
            mean = sum(p ** len(E) * z ** (len(C) - len(E)) * totals[E]
                       for E in sets)
            pred = sum(w * (z ** len(R) - z ** (len(R) + len(Q)))
                       for _, _, w, R, Q in tests_by_record)
            assert pred == mean
            polynomial += 1
    assert both and multiple and reversed_sign
    print("records", len(recs), "signed samples", tests, "Bernoulli means", polynomial)
    print("both tests nonempty", both, "multiple witnesses", multiple,
          "positive full and negative sample", reversed_sign)


def valuation(d, p):
    a = 0
    while d % p == 0:
        a += 1
        d //= p
    return a


def image_weights():
    """Check inverse weights for every time, including image interval ends."""
    N = 19
    table = (6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 25,
             27, 28, 32, 36, 40, 45, 48, 49)
    reps = {}
    for v in table:
        for n in range(v):
            reps.setdefault(F(n, v), v)
    images = {}
    same = cross = reduced = nontrivial = 0
    for c1, i in reps.items():
        for c2, j in reps.items():
            if c1 == c2:
                continue
            # Choose the only possible lift at which the arcs can intersect.
            d2 = c2 - ((c2 - c1 + F(1, 2)) // 1)
            lo = max(c1 - F(1, N * i), d2 - F(1, N * j))
            hi = min(c1 + F(1, N * i), d2 + F(1, N * j))
            if lo > hi:
                continue
            for p in (2, 3, 5, 7):
                a, a2 = valuation(c1.denominator, p), valuation(c2.denominator, p)
                if a > a2:
                    continue
                for b in range(p ** a):
                    if a and b % p == 0:
                        continue
                    shift = F(b, p ** a)
                    out1 = (p * c1 + shift) % 1
                    out2 = (p * d2 + shift) % 1
                    assert out1 != out2 and out1.denominator == c1.denominator
                    if a == a2:
                        assert out2.denominator == c2.denominator
                        assert reps[out1] == i and reps[out2] == j
                        t = p * lo + shift
                        n1, n2 = centre_data(N, i, t)[0], centre_data(N, j, t)[0]
                        assert j * n1 - i * n2 == p * i * j * (c1 - d2)
                        same += 1
                    else:
                        if out2.denominator * p != c2.denominator:
                            assert a > 0 and a2 == a + 1
                            continue
                        assert j % p == 0 and (j // p * out2).denominator == 1
                        cross += 1
                        reduced += int(a2 >= a + 2)
                    nontrivial += int(a > 0)
                    key = (p, a == a2, out1, out2)
                    arcs = images.setdefault(key, [])
                    # Split a wrapped closed image arc at the integer cut.
                    L = (p * lo + shift) % 1
                    R = L + p * (hi - lo)
                    mass = F(1, p ** a)
                    arcs.append((L, min(1, R), mass))
                    if R >= 1:
                        arcs.append((F(0), R - 1, mass))
    multiple = 0
    for arcs in images.values():
        events = []
        for L, R, mass in arcs:
            events.extend(((L, 0, mass), (R, 1, -mass)))
        total = F(0)
        active = 0
        maximum = 0
        for t, side, mass in sorted(events):
            total += mass
            active += 1 - 2 * side
            maximum = max(maximum, active)
            assert 0 <= total <= 1, (arcs, t, total)
        assert total == 0
        multiple += int(maximum > 1)
    assert same and cross and reduced and nontrivial and multiple
    print("prime maps", same, "equal valuation and", cross, "cross valuation")
    print("image groups", len(images), "with overlapping inverse branches", multiple)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so all checks are active")
    endpoints()
    reversal()
    joint_fibres()
    signed_tests()
    image_weights()
