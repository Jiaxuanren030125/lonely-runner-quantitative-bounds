"""Exact finite checks for the integer family and the two relaxed models.

No enumeration here proves an asymptotic estimate or realizes the interval
model by integer speeds. Standard library only.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial

PATTERNS = (
    ("0001222", 175), ("0001001", 3416), ("0010402", 105),
    ("0001231", 278), ("0010101", 490), ("0120202", 16),
)


def integer_family():
    sizes = (2, 3, 4, 6, 8, 12, 20)
    rows = frequencies = 0
    for h in sizes:
        n = 40*h*h
        p = d = n**8 * factorial(2*h)
        t0 = d*n**10 + 1
        den = 2*p*t0
        background = {p*(t0+j*d) for j in range(1, 19*h*h+1)}
        y = set()
        targets = set()
        for i in range(1, 21*h+1):
            a = p*(t0+i*d)
            for b in range(h, 2*h):
                assert a % b == 0
                y.add(a//b)
                assert 5*h*b <= n//4
            targets.update(k*a for k in range(1, 5*h+1))
        w = background | y
        assert len(y) == 21*h*h and len(w) == n
        assert all(n*min(v % den, (-v) % den) > den for v in w)
        assert len(targets) == 105*h*h
        assert Q(len(targets)*h*h, n*n) == Q(21, 320)
        if h <= 4:
            mult = Counter(k*v for v in y for k in range(1, n//4+1))
            assert all(mult[f] == h for f in targets)
            frequencies += len(targets)
        rows += n
    return len(sizes), rows, frequencies


def event_model():
    mu = Q(3, 2)
    cases = 0
    for n in (64, 256, 1024):
        nu = Q(9, 4)-Q(3, n)
        for e in (Q(1, 48), Q(1, 64), Q(1, 120)):
            p = {2: e, 4: Q(1, 12)-e+Q(1, n), 5: Q(1, 16)+e/2-Q(3, 4*n)}
            p[1] = 1-sum(p.values())
            q = {3: (nu-mu)/3, 2: (2*mu-nu)/2}
            q[0] = 1-sum(q.values())
            for law in (p, q):
                assert min(law.values()) >= 0
                assert sum(k*v for k, v in law.items()) == mu
                assert sum(k*(k-1)*v for k, v in law.items()) == nu
            r = e/4
            a2, a4 = (3*mu-nu)*r/2, (nu-mu)*r/2
            assert nu*r*r <= a2 <= p[2] and 0 <= a4 <= p[4]
            assert a2+a4 == mu*r and a2+3*a4 == nu*r
            cases += 1
    return cases


def interval_model():
    law, ranks = Counter(), Counter()
    moments = [0]*6
    for digits, weight in PATTERNS:
        a = list(map(int, digits))
        ids = [j for j, v in enumerate(a) if v]
        assert max(y-x for x, y in zip(ids, ids[1:]+[ids[0]+7])) <= 4
        values = [1, sum(a), sum(t*(t-1) for t in a)]
        values.extend(sum(a[j]*a[(j+k) % 7] for j in range(7)) for k in (1, 2, 3))
        moments = [u+weight*v for u, v in zip(moments, values)]
        for j in range(7):
            A, B, C = a[j], a[j-5], sum(a[j-i] for i in range(1, 5))
            w = Q(weight, 4480*7)
            for left in range(A+1):
                for right in range(B+1):
                    beta = Q(factorial(left+B-right)*factorial(A-left+right),
                             factorial(A+B+1))
                    law[C+left+right] += w*comb(A, left)*comb(B, right)*beta
            # Independent count via the rank of a uniform observation.
            for r in range(A+B+1):
                for subset in combinations(range(A+B), r):
                    k = C+B+sum(1 if u < A else -1 for u in subset)
                    ranks[k] += w/((A+B+1)*comb(A+B, r))
    assert moments == [4480, 12320, 4840, 4840, 4840, 4840]
    assert law == ranks and sum(law.values()) == 1
    nums = [0, 832274, 787299, 78373, 34073, 38043, 53264, 58274]
    assert [1881600*law[k] for k in range(8)] == nums
    u, x = Q(55, 28), Q(28, 55)
    assert sum(k*v for k, v in law.items()) == u
    assert sum(k*(k-1)*v for k, v in law.items()) == u*u
    other = {0: Q(49, 192), 3: Q(44, 192), 4: Q(99, 192)}
    assert sum(other.values()) == 1
    assert sum(k*v for k, v in other.items()) == Q(11, 4)
    assert sum(k*(k-1)*v for k, v in other.items()) == Q(11, 4)**2
    value = sum((k-1)*x**k*v for k, v in law.items())
    assert value == Q(158285094563439, 1217948187500000)
    assert Q(27, 28)*value > Q(12531, 100000)
    return value


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    sizes, rows, frequencies = integer_family()
    print(f"Integer family: {sizes} sizes, {rows} rows, {frequencies} target multiplicities enumerated.")
    print(f"Marked events: {event_model()} finite parameter pairs.")
    print(f"Interval model: six patterns, two exact count laws agree, conditional score {interval_model()}.")
