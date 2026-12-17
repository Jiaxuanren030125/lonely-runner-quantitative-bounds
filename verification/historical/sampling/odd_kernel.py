"""Compare exact integrals and right endpoint jumps of a compact odd kernel.

For each table both folded and unfolded masks are tested. The kernel radius
is 3/4 for odd probe rows and 1 for even rows. This tests an identity with
fixed weights, separately from any use of the identity in a limit theorem.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

zero, half, one = Q(0), Q(1, 2), Q(1)
stats = Counter()


def flags(N, C, x):
    """Use all other rows, including those starting a hit at the endpoint."""
    labels = []
    for m in range(x):
        for v in C:
            r = (v * (N * m + 1)) % (N * x)
            if r < x or r >= (N - 1) * x or (r == x and v < x):
                labels.append(0)
                break
        else:
            labels.append(1)
    return labels


def near(a):
    return int((a + half) // 1)


def retain(Y, y, n):
    d = y // gcd(y, n)
    return not any(v < y and v % d == 0 for v in Y)


def kernel(u, r, M):
    s = abs(u)
    a = min(s, r) - r * min(s, M) / M
    return a if u >= 0 else -a


def cells(N, C):
    # Integrate the open cells defined by all true C endpoints.
    owners = defaultdict(list)
    cuts = {zero, one}
    for x in C:
        for m in range(x):
            for s in (1, -1):
                t = Q(N * m + s, N * x) % 1
                cuts.add(t)
                if s == 1:
                    owners[t].append((x, m))
    cuts = sorted(cuts)
    gaps = []
    used = set()
    for a, b in zip(cuts, cuts[1:]):
        t = (a + b) / 2
        if all(abs(v*t - near(v*t)) > Q(1, N) for v in C):
            gaps.append((a, b))
            assert owners[a]
            used.add(min(owners[a]))
            stats["owned_ties"] += len(owners[a]) > 1
    for x in C:
        labels = flags(N, C, x)
        assert labels == [int((x, m) in used) for m in range(x)]
        stats["checked_endpoints"] += x
    return gaps, used


def overlap(gaps, c, w):
    return sum((max(zero, min(b, c+w) - max(a, c-w)) for a, b in gaps), zero)


def identity(N, C, Y):
    assert len(C) + len(Y) <= N and not set(C).intersection(Y)
    M = Q(5, 2)
    gaps, used = cells(N, C)
    for folded in (False, True):
        direct = jump = zero
        for y in Y:
            r = Q(3, 4) if y % 2 else one
            for n in range(y + 1):
                if folded and not retain(Y, y, n):
                    stats["omitted_lifts"] += 1
                    continue
                c = Q(n, y)
                direct += overlap(gaps, c, r/(N*y)) - r/M*overlap(gaps, c, M/(N*y))
            for x, m in used:
                t = Q(N*m+1, N*x)
                n = near(y*t)
                if folded and not retain(Y, y, n):
                    continue
                u = N*(y*t-n)
                term = -2*kernel(u, r, M)/(N*y)
                jump += term
                if m*y % x == 0 and term > 0:
                    assert Q(y, x) >= N-M and gcd(x, y) <= Q(y, N-M)
                    stats["wrapped_positive_zero"] += 1
        assert direct == jump, (N, C, Y, folded, direct, jump)
        stats["integrals"] += 1
        stats["nonzero_integrals"] += jump != 0


def label(m, n, x, y, A, B):
    return gcd(x, m), gcd(y, n), m % A, n % B


def switch():
    N, x, y, v = 10, 202, 100, 31
    m0, m1 = 14, 6
    j = flags(N, (x, v), x)
    assert j[m0] == 1 and j[m1] == 0
    sig = []
    for m in (m0, m1):
        t = Q(N*m+1, N*x)
        n, k = near(y*t), near(v*t)
        sig.append((N*(y*t-n), N*(v*t-k), label(m, n, x, y, 2, 2)))
        assert len({Q(m, x), Q(n, y), Q(k, v)}) == 3
    assert sig[0][0] == -sig[1][0] == -Q(20, 101)
    assert sig[0][2] == sig[1][2] == (2, 1, 0, 1)
    assert abs(sig[0][1]) > 1 > abs(sig[1][1])
    assert 2 % (x // gcd(x, v))
    assert (sig[0][1], sig[1][1]) == (Q(331, 202), -Q(129, 202))


def balance():
    # For each tested K, compare the two polynomials at K+2 points.
    for K in range(1, 11):
        for a in range(K+2):
            p = Q(a, K+1)
            b = sum((1-p)**k for k in range(K+1))
            for f in (0, 1):
                assert f*b == 1-(1-p)**(K+1) - b*(p-f)
                stats["potential_tests"] += 1


if __name__ == "__main__":
    for N in (6, 7, 8, 10, 12):
        for C in combinations(range(1, 9), 3):
            Y = tuple(i for i in (3, 6, 9, 12, 15, 18) if i not in C)[:3]
            identity(N, C, Y)
    for C, Y in (((2, 101), (1, 7, 14)), ((31, 202), (50, 100)), ((1, 4), (9, 17))):
        identity(10, C, Y)
    balance()
    switch()
    assert stats == dict(
        checked_endpoints=4121, integrals=566, nonzero_integrals=564,
        omitted_lifts=2528, owned_ties=8, potential_tests=150,
        wrapped_positive_zero=290,
    )
    print(f"PASS {stats['integrals']} integrals, {stats['checked_endpoints']} endpoints, "
          f"{stats['potential_tests']} polynomial evaluations, one ownership switch")
