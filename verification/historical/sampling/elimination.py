"""Enumerate signed elimination paths with repeated rows and full multiplicity.

The variables are integer speeds v, x, y, z between 1 and 10. For H in
{1, 2}, each edge uses a relation av + by + cx = 0, with |a|, |b|, |c|
at most 2H and bc nonzero. No real band or prior label selection is imposed.
"""

from collections import Counter, defaultdict
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def eliminate(a, b, c, A, B, C):
    """Eliminate the common x, retaining the full vector before division."""
    return a * C - A * c, b * C, -B * c


def example():
    """One elimination vector can arise with two different divisors."""
    v, y, z = 1, 4, 5
    seen = set()
    for x, left, right in (
        (7, (-2, -3, 2), (1, -3, 2)),
        (2, (-2, 2, -3), (-4, 2, -3)),
    ):
        for (a, b, c), u in ((left, y), (right, z)):
            assert a * v + b * u + c * x == 0
        assert eliminate(*left, *right) == (-6, -6, 6)
        seen.add(gcd(left[2], right[2]))
    assert seen == {2, 3}


def main():
    example()
    speeds = range(1, 11)
    paths = diagonal = nontrivial = zero = multiple = 0
    for v, H in product(speeds, (1, 2)):
        by_row = defaultdict(list)
        decompositions = Counter()
        divisors = defaultdict(set)
        for a, b, c in product(range(-2 * H, 2 * H + 1), repeat=3):
            if b * c == 0:
                continue
            K = 1 << (abs(c).bit_length() - 1)
            assert K <= abs(c) < 2 * K
            for y in speeds:
                x, remainder = divmod(-a * v - b * y, c)
                if not remainder and x in speeds:
                    by_row[x, gcd(v, y), K].append((y, a, b, c))

        for (x, g, K), edges in by_row.items():
            d = g // gcd(g, x)
            for (y, a, b, c), (z, A, B, C) in product(edges, repeat=2):
                t = gcd(c, C)
                i, j, k = eliminate(a, b, c, A, B, C)
                assert gcd(v, y, z) == g and t % d == 0
                assert gcd(i, j, k) % t == 0
                assert i * v + j * y + k * z == 0 and j * k
                assert max(abs(i), abs(j), abs(k)) <= 8 * H * K

                # Fixing the signed decomposition also fixes t. The
                # multiplicity bound includes all possible x, a and A.
                key = (y, z, i, b, c, B, C)
                decompositions[key] += 1
                assert decompositions[key] <= 1 + 4 * H * t // K
                divisors[y, z, K, i, j, k].add(t)
                paths += 1
                diagonal += y == z
                nontrivial += d > 1
                zero += i == 0
        multiple += sum(len(values) > 1 for values in divisors.values())

    assert (paths, diagonal, nontrivial, zero, multiple) == (
        243812, 62476, 23448, 41972, 4836
    )
    print(f"PASS {paths} paths, {diagonal} diagonal, {nontrivial} with d > 1, "
          f"{zero} with i = 0, {multiple} groups with several divisors")


if __name__ == "__main__":
    main()
