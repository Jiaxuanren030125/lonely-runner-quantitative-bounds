"""Finite confirmation of the seven records and the sign change in supp:reversal.

This local check is independent of the historical suite. It enumerates centres
as rational points and intersects them with the designated endpoint on the
real line. No theorem on near covers is being tested.
"""

from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd


N = 8
B = (11, 25)
V = (13,)
C = B + V
y = 41
M = F(5, 2)
delta = F(1, 32)


def representative(c):
    return min((v for v in C if (c * v).denominator == 1), default=None)


def nearby(v, t, width):
    centres = [F(j, v) for j in range(v + 1)
               if abs(t - F(j, v)) <= width / (N * v)]
    assert len(centres) <= 1
    return centres[0] if centres else None


def high(v, w):
    return max(v, w) > N * gcd(v, w)


def enumerate_records():
    for x in C:
        assert high(x, y)
        for m in range(x):
            cx = F(m, x)
            if representative(cx) != x or (cx * y).denominator == 1:
                continue
            t = cx + F(1, N * x)
            cy = nearby(y, t, M - delta)
            if cy is None:
                continue
            u = N * y * (t - cy)
            owner = representative(cy)
            theta = F(y, owner) if owner else F(0)
            if abs(u) < theta + delta:
                continue
            R, Q = [], []
            for v in C:
                if v == x:
                    continue
                cv = nearby(v, t, F(1))
                if cv is None:
                    continue
                if x in B and v in B:
                    if cv + F(1, N * v) > t or v < x:
                        R.append(v)
                    continue
                if representative(cv) != v or abs(t - cv) * N * v > 1 - delta:
                    continue
                if high(x, v) and high(y, v) and len({cx % 1, cy % 1, cv % 1}) == 3:
                    Q.append(v)
            if Q:
                # Evaluate the odd kernel by integrating its two constant slopes.
                w = ((1 - 1 / M) * min(abs(u), 1) - max(abs(u) - 1, 0) / M)
                yield x, m, int(y * cy), u, tuple(R), tuple(Q), w / (N * y) * (1 if u > 0 else -1)


records = list(enumerate_records())
assert len(records) == 7
for line in records:
    print(*line)


def discrepancy(E):
    return sum((w for _, _, _, _, R, Q, w in records
                if E.isdisjoint(R) and not E.isdisjoint(Q)), F(0))


means = [sum(discrepancy(set(E)) for E in combinations(C, k)) / comb(len(C), k)
         for k in range(len(C) + 1)]
assert means == [F(0), -F(2917, 17589000), -F(2909, 17589000), F(1, 732875)]
print("fixed-size means", *(str(m) for m in means))
for p in (F(0), F(1, 10), F(1, 2), 1 - F(8, 2925), F(1)):
    value = sum(comb(3, k) * p**k * (1 - p)**(3 - k) * m
                for k, m in enumerate(means))
    assert value == p * (F(1, 732875) - F(9, 18040) * (1 - p))
    if p == F(1, 10):
        assert value == -F(5249, 117260000)
print("PASS", len(records), "records with a qualifying blocker, 8 subsets, 5 sampling rates")
