"""Small exact checks for the proof about three ratios.

The synthetic curves are tests of the algebra in three charts. They need
not occur in a speed table and need not all be irreducible. No sampling
or CAS packages are involved.
"""
from fractions import Fraction as F
from itertools import permutations


def margins():
    xi = F("0.144")
    corners = ((0, 0, 0), (xi / 2, 0, 0), (0, xi, 0), (0, 0, xi / 2))
    lower = []
    for corner in corners:
        lam, ell, c = map(F, corner)
        d = 2 - 2 * lam - ell - c
        q0 = F("2.856") - ell
        zeta = F("0.57") - ell / 5
        b = F("0.856") + lam
        beta = d - q0 / 2
        sigma = zeta / 8
        assert q0 - 5 * zeta == F("0.006")
        assert F("0.428") <= beta <= F("0.572")
        assert beta - sigma > max(0, 2 * beta / 3, 2 * beta - b)
        for r in (4, 5):
            lower.append(1 - r * lam - (ell + c) / 2 - beta)
        eps = F("0.00073")
        for degree in range(2, 101):
            rank = 4 * degree
            assert rank == (degree + 1) ** 2 - (degree - 1) ** 2
            assert degree * (degree + 1) ** 2 - degree * (degree - 1) ** 2 == rank * degree
            gap = ((beta - sigma + eps) * rank * (rank - 1) / 2
                   - 2 * beta * degree * rank + zeta * (degree - 1) ** 2)
            assert gap == (8 * eps * degree ** 2
                           - (2 * (beta - sigma + eps) + 2 * zeta) * degree + zeta)
    assert min(lower) == F("0.212")
    print("parameter vertices", len(corners), "weighted degree tests", 99 * len(corners))


def mul(a, b):
    """Integer polynomials in ascending order."""
    v = [0] * (len(a) + len(b) - 1)
    for j, aj in enumerate(a):
        for k, bk in enumerate(b):
            v[j + k] += aj * bk
    return v


# Each axis is (numerator, denominator), each linear in its parameter.
# q=13, U=2, V=6, W=3 modulo q. Their chosen shortest lifts do not multiply.
axes = ( ((-3, 2), (5, 1)), ((-5, -1), (-3, 2)), ((-1, 3), (4, 1)) )
support = ((1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1), (1, 2))


def basis():
    short = []
    for (num, den), residue in zip(axes, (2, 6, 3)):
        assert num[1] * den[0] - num[0] * den[1] == 13
        assert all((a - residue * b) % 13 == 0 for a, b in zip(num, den))
        n1 = num[1] ** 2 + den[1] ** 2
        n2 = num[0] ** 2 + den[0] ** 2
        assert 2 * abs(num[0] * num[1] + den[0] * den[1]) <= n1 <= n2
        short.append(F(num[1], den[1]))
    assert short[0] * short[2] != short[1]


def part(axis, exponent):
    n, d = axes[axis]
    return mul(n if exponent >= 1 else d, n if exponent >= 2 else d)


def plane(coefficients, a, b):
    """F(U,V), F(U,UW)/U, or W^2 F(V/W,V)/V, in both axis orders."""
    mat = [[0] * 3 for _ in range(3)]
    for coeff, (i, j) in zip(coefficients, support):
        powers = {(0, 1): (i, j), (0, 2): (i + j - 1, j),
                  (1, 2): (i + j - 1, 2 - i)}
        x, y = powers[min(a, b), max(a, b)]
        if a > b:
            x, y = y, x
        for u, vx in enumerate(part(a, x)):
            for v, vy in enumerate(part(b, y)):
                mat[v][u] += coeff * vx * vy
    return mat


def resultant(f, g):
    # The four rows are the two quadratics, and their shifts by Y.
    out = [0] * 9
    for perm in permutations(range(4)):
        cols = [c - i % 2 for i, c in enumerate(perm)]
        if min(cols) < 0 or max(cols) > 2:
            continue
        assert sum(cols) == 4
        inversions = sum(p > q for i, p in enumerate(perm) for q in perm[i+1:])
        term = [(-1) ** inversions]
        for poly, col in zip((f, f, g, g), cols):
            term = mul(term, poly[col])
        for i, v in enumerate(term):
            out[i] += v
    assert any(out)
    return out


def compare():
    forms = [
        (1, 3, 5, 6, 1, 2, -3),
        (-5, -5, 1, 1, -2, -2, 2),  # F(2,V) = (2V+1)(V-6)
        (4, -3, -7, 8, -9, 12, -1),
    ]
    shifts = [
        (0, 4, 0, -4, 0, 1, 0),       # V(U-2)^2
        (1, 0, 0, 4, 0, 0, 4),        # U(2V+1)^2
        (0, 0, 9, -6, 1, 0, 0),       # (V-3U)^2
        (-2, 0, 1, -4, 0, 2, 0),      # U(U-2)(2V+1)
        (6, -2, -3, 1, 0, 0, 0),      # (U-2)(V-3U)
        (-3, 1, 0, -6, 2, 0, 0),      # (2V+1)(V-3U)
        (-7, 15, 1, 3, -1, 4, 2),
    ]
    totals = set()
    for first in forms:
        for diff in shifts:
            second = tuple(a + b for a, b in zip(first, diff))
            defects = [set() for _ in range(3)]
            for a, b in permutations(range(3), 2):
                r = resultant(plane(first, a, b), plane(second, a, b))
                degree = max(i for i, value in enumerate(r) if value)
                for c0, c1 in axes[a]:
                    root = -F(c0, c1)
                    assert sum(value * root ** i for i, value in enumerate(r)) == 0
                defects[a].add(8 - degree)
            assert all(len(s) == 1 for s in defects)
            ix = tuple(next(iter(s)) for s in defects)
            assert sum(ix) <= 12 and min(ix) <= 4
            totals.add(ix)
    print("pairs", len(forms)*len(shifts), "Sylvester determinants", 6*len(forms)*len(shifts))
    print("infinite multiplicities", sorted(totals))


if __name__ == "__main__":
    margins()
    basis()
    compare()

