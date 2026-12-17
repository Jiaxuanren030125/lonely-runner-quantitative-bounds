"""Rational checks for the historical comparison of pair-height exponents.

Run with Python 3.10 or later and no arguments. Only the standard library
is used. The computations test explicit inequalities. They do not verify
the estimates that lead to those inequalities or any asymptotic theorem.
In particular no large evaluation determinant is constructed.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def require(statement, context):
    if not statement:
        raise ArithmeticError(context)


def qminimum(poly, left, right):
    """Minimum of a known quadratic, parameterized on the unit interval."""
    left, right = F(left), F(right)
    y0, y1, ym = poly(left), poly(right), poly((left + right) / 2)
    a = 2 * (y0 + y1 - 2 * ym)
    b = y1 - y0 - a
    check = poly((2 * left + right) / 3)
    require(check == y0 + b / 3 + a / 9, "inconsistent quadratic")
    if a > 0 and 0 < -b < 2 * a:
        return y0 - b * b / (4 * a)
    return min(y0, y1)


def prime_loss(xi):
    """Majorant after the three-coefficient sieve."""
    return F(627, 1000) * xi + 2 * xi**2 / (9 - 6 * xi)


def early_alternatives():
    # x -> 2 atanh(x) has positive odd-power terms for x=1/5.
    log_lower = 2 * (F(1, 5) + F(1, 375))
    require(F(2, 3) - F(14, 25) * (log_lower - F(1, 3)) < F(".627"),
            "logarithmic coefficient")
    # Height exponent, guaranteed box fraction, two exit lengths, switch.
    rows = """
    2.956 .012 .42 .39 .233
    2.957 .025 .42 .39 .233
    2.960 .045 .42 .38 .233
    2.965 .066 .42 .38 .232
    2.967 .072 .41 .38 .232
    2.970 .082 .41 .37 .231
    2.975 .095 .41 .37 .230
    2.980 .107 .40 .36 .230
    2.985 .118 .40 .36 .229
    2.990 .128 .39 .35 .229
    2.995 .137 .39 .35 .228
    2.999 .144 .38 .34 .228
    """
    margins = []
    for line in rows.strip().splitlines():
        b, mass, d3, d4, switch = map(F, line.split())
        charge = prime_loss(3 - b)
        r = 2 * mass
        for k, d, lo, hi in ((3, d3, 0, switch), (4, d4, switch, 1)):
            cap = 2 * k - 1
            raw = 2 - d

            def gap(v):
                retained = raw - v
                return (k * (k + 1) * (1 - retained - d * d / 2)
                        + cap * (retained**2 - r**2)
                        + r**3 - raw**3 + 6 * v * (retained - 1)
                        - cap * charge * retained * (raw + 2 * v))

            value = qminimum(gap, lo, hi)
            require(value > 0, (b, mass, k, value))
            margins.append(value)
    require(len(margins) == 24, "unexpected number of intervals")
    print("R013 first 12 alternatives, minimum over 24 intervals:", min(margins))

    # Final row. The two retained counts must use nested arcs.
    error = F(".00013")
    require(F(9, 8) * F("1.6")**2 * prime_loss(F(".00007")) < error,
            "nested loss bound")
    d1, d2, upper_r = F(".45"), F(".4"), F(".4")
    cut1, cut2 = F("1.63"), F("1.67")

    def nested(d, s, r, u):
        x, a = s - d - u, 2 - d - r
        slope = 6 * (x + u - 1) if d == d1 else 12 * (x - 1) + 9 * u
        recovered = (a - x) * slope + 20 * (r - u) * (x - 1)
        cubic = a * (2 * a * a + 10 * a * r + 3 * r * r)
        return (1 - x - u - d**2 / 2 - error
                + (14 * x**2 + 36 * x * u - cubic + recovered) / 40)

    def slope_r(d, s, r):
        # Partial derivative of nested(d,s,r,0) with respect to r.
        m, x = 2 - d, s - d
        return ((14 if d == d1 else 8) * (x - 1)
                - 4 * m**2 + 22 * m * r - 15 * r**2) / 40

    side = []
    for d, lo, hi in ((d1, 1, cut1), (d2, cut2, 2)):
        # For u=r, after concavity, only the endpoint r=2/5 remains.
        side.append(qminimum(lambda s: nested(d, s, upper_r, upper_r), lo, hi))
        # For u=0 bound a cubic in r by its Bernstein coefficients.
        # These come from the two endpoint values and derivatives.
        step = upper_r / 64
        for i in range(64):
            for end, sign in ((step * i, 1), (step * (i + 1), -1)):
                for shift in (F(0), sign * step / 3):
                    def coeff(s):
                        return nested(d, s, end, 0) + shift * slope_r(d, s, end)
                    side.append(qminimum(coeff, 1, 2))
    require(len(side) == 514 and min(side) > 0, "nested outer intervals")

    def joint(s):
        h = d1 - d2
        return (h * (1 - (s - d1) / 3 - d1 - h / 6)
                + sum(weight * nested(d, s, upper_r, upper_r)
                      for weight, d in ((10, d1), (23, d2))) / 3)

    common = qminimum(joint, cut1, cut2)
    require(common == F(21, 400000), "nested inner interval")
    print("R013 final alternative, outer lower bound and joint minimum:",
          min(side), common)


def binom(n, k):
    return comb(n, k) if n >= k >= 0 else 0


def slice_counts(caps, degree):
    """Number of monomials at one level and the primary divisor order.

    Stars and bars with inclusion-exclusion gives the size of a slice.
    The cumulative term uses one additional nonnegative slack coordinate.
    """
    r = len(caps)
    v = min(degree, sum(caps) - degree)
    size = prefix = 0
    for bits in product((0, 1), repeat=r):
        sign = (-1)**sum(bits)
        residual = v - sum((cap + 1) * bit for cap, bit in zip(caps, bits))
        size += sign * binom(residual + r - 1, r - 1)
        prefix += sign * binom(residual + r - 1, r)
    return size, v * size - prefix


def tail_order(caps, s):
    """Direct coefficient sum for the extra constrained ratio."""
    k1, k2, *tail = caps
    total = 0
    for indices in product(*(range(k + 1) for k in tail)):
        remaining = s - sum(indices)
        n = min(k1, remaining) - max(0, remaining - k2) + 1
        total += binom(n, 2)
    return total


def four_counts(k, l):
    """O(1) formulas, even for k=10**9. Here l is the smaller capacity."""
    require(k >= l >= 1, "invalid capacities")
    size, primary = slice_counts((k, k, l, l), k + l)
    # With n=k+1-|e3+e4-l| and |e3+e4-l|>0 the tail multiplicity
    # is 2(n+l-k). Sum n*C(n,2)=3*C(n,3)+2*C(n,2).
    def summed(order):
        return binom(k + 1, order + 1) - binom(k + 1 - l, order + 1)
    aux = ((l + 1) * binom(k + 1, 2)
           + 2 * ((l - k + 2) * summed(2) + 3 * summed(3)))
    return size, primary, aux


def count_crosschecks():
    # Check the extra divisor order by summing the individual blocks.
    for k in range(1, 33):
        for l in range(1, k + 1):
            size, primary, aux = four_counts(k, l)
            direct_size = sum((l + 1 - abs(j)) * (k + 1 - abs(j))
                              for j in range(-l, l + 1))
            require(size == direct_size, (k, l, "slice size"))
            require(2 * primary == (2 * (k + l) + 1) * size
                    - ((k + 1) * (l + 1))**2, (k, l, "primary order"))
            require(aux == tail_order((k, k, l, l), k + l), (k, l, "block order"))
    # For the full four-capacity ceiling, use an upper rational endpoint.
    upper = F("2.85894542")
    require((40 * F("2.85894541") - 103)**2 < 129 < (40 * upper - 103)**2,
            "four-row limiting exponent bracket")
    cases = 0
    for caps in product(range(7), repeat=4):
        total = sum(caps)
        if not total:
            continue
        # Independent direct count of the full slice and all equal-tail
        # pairs, retaining the order of the four capacities.
        levels = [Counter() for _ in range(total + 1)]
        for e in product(*(range(k + 1) for k in caps)):
            levels[sum(e)][e[2:]] += 1
        sizes = [sum(tails.values()) for tails in levels]
        prev = None
        for s in range(total + 1):
            size, primary = slice_counts(caps, s)
            aux = tail_order(caps, s)
            v = min(s, total - s)
            require(size == sizes[s] and primary == v * size - sum(sizes[:v]),
                    (caps, s, "direct count"))
            require(aux == sum(n * (n - 1) // 2 for n in levels[s].values()),
                    (caps, s, "direct tail count"))
            require(aux <= sum(sizes[:v]), (caps, s, "lower slices"))
            if s == v and prev is not None:
                old_size, old_primary, old_aux = prev
                # The difference after clearing denominators is affine
                # in Q. Testing its endpoints covers the entire interval.
                for q in (1, 3):
                    require((q * primary + aux) * old_size
                            >= (q * old_primary + old_aux) * size,
                            (caps, s, "monotonicity"))
            prev = size, primary, aux
            require(upper * primary + aux < total * size, (caps, s))
            cases += 1
    require(cases == 31212, "full slice count")
    print("Four-row checks: 528 central pairs and", cases,
          "ordered slices with capacities 0 through 6")


def parity_checks():
    """Moment corrections for the two balanced pairs in the ceiling proof."""
    cases = 0
    for twice_b in range(2, 65):
        b = F(twice_b, 2)
        lo = twice_b // 2
        hi = twice_b - lo
        for a_half in (False, True):
            b_half = bool(twice_b % 2)
            twice_h = 0 if a_half == b_half else -1
            # Y is centered at (lo+hi-2)/2. X=h-Y.
            twice_x = [twice_h + twice_b - 2 - 2 * (i + j)
                       for i in range(lo) for j in range(hi)]
            d = F(sum(map(abs, twice_x)), 2 * lo * hi) - b / 3
            e = F(sum(x * x for x in twice_x), 4 * lo * hi) - b**2 / 6
            expected = {
                (False, False): (-1 / (3 * b), -F(1, 6)),
                (True, True): (0, -F(1, 8)),
                (False, True): (0, F(1, 8)),
                (True, False): (1 / (6 * b), F(1, 12)),
            }
            require((d, e) == expected[a_half, b_half],
                    (a_half, b, "parity corrections"))
            cases += 1
    print("Four-row parity corrections:", cases, "choices for 2b from 2 to 64")


def vertices(xi, lam_max=None):
    """Vertices of lambda, ell, c >= 0, 2 lambda + ell + 2 c <= xi.

    A bound on lambda truncates the tetrahedron. All inequalities for
    which the vertices are used below are affine before any squaring.
    """
    zero = F(0)
    cap = xi / 2 if lam_max is None else min(lam_max, xi / 2)
    points = set()
    for lam in (zero, cap):
        remainder = xi - 2 * lam
        points.update(((lam, zero, zero), (lam, remainder, zero),
                       (lam, zero, remainder / 2)))
    return sorted(points)


def above_sqrt3(y, x):
    """Test y > sqrt(3) x / 4 for x nonnegative."""
    require(x >= 0, "sign before square")
    return y > 0 and 16 * y * y > 3 * x * x


def params_16():
    # k, b, weight in the first curve count, saving, auxiliary exponent
    # at the origin, removal parameter at the origin, J/R, exact gap.
    triples = [
        (80, "2.9452", F(1), F(0), ".88", ".94", 100, F(3958254, 125)),
        (80, "2.93832", F(56, 57), F(0), ".92", ".96", 100,
         F(132461082, 625)),
        (500, "2.90718", F(1), F(".0475"), ".986", ".997", 500,
         F(17018404371, 200)),
    ]
    for k, b, mult, sigma, delta0, mu0, factor, expected in triples:
        xi = 3 - F(b)
        size, primary, aux = four_counts(k, k)
        margins = []
        for lam, ell, c in vertices(xi):
            d = 2 - 2 * lam - ell - c
            q0 = 3 - xi - ell
            beta = d - q0 / 2
            m4 = 1 - 4 * lam - (ell + c) / 2
            coefficient = 3 * d - 5 * q0 / 3
            require(above_sqrt3(m4, 2 * coefficient), (b, "adjacent"))
            require(above_sqrt3(m4 - beta + sigma, mult * coefficient),
                    (b, "first curves"))
            if k == 500:
                require(q0 > 7 * F(".38") and m4 > beta > sigma,
                        "two-point resultant and positive saving")
            offset = 4 * lam + ((ell + c) / 2 if k == 500 else 0)
            delta, mu = F(delta0) - offset, F(mu0) - offset
            require(0 < delta < mu < m4, (b, "strict removal parameters"))
            require((4 * size + 1) * delta < (mu - delta) * factor * size,
                    (b, "prime layers"))
            margins.append(q0 * primary + delta * aux - 2 * k * d * size)
        require(min(margins) == expected > 0, (b, "determinant gap"))
        print("R016", b, "k, R, T, B, gap:", k, size, primary, aux, expected)

    def curve_test(xi, factor):
        return above_sqrt3((1 - xi) / 2, factor * (1 + 5 * xi / 3))

    for lo, hi, factor in ((".054831", ".054832", F(1)),
                           (".061689", ".061690", F(56, 57))):
        require(curve_test(F(lo), factor) and not curve_test(F(hi), factor),
                "curve threshold bracket")
    require(above_sqrt3(F(1, 2), 1 + 5 * F(".0928203") / 3)
            and not above_sqrt3(F(1, 2), 1 + 5 * F(".0928204") / 3),
            "adjacent-layer threshold bracket")
    # A deliberately stale parameter produces a negative comparison.
    r, t, aux = four_counts(80, 80)
    require(F("2.93832") * t + F(".88") * aux - 320 * r
            == -F(132192918, 625), "old power should fail")
    require(F("2.90718") * t + aux - 320 * r < 0, "old width should fail")
    r, t, aux = four_counts(500, 500)
    require(F("2.907") * t + F(".986") * aux - 2000 * r == F(302657607, 4)
            and not above_sqrt3(F(1, 2), 1 + 5 * F(".093") / 3),
            "a positive forcing gap alone is insufficient")


def four_row_trials():
    # k, l, b, epsilon, number of prime layers divided by the slice size.
    choices = [
        (1000, 600, "2.86", ".0005", 20000),
        (50000, 30000, "2.859", ".00001", 10**6),
        (850000, 500000, "2.85895", ".000001", 10**7),
        (10**9, 589454000, "2.85894542", ".000000001", 10**10),
    ]
    for k, l, b, eps, factor in choices:
        size, primary, aux = four_counts(k, l)
        h = (k + l) * size
        origin = F(b) * primary + (1 - F(eps)) * aux - 2 * h
        slopes = (2 * h - 4 * aux, h - primary - F(aux, 2), h - F(aux, 2))
        require(min(origin, *slopes) > 0, (b, "four-row forcing"))
        require(F(4 * size + 1, factor * size) < F(eps) / 2
                and 1 - F(eps) > 2 * (3 - F(b)), (b, "removal"))
        if b == "2.85894542":
            require(origin == F(396129592503088075923283686775029, 10**6),
                    "fixed four-row witness")
        print("R017 four-row trial", b, "origin:", origin)


def current_exclusions():
    """Strict projected-count margins in the current two extractions."""
    xi = F(".144")
    for rows, limit in ((4, None), (5, F(".003"))):
        points = vertices(xi, limit)
        for lam, ell, c in points:
            q0 = 3 - xi - ell
            d = 2 - 2 * lam - ell - c
            b_min = 1 - lam - ell - c
            ratio = 1 - rows * lam - (ell + c) / 2
            beta = d - q0 / 2
            zeta = F(".57") - ell / 5
            require(q0 - 5 * zeta == F(".006"), "three projections")
            need = (ratio / 2, ratio - beta + zeta / 8)
            easy = F(".468") - 2 * lam - (ell + c) / 4
            require(ratio > beta and min(need) > easy > 0,
                    "projection demand")
            for i, u in ((4, 3 * d - 2 * q0),
                         (5, 3 * d - F(17, 10) * q0 - F(2, 5) * b_min),
                         (6, 3 * d - F(13, 6) * q0 + F(4, 3))):
                require(max(F(0), u)**2 < i * easy**2, (rows, i, "surface"))
            # j >= floor + 4E. The cost expressions decrease with E.
            floor = F("1.421") + ell + 5 * c + (4 * lam if rows == 4 else 0)
            require(4 * (min(need) - 3 * d / 2 + q0) >= floor,
                    "quadratic gradient threshold")
            require(floor > F("1.42") and b_min >= F(".856"),
                    "quadratic input")
            height_max = q0 - floor
            require(max(2 * height_max, 6 * height_max - 2 * q0)
                    < 3 * b_min - F(".09"), "quadratic counting gap")
        print("Current projection inequalities on", len(points),
              "vertices for", rows, "rows")


def current_comparison():
    r, t, aux = four_counts(1000, 600)
    require((r, t, aux) == (289201801, 281905600900, 119256670400),
            "current four-row dimensions")
    h = 1600 * r
    origin = F("2.856") * t + F(".9995") * aux - 2 * h
    slopes = (2 * h - 4 * aux, h - t - F(aux, 2), h - F(aux, 2), t)
    require(slopes == (448419081600, 121188945500, 403094546400, 281905600900),
            "four-row coefficients")
    restricted = origin + F(".003") * slopes[0]
    require(origin == -F(5631624824, 5) and restricted == 218932280,
            "actual four-row restriction")
    print("Current four-row comparison at the origin and at lambda=.003:",
          origin, restricted)

    caps = (16, 16, 8, 8, 8)
    r, t = slice_counts(caps, 28)
    aux = tail_order(caps, 28)
    require((r, t, aux) == (9753, 172620, 62874), "five-row dimensions")
    require(F(4 * r + 1, 1000 * r) < F(".005"), "five-row removal")
    for lam, ell, c in vertices(F(".144"), F(".003")):
        d = 2 - 2 * lam - ell - c
        boundary = 1 - 5 * lam - (ell + c) / 2
        require(boundary > F(".01"), "positive auxiliary power")
        q0 = F("2.856") - ell
        gap = q0 * t + (boundary - F(".01")) * aux - 28 * d * r
        require(gap == F(453999, 50) + 231798 * lam + 69027 * ell + 241647 * c,
                "five-row coefficients")
        quotient = 947 * q0 + 318 * boundary - 1204 * d
        require(quotient == F("614.632") + 818 * lam + 98 * ell + 1045 * c,
                "quotient coefficients")
        require(quotient > 612, "quotient versus actual-root upper bound")
    # A weaker threshold can force the equation, without proving the
    # required exclusion on the four-coordinate projections.
    require(F("2.813") * t + F(".99") * aux - 56 * r == F(41433, 25),
            "isolated determinant calculation")
    print("Five-row origin:", F(453999, 50), "quotient excess per degree:",
          (F("614.632") - 612) / 510)


def main():
    early_alternatives()
    params_16()
    count_crosschecks()
    parity_checks()
    four_row_trials()
    current_exclusions()
    current_comparison()
    require(F("2.90718") - F("2.856") == F(".05118"), "overall difference")
    require(F(".5") + F(".001156")**2 / 4 == F(".500000334084"),
            "archived residual fraction")
    require(F(".008")**2 > F(".00006"), "window pair-density slack")
    print("PASS. These checks concern arithmetic, not asymptotic hypotheses.")


if __name__ == "__main__":
    main()
