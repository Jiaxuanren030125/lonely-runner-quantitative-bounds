"""Check two distinct interpolation calculations using rational arithmetic.

The first uses a rational interpolant at perturbed sampling nodes. The
second tests the residue coefficient bound for a linear grid and the
corrected remainder using a supplied common-point lower bound u.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import ceil, factorial, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def perturbed_nodes():
    """Evaluate rational interpolants of polynomials of degree at most 11."""
    rng = Random(468)
    checks = 0
    for r in range(2, 9):
        points = [1 - Q(1, r) - Q(s, r**6) for s in range(-r**4, r**4 + 1)]
        for i in range(40):
            m = 2 + i % 7
            z = rng.sample(points, m)
            coef = [Q(rng.randint(-20, 20), 21) for _ in range(12)]
            f = [sum(c * u**k for k, c in enumerate(coef)) for u in z]
            P0 = sum(
                f[a] * prod(-z[b] * (1 - z[a] * z[b]) / (z[a] - z[b])
                            for b in range(m) if a != b)
                for a in range(m)
            )
            L = sum(
                prod((1 - z[a] * z[b]) / abs(z[a] - z[b]) for b in range(m) if a != b)
                for a in range(m)
            )
            assert L <= m * (2 * r**6)**(m - 1)
            largest = max(map(abs, f))
            assert abs(P0) <= L * largest
            assert abs(coef[0] - P0) <= prod(z) * (sum(map(abs, coef)) + L * largest)
            checks += 1
    return checks


def linear_grid():
    """Exhaust subsets of an eight-point grid to check the factorial factor."""
    checks = 0
    size = 8
    for r in (2, 4, 6):
        grid = [1 - Q(1, 8 * r) * (1 + Q(j, size - 1)) for j in range(size)]
        for m in range(2, size + 1):
            for nodes in combinations(grid, m):
                total = Q(0)
                for j, t in enumerate(nodes):
                    weight = (1 - t**2) * prod(
                        u * (1 - t * u) / abs(t - u) for u in nodes if u != t
                    )
                    assert weight <= Q((4 * size)**(m - 1),
                                       factorial(j) * factorial(m - j - 1))
                    total += weight
                assert total <= Q((8 * size)**(m - 1), factorial(m - 1))
                checks += 1
    return checks


def exp_bounds(x):
    """Enclose exp(x) at a nonnegative rational by a Taylor sum and tail."""
    assert 0 <= x <= 12
    term = lower = Q(1)
    for k in range(1, 81):
        term *= x / k
        lower += term
    # Every ratio after term 81 is at most x/82.
    return lower, lower + term * x / 81 / (1 - x / 82)


def common_point():
    """Verify m = ceil(8r log(80/u)) without computing a floating logarithm."""
    # Each tuple lists m in order of the four reciprocals of u.
    expected = {1: (36, 41, 58, 91), 2: (71, 82, 115, 182), 4: (141, 163, 229, 363)}
    checks = 0
    for r, orders in expected.items():
        for inv, m in zip((1, 2, 16, 1024), orders):
            u = Q(1, inv)
            _, upper = exp_bounds(Q(m - 1, 8 * r))
            lower, _ = exp_bounds(Q(m, 8 * r))
            assert upper < 80 / u <= lower
            assert 20 * (1 - Q(1, 8 * r))**m <= u / 4
            for delta in (Q(1, 2), Q(1, 7)):
                size = ceil(8 * m / delta)
                assert Q(m, size) <= delta / 8
                checks += 1
    return checks


def main():
    a, b, c = perturbed_nodes(), linear_grid(), common_point()
    assert (a, b, c) == (280, 741, 24)
    print(f"PASS {a} rational interpolants, {b} grid subsets, "
          f"{c} common-point parameter triples")


if __name__ == "__main__":
    main()
