"""Finite consistency checks for the coefficient and auxiliary lattices.

Run using python -B -X utf8 verification/computational-certificates/determinants/check_quotient.py.
All calculations are integer or rational. No third-party dependencies.
"""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, factorial


@cache
def counts(c):
    # Direct convolution, independent of the truncated-power derivation.
    if not c:
        return (1,)
    old = counts(c[:-1])
    row = []
    value = 0
    for i in range(len(old) + c[-1]):
        if i < len(old):
            value += old[i]
        if i > c[-1]:
            value -= old[i - c[-1] - 1]
        row.append(value)
    return tuple(row)


def parts(c, s):
    row = counts(c)
    v = min(s, sum(c) - s)
    assert 0 <= v
    T = v * row[v] - sum(row[:v])
    B = 0
    for w, num in enumerate(counts(c[2:])):
        z = s - w
        length = max(0, 1 + min(c[0], z) - max(0, z - c[1]))
        B += num * comb(length, 2)
    return row[s], T, B


def shifted_pairs(c, s):
    ans = 0
    for ell in range(1, min(c[:2]) + 1):
        red = (c[0] - ell, c[1] - ell, *c[2:])
        if 0 <= s - ell <= sum(red):
            ans += counts(red)[s - ell]
    return ans


def pair_check():
    total = 0
    for r in range(2, 6):
        for c in product(range(4), repeat=r):
            for s in range(sum(c) + 1):
                R, T, B = parts(c, s)
                assert B == shifted_pairs(c, s)
                assert 0 <= T <= R * s
                total += 1
    print("auxiliary separation identity, boxes and levels checked", total)


def leading(values, step, degree):
    for _ in range(degree):
        values = [b - a for a, b in zip(values, values[1:])]
    assert len(set(values)) == 1, values
    return F(values[0], factorial(degree) * step**degree)


def diffs(k, m, f):
    r = len(m)
    if r == 5:
        c = (k, k, k // 2, k // 2, k // 2)
    else:
        c = (k,) * 4
    s = sum(c) // 2
    shifted = tuple(x - y for x, y in zip(c, m))
    raw = parts(c, s)
    red = parts(shifted, s - f)
    return tuple(x - y for x, y in zip(raw, red))


def quotient_check():
    cases = 0
    for r in (4, 5):
        for m in product((1, 2, 3), repeat=r):
            M = sum(m)
            for f in {max(m), M // 2, M - max(m)}:
                ks = range(4 * (M + 3), 4 * (M + 9), 4)
                # In five slots, average over cyclic permutations by adding
                # the five exact differences before taking the leading term.
                rotations = [m] if r == 4 else [m[i:] + m[:i] for i in range(r)]
                vals = [tuple(map(sum, zip(*(diffs(k, p, f) for p in rotations))))
                        for k in ks]
                H, T, B = zip(*vals)
                if r == 4:
                    assert leading(H, 4, 2) == F(M, 2)
                    assert leading(T, 4, 3) == F(5 * M, 6)
                else:
                    assert leading(H, 4, 3) == F(43 * M, 64)
                    assert leading(T, 4, 4) == F(947 * M, 1024)
                    assert leading(B, 4, 4) == F(159 * M, 512)
                cases += 1
    print("four and five variable shifted sections checked", cases)


def endpoint_check():
    xi = F("0.144")
    gaps = {5: [], 6: []}
    for la, ell, c in [(F(0), F(0), F(0)), (xi / 2, 0, 0),
                       (0, xi, 0), (0, 0, xi / 2)]:
        la, ell, c = map(F, (la, ell, c))
        q = 3 - xi - ell
        b = 1 - la - ell - c
        d = 2 - 2 * la - ell - c
        L = 1 - 4 * la - (ell + c) / 2
        D = min(L / 2, L - d + q / 2 + (F(".57") - ell / 5) / 8)
        H = F(".468") - 2 * la - (ell + c) / 4
        assert D - H >= F(1, 32)
        for M, upper in [(5, 2 * q - b), (6, q + 4)]:
            U = 3 * d - F(5, 2) * q + 2 * upper / M
            gap = M * (D - F(".03"))**2 - max(0, U)**2
            assert D > F(".03") and gap > 0
            assert H > 0 and M * H**2 > max(0, U)**2
            gaps[M].append(gap)
        delta = 1 - 5 * la - (ell + c) / 2
        num = 947 * q + 318 * delta - 1204 * d
        assert num == F(76829, 125) + 818 * la + 98 * ell + 1045 * c
        assert num > 102 * F("6.02")
    assert min(gaps[5]) == F(164898901, 400000000)
    assert min(gaps[6]) == F(135143, 14400000)
    print("minimum squared gaps at M=5,6", *(min(gaps[M]) for M in (5, 6)))
    print("five-variable minimum at M=5 minus 6", F(76829, 125 * 102) - 6)


if __name__ == "__main__":
    pair_check()
    quotient_check()
    endpoint_check()
