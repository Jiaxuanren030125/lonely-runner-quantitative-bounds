"""Exact five-variable shifts for the historical capacity and quotient formulas."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")


def middle():
    """List the full box at the degree-28 comparison, including noncentral levels."""
    levels = Counter()
    blocks = Counter()
    for e in product(range(17), range(17), range(9), range(9), range(9)):
        levels[sum(e)] += 1
        if sum(e) == 28:
            blocks[e[2:]] += 1
    assert sum(levels.values()) == 210681
    assert len(blocks) == 9**3
    assert all(n == 17-abs(sum(block)-12) for block, n in blocks.items())
    R = levels[28]
    T = sum(i*(levels[i]-levels[i-1]) for i in range(29))
    B = sum(comb(n, 2) for n in blocks.values())
    assert (R, T, B) == exact((16, 16, 8, 8, 8), 28) == (9753, 172620, 62874)
    assert F(4*R+1, 1000*R) < F(".005")
    old = F("2.813")*T+F(".99")*B-56*R
    at_2856 = F("2.856")*T+F(".99")*B-56*R
    assert old == F(41433, 25) and at_2856 == F(453999, 50)
    assert at_2856-old == F(".043")*T
    assert (56*R-5*B, 28*R-F(B, 2)-T, 28*R-F(B, 2)) == (231798, 69027, 241647)
    print("Degree 28 tuples, rank, primary and auxiliary orders", sum(levels.values()), R, T, B)
    print("Five-row constant at 2.813 and 2.856", old, at_2856)


def terms(m, x, y, z):
    """Predict leading coefficients in the width direction (x,x,y,y,z)."""
    assert x >= y+z/2 and 0 < z < 2*y
    mu, nu, w = F(m[0]+m[1], 2), F(m[2]+m[3], 2), F(m[4])
    v0 = y*y*z
    v1 = 2*y*nu*z+y*y*w
    h = x+y+z/2
    dh = mu+nu+w/2
    W = y**3*z/3+y*z**3/12-z**4/96
    dW = (y*y*z+z**3/12)*nu + (y**3/3+y*z**2/4-z**3/24)*w
    V = x*v0-W
    r = mu*v0+x*v1-dW
    dP = 2*x*mu*v0+x*x*v1
    K = y*y/6+z*z/12
    dK = y*nu/3+z*w/6
    b = (dP-2*mu*W-2*x*dW+v1*K+v0*dK)/2
    t = h*r+dh*V-dP/2
    return h, V, r, t, b


@lru_cache(None)
def polynomial(cap):
    """Multiply truncated geometric sums by sliding one window at a time."""
    if not cap:
        return (1,)
    assert min(cap) >= 0
    prev = polynomial(cap[:-1])
    current = 0
    out = []
    for i in range(len(prev)+cap[-1]):
        if i < len(prev):
            current += prev[i]
        if i > cap[-1]:
            current -= prev[i-cap[-1]-1]
        out.append(current)
    assert out == out[::-1]
    return tuple(out)


def exact(cap, total):
    """Read a section and its two divisibility orders, even off centre."""
    assert 0 <= total <= sum(cap)
    poly = polynomial(cap)
    R = poly[total]
    v = min(total, sum(cap)-total)
    T = v*R-sum(poly[:v])
    count = B = 0
    for tail, number in enumerate(polynomial(cap[2:])):
        a = total-tail
        width = max(0, min(cap[0], a)-max(0, a-cap[1])+1)
        count += number*width
        B += number*comb(width, 2)
    assert count == R
    return R, T, B


def differences(values, degree):
    for _ in range(degree):
        values = [b-a for a, b in zip(values, values[1:])]
    assert len(values) >= 2 and len(set(values)) == 1
    return values[0]


def shifts():
    cases = 0
    shapes = [(1, 1, 1, 1, 1), (1, 1, 1, 1, 2), (1, 1, 2, 2, 1),
              (1, 1, 2, 2, 2), (2, 1, 2, 2, 2), (2, 2, 2, 2, 2),
              (1, 2, 1, 3, 4), (4, 1, 2, 1, 3), (1, 2, 3, 4, 5)]
    signs = Counter()
    for x, y, z in ((4, 2, 2), (7, 3, 4), (8, 4, 2), (10, 6, 6)):
        for m in shapes:
            h, V, r, t, b = terms(m, F(x), F(y), F(z))
            assert h.denominator == 1
            for f in range(max(m), sum(m)):
                values = []
                for k in range(24, 31):
                    cap = tuple(a*k for a in (x, x, y, y, z))
                    cap2 = tuple(u-e for u, e in zip(cap, m))
                    R0, T0, B0 = exact(cap, int(k*h))
                    R1, T1, B1 = exact(cap2, int(k*h)-f)
                    values.append((R0-R1, T0-T1, B0-B1, R1))
                    shift = sum(m)-2*f
                    signs[(shift > 0)-(shift < 0)] += 1
                    cases += 1
                for data, deg, target in zip(zip(*values), (3, 4, 4, 4), (6*r, 24*t, 24*b, 24*V)):
                    assert differences(data, deg) == target
        polynomial.cache_clear()
    assert cases == 1624 and set(signs) == {-1, 0, 1}
    print("Shifted sections, below, at and above centre", cases, signs[-1], signs[0], signs[1])


def quotient():
    """Average over cyclic placements before comparing with the root estimate."""
    base = (F(573911, 102000), F(409, 51), F(49, 51), F(1045, 102), F(947, 102))
    half = F(1, 2)
    count = 0
    for shape in [*product((1, 2, 3), repeat=5), (1, 2, 17, 3, 3)]:
        data = []
        for i in range(5):
            m = shape[i:]+shape[:i]
            h, V, r, t, b = terms(m, F(1), half, half)
            data.append(((F("2.813")*t+b-2*h*r)/V, (2*h*r-5*b)/V,
                         (h*r-t-b/2)/V, (h*r-b/2)/V, t/V))
        assert tuple(sum(col)/5 for col in zip(*data)) == tuple(u*sum(shape)/5 for u in base)
        count += 1
    at_2856 = base[0]+base[-1]*F(".043")
    assert at_2856 == F(76829, 12750)
    assert at_2856-F("6.02") == F(37, 6375)
    assert at_2856/5-F(6, 5) == F(329, 63750)
    print("Cyclic averages, constant at 2.856 for M=5, excess above 6.02",
          count, at_2856, at_2856-F("6.02"))


if __name__ == "__main__":
    middle()
    shifts()
    quotient()
