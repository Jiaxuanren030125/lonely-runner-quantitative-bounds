"""Historical four-row comparisons. The current proof uses different surface bounds.

Every strict inequality below is affine before the sign-preserving square.
Section coefficients are reconstructed by convolution and by truncated powers.
"""

from fractions import Fraction as F
from itertools import product
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")


def section(widths, degree):
    counts = [1]
    for width in widths:
        new = []
        running = 0
        for i in range(len(counts) + width):
            if i < len(counts):
                running += counts[i]
            if i > width:
                running -= counts[i-width-1]
            new.append(running)
        counts = new
    level = min(degree, sum(widths)-degree)
    assert level >= 0 and counts == counts[::-1]
    rank = counts[level]
    return rank, sum(rank-entry for entry in counts[:level])


def leading(values, degree):
    """Leading term from consecutive finite differences, with step 2."""
    for _ in range(degree):
        values = [b-a for a, b in zip(values, values[1:])]
    assert len(values) > 1 and len(set(values)) == 1
    return F(values[0], factorial(degree)*2**degree)


def leading_terms(widths, orders):
    """Truncated-power calculation for the historical unequal-width quotient."""
    half = F(sum(widths), 2)
    M = sum(orders)
    V = r = slope = F(0)
    for mask in product((0, 1), repeat=4):
        sign = (-1)**sum(mask)
        z = max(F(0), half-sum(a*x for a, x in zip(widths, mask)))
        m = sum(a*x for a, x in zip(orders, mask))
        V += sign*z**3/6
        r += sign*z**2*(F(M, 2)-m)/2
        slope += sign*z**2
    assert slope == 0
    t = F(M, 2)*V + half*r - F(sum(m*prod(widths)//a for a, m in zip(widths, orders)), 2)
    # Independent numerical test of the coefficients, including off-centre levels.
    for degree in range(1, M):
        smaller, ranks, costs = [], [], []
        for k in range(64, 80, 2):
            cap = tuple(k*x for x in widths)
            shifted = tuple(z-m for z, m in zip(cap, orders))
            rank, primary = section(cap, sum(cap)//2)
            small, after = section(shifted, sum(cap)//2-degree)
            smaller.append(small)
            ranks.append(rank-small)
            costs.append(primary-after)
        assert (leading(smaller, 3), leading(ranks, 2), leading(costs, 3)) == (V, r, t)
    return half, V, r, t


def branches():
    # Cost upper bounds use (P*d - S*Q0)_+ / sqrt(D).
    yield "coordinate degree >= 3", F(3), F(5, 3), F(8)
    for M, widths, rho, P, S, r in (
        (5, (1, 2, 2, 2), F(2), F(119, 4), F(413, 24), F(17, 2)),
        (6, (2, 2, 3, 3), F(5, 2), F(100), F(170, 3), F(20)),
        (7, (2, 2, 2, 3), F(3), F(1323, 16), F(369, 8), F(147, 8)),
        (8, (1, 1, 1, 1), F(7, 2), F(8), F(13, 3), F(4)),
    ):
        orders = (2,)*(M-4) + (1,)*(8-M)
        half, V, rank, t = leading_terms(widths, orders)
        assert (rank, half*rank, t-rho*V) == (r, P, S)
        yield f"M={M}", P, S, F(8, 9)*r**3


def vertices(rows):
    xi = F(".144")
    upper = xi/2 if rows == 4 else F(".003")
    z = F(0)
    values = set()
    for lam in (z, upper):
        cap = xi-2*lam
        values.update(((lam, z, z), (lam, cap, z), (lam, z, cap/2)))
    return sorted(values)


def comparisons(rows, forms):
    margin = F(".016") if rows == 4 else F(".013")
    sq = {name: [] for name, *_ in forms}
    losses = []
    slacks = []
    gradient = []
    for lam, ell, c in vertices(rows):
        d = 2-2*lam-ell-c
        b = 1-lam-ell-c
        q0 = F("2.856")-ell
        limit = 1-rows*lam-(ell+c)/2
        beta = d-q0/2
        zeta = F(".57")-ell/5
        sigma = zeta/8
        assert q0-5*zeta == F(".006")
        assert F(".856") <= 2*beta <= F("1.144") and b >= F(".856")
        assert d >= F("1.856") and q0 >= F("2.712")
        assert beta-sigma > max(2*beta/3, 2*beta-b, F(".35"))
        assert limit > beta and F(".59") > beta
        slacks.append(2*(b-F(".59"))-beta)
        for index, need in enumerate((limit/2, limit-beta+sigma)):
            for name, P, S, D in forms:
                bound = need-margin
                assert bound > 0 and D > 0
                gap = bound**2*D-max(0, P*d-S*q0)**2
                assert gap > 0
                sq[name].append(gap)
            for q in (q0, F(3)):
                E = q-q0
                required = 4*(need-3*d/2+q)
                if index == 0:
                    exact = F("1.424")+(12-2*rows)*lam+ell+5*c+4*E
                else:
                    exact = F("1.421")+(20-4*rows)*lam+F("1.9")*ell+8*c+4*E
                assert required == exact
                floor = F("1.421")+ell+5*c+4*E + (4*lam if rows == 4 else 0)
                assert required >= floor
                gradient.append(required)
                # Evaluate both terms at the same vertex, before taking the maximum.
                losses.append(3*b-max(2*q-2*floor, 4*q-6*floor))
    assert min(slacks) == F(".032")
    assert min(gradient) == F("1.421")
    assert min(losses) == (F(".102") if rows == 4 else F(".093"))
    minima = [min(v) for v in sq.values()]
    if rows == 4:
        assert minima == [F(535721, 2000000), F(2922786761, 144000000),
                          F(2300357, 11250), F(159835599147, 1024000000),
                          F(42727, 281250)]
    print("Rows, vertices, surface buffer, unrelaxed matrix margin",
          rows, len(vertices(rows)), margin, min(losses))
    print("Minimum squared gaps in the five historical cases", *minima)


def compression():
    # An admissible fixed rational ratio. This comparison is in the limit.
    t, xi = F(".59"), F(".144")
    A = 1-t/3
    B = (1+t)*A-F(1, 2)
    C = (1-2*t/3+t*t/6)/2
    xi0 = t*(4-3*t)/(6+8*t-4*t*t)
    assert B > 0 and xi0 == F(13157, 93276) and 0 < xi-xi0 < F(".003")
    assert (3-xi)*B+C-2*(1+t)*A == B*(xi0-xi)
    ratios = (t*(F(8, 3)-t)/B, (1-C)/(2*B), ((1+t)*A-C/2)/B)
    assert ratios == (F(36757, 23319), F(80119, 186552), F(266671, 186552))
    assert ratios[0] > 1 and ratios[1] > F(1, 3) and ratios[2] > 1
    print("At t=59/100, xi0 and normalized coefficients", xi0, *ratios)


if __name__ == "__main__":
    data = list(branches())
    comparisons(4, data)
    compression()
    comparisons(5, data)
