"""Exact numerical checks for the five-coordinate determinant audit.

Standard library only. This program performs finite arithmetic tests.
"""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod


def positive(value):
    return max(value, 0)


def truncated(value, power):
    return positive(value) ** power / F(factorial(power))


def restricted(value, power):
    return comb(value + power, power) if value >= 0 else 0


def subsets(dimension):
    return product((False, True), repeat=dimension)


def subset_sum(subset, values):
    return sum(val for bit, val in zip(subset, values) if bit)


def counts(caps, level):
    """Return the rank, common Taylor index and auxiliary index.

    Pairs of distinct powers in a fibre are counted by their positive
    difference j. Inclusion-exclusion and the hockey-stick identity then
    count all these pairs at once.
    """
    dim = len(caps)
    small = min(level, sum(caps) - level)
    rows = lower = auxiliary = 0
    limit = min(caps[:2])
    for subset in subsets(dim):
        size = sum(subset)
        sign = (-1) ** size
        total = subset_sum(subset, caps) + size
        a = level - total
        rows += sign * restricted(a, dim - 1)
        lower += sign * restricted(small - 1 - total, dim)
        direction = sum(subset[:2]) - 1
        if direction == -1:
            value = restricted(a - 1, dim) - restricted(a - limit - 1, dim)
        elif direction == 1:
            value = restricted(a + limit, dim) - restricted(a, dim)
        else:
            value = limit * restricted(a, dim - 1)
        auxiliary += sign * value
    assert rows > 0 and auxiliary >= 0
    return rows, small * rows - lower, auxiliary


def explicit_counts(caps, level):
    """Small tests by direct enumeration of every monomial."""
    rows = [0] * (sum(caps) + 1)
    seen = {}
    for vector in product(*(range(c + 1) for c in caps)):
        degree = sum(vector)
        rows[degree] += 1
        if degree == level:
            rest = vector[2:]
            seen[rest] = seen.get(rest, 0) + 1
    v = min(level, sum(caps) - level)
    return (rows[level],
            sum(j * (rows[j] - rows[j - 1]) for j in range(1, v + 1)),
            sum(comb(size, 2) for size in seen.values()))


def five_limit(m, f):
    """Differentiate the section by finite shifts, including off-centre f."""
    caps = (F(1), F(1), F(1, 2), F(1, 2), F(1, 2))
    s = sum(caps) / 2
    volume = rank = auxiliary = F(0)
    for subset in subsets(5):
        sign = (-1) ** sum(subset)
        a = s - subset_sum(subset, caps)
        delta = f - subset_sum(subset, m)
        step = sum(subset[:2]) - 1
        volume += sign * truncated(a, 4)
        rank += sign * delta * truncated(a, 3)
        if step:
            integral = (truncated(a + step, 4) - truncated(a, 4)) / step
        else:
            integral = truncated(a, 3)
        auxiliary += sign * delta * integral
    derivative = prod(caps) * sum(mi / ci for mi, ci in zip(m, caps))
    taylor = s * rank + F(sum(m), 2) * volume - derivative / 2
    return volume, rank, taylor, auxiliary


def leading_term(values, degree):
    """Exact Newton coefficient for a polynomial along k of step 4."""
    for _ in range(degree):
        values = [b - a for a, b in zip(values, values[1:])]
    assert len(values) > 1 and len(set(values)) == 1
    return F(values[0], factorial(degree) * 4 ** degree)


def finite_difference_checks():
    checks = 0
    for m in [(1, 1, 1, 1, 1), (1, 2, 3, 4, 5), (16, 3, 8, 7, 5),
              (1, 16, 8, 8, 1), (16, 16, 8, 8, 8)]:
        for f in sorted({max(m), sum(m) // 2, sum(m) - 1}):
            volume, rank, taylor, auxiliary = five_limit(m, f)
            assert five_limit(m, f) == five_limit(m, 0)
            exact = []
            for k in range(512, 544, 4):
                caps = k, k, k // 2, k // 2, k // 2
                s = 7 * k // 4
                r, t, b = counts(caps, s)
                reduced = tuple(c - mi for c, mi in zip(caps, m))
                rn, tn, bn = counts(reduced, s - f)
                exact.append((rn, r - rn, t - tn, b - bn))
            for i, (coef, degree) in enumerate(zip(
                    (volume, rank, taylor, auxiliary), (4, 3, 4, 4))):
                assert leading_term([row[i] for row in exact], degree) == coef
            checks += 1
    return checks


def check_fixed_capacities():
    """Independently check the finite choices in the article."""
    for K, L, high, eps in [(1000, 600, F(2856, 1000), F(5, 10**4)),
                            (10**9, 589454000, F(285894542, 10**8), F(1, 10**9))]:
        s = K + L
        r, t, b = counts((K, K, L, L), s)
        slack = high * t + (1 - eps) * b - 2 * s * r
        coefs = 2 * s * r - 4 * b, s * r - t - F(b, 2), s * r - F(b, 2)
        if K == 1000:
            assert (r, t, b) == (289201801, 281905600900, 119256670400)
            assert coefs == (448419081600, 121188945500, 403094546400)
            assert slack == -F(5631624824, 5)
            assert slack + F(3, 1000) * coefs[0] == 218932280
        else:
            assert min(coefs) > 10**34
            assert slack == F(396129592503088075923283686775029, 10**6)
        print("Fixed four-row capacities and constant term", K, L, slack)


def main():
    direct = 0
    for caps in product(range(3), repeat=5):
        for level in range(sum(caps) + 1):
            assert counts(caps, level) == explicit_counts(caps, level)
            direct += 1
    print("Small monomial sections", direct)
    caps = (16, 16, 8, 8, 8)
    r, t, b = counts(caps, 28)
    assert (r, t, b) == explicit_counts(caps, 28) == (9753, 172620, 62874)
    print("Five-coordinate initial section", r, t, b)
    forcing = (F(2813, 1000) * t + F(99, 100) * b - 56 * r,
               56 * r - 5 * b, 28 * r - t - F(b, 2), 28 * r - F(b, 2))
    assert forcing == (F(41433, 25), 231798, 69027, 241647)
    assert forcing[0] + F(43, 1000) * t == F(453999, 50)
    assert F(4 * r + 1, 1000 * r) < F(1, 200)
    print("Determinant slack", *forcing)
    u = F(59, 100)
    A = 1 - u / 3
    B = (1 + u) * A - F(1, 2)
    C = (1 - 2 * u / 3 + u * u / 6) / 2
    xi = (3 * B + C - 2 * (1 + u) * A) / B
    comp = ((2 * (1 + u) * A - 4 * C) / B, (1 - C) / (2 * B),
            ((1 + u) * A - C / 2) / B)
    assert xi == F(13157, 93276) and F(144, 1000) - xi < F(3, 1000)
    assert comp[0] > 1 and comp[1] > F(1, 3) and comp[2] > 1
    print("Four-coordinate restriction", xi, *comp)
    k = 400
    for delta in range(6):
        scale = k + 100 * delta
        c = scale, scale, 59 * scale // 100, 59 * scale // 100
        rank, order, aux = counts(c, sum(c) // 2)
        # The leading coefficients here can also be read by finite differences.
        if delta == 0:
            four = []
        four.append((rank, order, aux))
    for col, degree, goal in ((0, 3, A), (1, 4, B), (2, 4, C)):
        values = [row[col] for row in four]
        for _ in range(degree):
            values = [b_ - a_ for a_, b_ in zip(values, values[1:])]
        assert len(set(values)) == 1
        assert F(values[0], factorial(degree) * 100 ** degree) == goal * u * u
    v, r, t, b = five_limit((1,) * 5, 1)
    print("Quotient coefficients V, r, T, B", v, r, t, b)
    sr = F(7, 4) * r
    const = (F(2856, 1000) * t + b - 2 * sr) / v
    coeff = ((2 * sr - 5 * b) / v, (sr - t - b / 2) / v,
             (sr - b / 2) / v, t / v)
    assert coeff == (F(409, 51), F(49, 51), F(1045, 102), F(947, 102))
    assert const == F(573911, 102000) + F(43, 1000) * coeff[-1]
    assert const > F(602, 100)
    print("Lower bound at Q = 2.856 - ell + E", const, *coeff)
    print("Gap above 6", const - 6)
    print("Off-centre quotient tests", finite_difference_checks())
    check_fixed_capacities()


if __name__ == "__main__":
    main()
