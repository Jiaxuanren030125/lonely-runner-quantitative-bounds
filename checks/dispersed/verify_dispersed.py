"""Exact checks for Triple dilation and dispersed speeds in the lonely runner problem.

Run with Python 3 and the standard library. These checks cover numerical
comparisons and finite lattice arithmetic. They do not test the analytic
or limiting arguments or the additional hypotheses in Section 6.
"""

from fractions import Fraction as Q


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def check_dilation():
    counts = []
    for q in (1, 2, 3):
        counts.append(sum(max(j for j in (1, 2, 3) if q * k % j == 0) == q
                          for k in range(1, 7)))
    require(counts == [2, 4, 6], "period-six counts")
    adjacency = 1 + Q(1, 2) + Q(1, 3)
    visibility = Q(1, 2) + Q(2, 3)
    require(adjacency + 2 * visibility == Q(25, 6), "adjacency coefficient")
    require(visibility == Q(7, 6), "visibility coefficient")
    m, c = Q(23, 40), Q(1863, 100000)
    derivative_bound = visibility * 2 * c * m**2 / (m**2 - c)**2
    require(0 < c < m**2, "positive denominator")
    require(derivative_bound < Q(25, 6) - 1 - 3 * m, "derivative comparison")
    gap = m - Q(1, 3) - m**2 / 2 - Q(25, 6) * c + visibility * c**2 / (m**2 - c)
    require(gap == Q(87959, 3255600000) > Q(1, 40000), "loss margin")
    b = Q("0.75847")
    margin = 1 - m + c - (2 * b - m)**2 / 2
    require(2 * b > m and margin == Q("0.0000045182"), "dispersed margin")
    print("Triple dilation. Loss margin", gap, "and exit-grid margin", margin)
    return m, c


def lattice(u, v):
    """Only the unweighted range u+v <= 32 is needed."""
    z = u + v
    require(0 <= u and 0 <= v and z <= 32, "lattice domain")
    triple = (351 * v * (v - 1) * (v - 2)
              + 1298 * u * v * (v - 1) + 165 * u * (u - 1) * v)
    value = (6084 * (z - 1) - 4838 * u * v - 2223 * v * (v - 1)
             + triple + 7020 * int(z == 0))
    other = (117 * (v - 1) * (v - 4) * (3 * v - 13)
             + (6084 - 6301 * v + 1298 * v**2) * u
             + 165 * v * u**2 + 7020 * int(z == 0))
    require(value == other, "lattice expansion")
    return value


def check_mixed():
    require(351 >= 165 and 1298 >= 2 * 165 and 165 * 30 > 4838 >= 2223,
            "large-total bound")
    require(lattice(0, 0) == 936, "origin")
    values = {(u, z - u): lattice(u, z - u)
              for z in range(1, 33) for u in range(z + 1)}
    edges = [(pt, adj) for pt in values for a, b in ((1, 0), (0, 1))
             for adj in [(pt[0] + a, pt[1] + b)] if adj in values]
    require(len(values) == 560 and min(values.values()) == 0, "vertices")
    require(len(edges) == 1054 and
            min(values[i] + values[j] for i, j in edges) == 936, "edges")
    low = {p: z for p, z in values.items() if z < 936}
    require(low == {(1, 0): 0, (0, 1): 0, (1, 2): 642, (2, 2): 306,
                    (3, 2): 630, (1, 3): 294, (2, 3): 642, (0, 4): 0},
            "low lattice values")
    require(sorted(low[i] + low[j] for i, j in edges if i in low and j in low)
            == [936, 936, 936, 948, 948], "low edges")
    require(936 == 117 * 8 and 7020 * 4 - 1298 > 117 * 8, "expectations")
    require((351 * 6, 1298 * 2, 165 * 2) == (2106, 2596, 330),
            "unordered coefficients")

    def f(x, y):
        return (6084 * (x + y - 1) - 4838 * x * y - 2223 * y**2
                + 351 * y**3 + 1298 * x * y**2 + 165 * x**2 * y)

    def penalty(x):
        return 196 * x - 141 * x**2 + 782 * x**3

    # Four evaluations determine a polynomial of degree at most three.
    for x in range(4):
        y = 2 - x
        require(f(x, y) == penalty(x), "cubic endpoint")
        fy = 6084 - 4838*x - 4446*y + 1053*y**2 + 2596*x*y + 165*x**2
        fyy = -4446 + 2106*y + 2596*x
        require(fy == 1404 + 588*x - 1378*x**2, "first derivative")
        require(fyy == -234 + 490*x, "second derivative")
    x = Q(423, 1000)
    require(-234 + 490*x < 0 and 1404 - 1378*x**2 > 0, "monotonicity in y")
    require(282**2 < 4 * 2346 * 196, "monotonicity in x")
    require(117 - penalty(x) == Q(66890403, 500000000), "first excess")
    require(117 - penalty(Q(2, 5)) == Q(1389, 125), "one fifth excess")
    print("Mixed moment.", len(values), "nonzero vertices,", len(edges),
          "unit edges and both endpoint estimates verified.")


def check_background(m, c):
    z = Q(1429, 100000)
    u = m - Q(1, 2) + c / m
    require(0 < z < m - Q(1, 2) and u == Q(537, 5000) < 1,
            "background domain")
    gap = c - z - (u - z)**2 / 2
    require(gap == Q(105279, 20000000000), "background margin")
    b = (Q(3, 2) + z) / 2
    require(b == Q("0.757145"), "conditional radius")
    slack = Q("0.508") - Q("0.6709") * b
    require(slack == Q(62839, 2000000000), "multiples condition")
    print("Conditional arithmetic. Margin", gap, "and window slack", slack)


if __name__ == "__main__":
    m0, c0 = check_dilation()
    check_mixed()
    check_background(m0, c0)
    print("All exact checks passed.")
