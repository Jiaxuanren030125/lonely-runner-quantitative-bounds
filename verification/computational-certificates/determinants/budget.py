"""Exact comparisons for the four-coordinate exclusion in both arrays.

Run with Python 3, using only the standard library.  The checks concern
the displayed inequalities, conditional on the preceding counting results.
"""
from fractions import Fraction as F


ZERO = F(0)
XI = F("0.144")
CAP = F("0.003")
INTERCEPT = F("0.468")


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def vertices(r):
    """Vertices of 2*lam + ell + 2*c <= XI, with the extra cap for r=5."""
    for lam in (ZERO, XI / 2 if r == 4 else CAP):
        remainder = XI - 2 * lam
        yield lam, ZERO, ZERO
        if remainder:
            yield lam, remainder, ZERO
            yield lam, ZERO, remainder / 2


def check_uniform_bound():
    # Each tuple is (constant, loss per lam, loss per ell, loss per c).
    rows = {
        4: (F("0.288"), F(6), F(1), F(3)),
        5: (F("0.7448"), F(28, 5), F(9, 10), F(13, 5)),
        6: (F(859, 750), F(6), F(5, 6), F(3)),
    }
    target = (F(2), F(1, 4), F(1, 4))
    for i, (constant, *slopes) in rows.items():
        # Squaring is used only for the positive constants and slopes.
        gap = i * INTERCEPT**2 - constant**2
        require(constant > 0 and gap > 0, ("intercept", i, gap))
        if i == 6:
            require(gap == F(53, 22500), ("last intercept", gap))
        require(i < F(5, 2)**2, ("radical upper bound", i))
        for slope, cost in zip(slopes, target):
            require(slope > F(5, 2) * cost, ("slope", i, slope, cost))
        print(f"i={i}  squared intercept difference={gap}")
    return rows


def check_stage(r, rows):
    margins = []
    quad_margins = [[], []]
    count = 0
    for lam, ell, c in vertices(r):
        d = 2 - 2 * lam - ell - c
        b_min = 1 - lam - ell - c
        q0 = 3 - XI - ell
        beta = d - q0 / 2
        sigma = (F("0.57") - ell / 5) / 8
        lower = 1 - r * lam - (ell + c) / 2
        threshold = lower / 2, lower - beta + sigma
        h = INTERCEPT - 2 * lam - (ell + c) / 4
        require(h >= F("0.324"), ("positive envelope", h))
        require(lower - beta >= F("0.212"), ("multiplicity", lower - beta))
        require(threshold == (
            F(1, 2) - 2 * lam - (ell + c) / 4 - (r - 4) * lam / 2,
            F("0.49925") - 2 * lam - ell / 40 + c / 2 - (r - 4) * lam,
        ), ("threshold expansion", threshold))
        margin = min(threshold) - h
        require(margin >= F(1, 32) - (r - 4) * lam > 0, ("margin", margin))
        margins.append(margin)

        # Specialize 3d - 5Q'/2 + 2(J-gamma)/M using each content bound.
        # For M>=6 the last numerator decreases with M since Q'>2.
        require(q0 > 2, ("monotonicity", q0))
        content = {4: q0, 5: 2 * q0 - b_min, 6: q0 + 4}
        for i, (constant, x, y, z) in rows.items():
            numerator = 3 * d - F(5, 2) * q0 + 2 * content[i] / i
            require(numerator == constant - x * lam - y * ell - z * c,
                    ("surface numerator", i, numerator))

        # E runs from 0 to 3-Q0.  Every comparison below is affine on
        # each of the two alternatives, so both endpoints suffice.
        for q in (q0, F(3)):
            excess = q - q0
            u = lam if r == 4 else ZERO
            required = F("1.421") + 4 * u + ell + 5 * c + 4 * excess
            terms = tuple(4 * (value - F(3, 2) * d + q) for value in threshold)
            require(terms == (
                F("1.424") + (4 if r == 4 else 2) * lam + ell + 5 * c + 4 * excess,
                F("1.421") + 4 * u + F("1.9") * ell + 8 * c + 4 * excess,
            ), ("quadratic alternatives", r, terms))
            for index, term in enumerate(terms):
                require(term >= required, ("quadratic exclusion", term, required))
                quad_margins[index].append(term - required)
            count += 1
    expected = F(1, 32) - (r - 4) * CAP
    require(min(margins) == expected, ("minimum", r, min(margins)))
    first, second = map(min, quad_margins)
    require((first, second) == (F("0.003"), ZERO), ("quadratic endpoints", r))
    print(f"r={r}  vertices with E endpoints={count}  "
          f"minimum envelope margin={min(margins)}  "
          f"minimum quadratic excesses=({first}, {second})")


if __name__ == "__main__":
    coefficients = check_uniform_bound()
    for stage in (4, 5):
        check_stage(stage, coefficients)
    print("All four-coordinate comparisons passed.")
