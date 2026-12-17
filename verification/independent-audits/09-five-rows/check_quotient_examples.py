"""Finite stress tests for complementary minors and Taylor content.

All cases are exact. They test local lattice formulas, not the global
assumptions on how many labels a projected relation can cover.
"""

from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, prod
from random import Random

from check_audit import counts


def determinant(matrix):
    """Fraction-free elimination with integral divisions."""
    rows = [list(row) for row in matrix]
    size = len(rows)
    sign = previous = 1
    for j in range(size - 1):
        pos = next((i for i in range(j, size) if rows[i][j]), None)
        if pos is None:
            return 0
        if pos != j:
            rows[j], rows[pos] = rows[pos], rows[j]
            sign *= -1
        pivot = rows[j][j]
        for i in range(j + 1, size):
            lead = rows[i][j]
            for k in range(j + 1, size):
                updated = pivot * rows[i][k] - lead * rows[j][k]
                assert updated % previous == 0
                rows[i][k] = updated // previous
        previous = pivot
    return sign * rows[-1][-1]


def section(caps, level):
    return [e for e in product(*(range(c + 1) for c in caps))
            if sum(e) == level]


def add_product(out, a, i, j, k, l):
    for v, w, sign in ((i, k, 1), (i, l, -1), (j, k, -1), (j, l, 1)):
        assert v != w
        ex = tuple(int(u in (v, w)) for u in range(5))
        out[ex] = out.get(ex, 0) + a * sign


def examples(q, D, a, b, seed):
    """F = a (T1-T2)(T3-T4) + b (T3-T5)(T2-T4).

    At U=(1,1,1,1,1), F(U+qZ)=q^2 F(Z) exactly. All points have this
    reduction up to a variable unit. At T1=T2 the auxiliary content
    equals the content of b (T3-T5)(T2-T4).
    """
    assert gcd(q, D) == gcd(a, b) == gcd(b, q * D) == 1
    rng = Random(seed)
    caps = (2, 2, 2, 1, 1)
    shifted = tuple(c - 1 for c in caps)
    total = 4
    full = section(caps, total)
    small = section(shifted, total - 2)
    r, t, B = counts(caps, total)
    rs, ts, Bs = counts(shifted, total - 2)
    assert r == len(full) and rs == len(small) and ts > 0 and Bs > 0
    h = r - rs
    required = q ** (t - ts - 2 * rs) * D ** (B - Bs)

    # Exact matrix for multiplication by F.
    poly = {}
    add_product(poly, a, 0, 1, 2, 3)
    add_product(poly, b, 2, 4, 1, 3)
    kernel = [[poly.get(tuple(i - j for i, j in zip(e, f)), 0)
               for f in small] for e in full]
    minors = {}
    for positions in combinations(range(r), rs):
        minor = determinant([kernel[i] for i in positions])
        if minor:
            minors.setdefault(abs(minor), positions)
    assert gcd(*minors) == 1 and len(minors) > 1

    evaluations = []
    seen_denominator = False
    for _ in range(10000):
        t2 = rng.randint(2, 400)
        z = rng.randint(1, 31)
        t4 = t2 - q * z
        t1 = t2 + q * D * rng.randint(1, 20)
        t3 = t4 + q * rng.randint(-19, 22)
        if gcd(z * t1 * t2 * t3 * t4, q * D) > 1:
            continue
        t5 = F(t3) + F(a * (t1 - t2) * (t3 - t4), b * (t2 - t4))
        if gcd(t5.numerator * t5.denominator, q * D) > 1:
            continue
        assert a * (t1 - t2) * (t3 - t4) + b * (t3 - t5) * (t2 - t4) == 0
        assert (t5.numerator - t2 * t5.denominator) % q == 0
        seen_denominator |= t5.denominator > 1
        # m_5=1 forces a genuine negative denominator exponent.
        gradient = F(-b * (t2 - t4), t5.denominator)
        assert gradient != 0 and gradient.denominator == 1
        assert gradient.numerator % q == 0
        point = tuple(map(F, (t1, t2, t3, t4, t5)))
        evaluation = [prod(v.numerator**i * v.denominator**(c - i)
                           for v, i, c in zip(point, e, caps))
                      for e in full]
        for col in zip(*kernel):
            assert sum(v * k for v, k in zip(evaluation, col)) == 0
        evaluations.append(evaluation)
        if len(evaluations) == h:
            break
    assert len(evaluations) == h and seen_denominator

    checked = []
    for factor, positions in minors.items():
        minor = abs(determinant([[v for i, v in enumerate(row)
                                  if i not in positions]
                                 for row in evaluations]))
        assert minor > 0 and minor % factor == 0
        delta = minor // factor
        assert delta % required == 0
        checked.append(delta)
    assert len(set(checked)) == 1
    return h, t - ts - 2 * rs, B - Bs, len(checked), len(str(checked[0]))


def main():
    for args in [(12, 49, 2, 5, 1328), (18, 77, 7, 5, 100),
                 (28, 81, 9, 11, 85), (40, 63, 4, 13, 723)]:
        print("q D a b", *args[:4], "h q-exp D-exp minor-types gcd-digits",
              *examples(*args))


if __name__ == "__main__":
    main()
