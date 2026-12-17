"""Exact finite arithmetic for the four-row and five-row determinant argument.

Run with Python 3.9 or later. This checks the numerical identities and several
small nonzero determinants. It does not sample or verify a near-covering table.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, prod
from random import Random


def direct(cap):
    """Count level sizes and ordered blocks by listing the whole box."""
    degree, rem = divmod(sum(cap), 2)
    assert not rem
    hist = Counter()
    blocks = Counter()
    basis = []
    for exponent in product(*(range(k + 1) for k in cap)):
        h = sum(exponent)
        hist[h] += 1
        if h == degree:
            basis.append(exponent)
            blocks[exponent[2:]] += 1
    r = len(basis)
    t = sum(i * (hist[i] - hist[i - 1]) for i in range(1, degree + 1))
    b = sum(comb(j, 2) for j in blocks.values())
    return (r, t, b), basis


def polynomial_count(cap):
    """Inclusion-exclusion on all upper bounds at the middle degree."""
    s = sum(cap) // 2
    n = len(cap)
    rank, lower_sum = 0, 0
    for mask in product((0, 1), repeat=n):
        excess = sum(m * (width + 1) for m, width in zip(mask, cap))
        sign = (-1) ** sum(mask)
        if excess <= s:
            rank += sign * comb(n - 1 + s - excess, n - 1)
            lower_sum += sign * comb(n - 1 + s - excess, n)
    return rank, s * rank - lower_sum


def four(k, l):
    """Check four-row counts using inclusion-exclusion and binomial sums.

    The number of possible leading coordinates is k+1-j at displacement j.
    Expanding binomial(k+1-j, 2) gives the moments in the paper. We check it
    here using the separate identity 2B = sum n(n-1) over tails.
    """
    assert 1 <= l <= k
    r, t = polynomial_count((k, k, l, l))
    d0 = (l + 1) ** 2
    d1 = l * (l + 1) * (l + 2) // 3
    d2 = l * (l + 1) ** 2 * (l + 2) // 6
    assert r == (k + 1) * d0 - d1
    assert 2 * t == (2 * (k + l) + 1) * r - (k + 1) ** 2 * d0
    double = k * (k + 1) * d0 - (2 * k + 1) * d1 + d2
    # Alternative count by tails, with h=l-j and h+1 ordered pairs.
    # sum_{h=0}^{l-1} (h+1)(k-l+h)(k-l+h+1) has degree four in l.
    base = k - l
    off = (2 * comb(l + 1, 3) + 6 * comb(l + 1, 4)
           + (2 * base + 1) * 2 * comb(l + 1, 3)
           + base * (base + 1) * comb(l + 1, 2))
    assert double == k * (k + 1) * (l + 1) + 2 * off
    assert double % 2 == 0
    return r, t, double // 2


def margin(k, l, eps, layers, power):
    r, t, b = four(k, l)
    sr = (k + l) * r
    assert 1 - 2 * F(".144") - eps > 0
    assert F(4 * r + 1, layers * r) < eps / 2
    return (power * t + (1 - eps) * b - 2 * sr,
            2 * sr - 4 * b, sr - t - F(b, 2), sr - F(b, 2), t)


def bareiss(matrix):
    """Determinant via fraction-free elimination."""
    a = [row[:] for row in matrix]
    n = len(a)
    sign, last = 1, 1
    for k in range(n - 1):
        pivot_row = next(i for i in range(k, n) if a[i][k])
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j], rem = divmod(pivot * a[i][j] - a[i][k] * a[k][j], last)
                assert not rem
        last = pivot
    return sign * a[-1][-1]


def test_det(cap, seed):
    """Use q=36 and D=35 with only the first ratio fixed modulo D."""
    q, d = 36, 35
    rng = Random(seed)
    cap = tuple(cap)
    (r, t, b), basis = direct(cap)
    units = [x for x in range(1, q * d) if gcd(x, q * d) == 1]
    row_unit = [rng.choice(units) for _ in cap]
    ratios, matrix = [], []
    for _ in range(r):
        col_unit = rng.choice(units)
        targets = [rng.choice(units) % d for _ in cap]
        targets[0] = 2 * targets[1] % d
        row = []
        for u, w in zip(row_unit, targets):
            den = rng.choice(units)
            num = den * u * col_unit % q
            num += q * ((den * w - num) * pow(q, -1, d) % d)
            num += rng.randrange(-7, 8) * q * d
            g = gcd(num, den)
            row.append((num // g, den // g))
            assert gcd(num * den, q * d) == 1
            assert (num - den * u * col_unit) % q == 0
            assert (num - den * w) % d == 0
        ratios.append(targets[2] * pow(targets[1], -1, d) % d)
        matrix.append([
            prod(num**e * den**(c-e) for (num, den), c, e in zip(row, cap, exponent))
            for exponent in basis
        ])
    assert len(set(ratios)) > 1
    det = bareiss(matrix)
    assert det and det % (q**t * d**b) == 0
    return r


def main():
    checks = 0
    for k in range(1, 17):
        for l in range(1, k + 1):
            assert four(k, l) == direct((k, k, l, l))[0]
            checks += 1
    print("Small four-row capacity pairs:", checks)
    assert four(1000, 600) == (289201801, 281905600900, 119256670400)
    large = margin(1000, 600, F(".0005"), 20000, F("2.856"))
    assert large == (-F(5631624824, 5), 448419081600,
                     121188945500, 403094546400, 281905600900)
    assert large[0] + F(".003") * large[1] == 218932280
    decimal = margin(10**9, 589454000, F(1, 10**9), 10**10, F("2.85894542"))
    assert decimal[0] == F(396129592503088075923283686775029, 10**6)
    assert min(decimal[1:4]) > 10**34
    print("Four-row surplus at lambda=.003 and the decimal comparison: passed")
    cap = (16, 16, 8, 8, 8)
    (r, t, b), _ = direct(cap)
    assert (r, t) == polynomial_count(cap)
    assert b == sum(comb(17 - abs(i + j + k - 12), 2)
                    for i, j, k in product(range(9), repeat=3))
    assert (r, t, b) == (9753, 172620, 62874)
    assert F(4 * r + 1, 1000 * r) < F(".005")
    assert 1 - 5 * F(".144") / 2 - F(".01") > 0
    five = (F("2.856") * t + F(".99") * b - 56 * r,
            56 * r - 5 * b, 28 * r - t - F(b, 2), 28 * r - F(b, 2), t)
    assert five == (F(453999, 50), 231798, 69027, 241647, 172620)
    print("Five-row section, 210681 exponent tuples:", r, t, b)
    coeff = (947 * F("2.856") + 318 - 2 * 1204,
             2 * 1204 - 5 * 318, 1204 - 947 - 159, 1204 - 159, 947)
    assert coeff == (F("614.632"), 818, 98, 1045, 947)
    assert coeff[0] / 510 - F(6, 5) == F(329, 63750)
    print("Quotient excess per total coordinate degree over 6/5:", F(329, 63750))
    dims = []
    for seed in range(4):
        for cap in ((2, 2, 1, 1), (2, 2, 2, 1, 1)):
            dims.append(test_det(cap, seed))
    print("Nonzero determinant checks with q=36, D=35, by dimension:", dict(Counter(dims)))


if __name__ == "__main__":
    main()
