"""Local determinant laws for the sieve and the vertical strip.

All spaces in these tests are finite. In particular the frame is uniform
by construction. These examples do not justify replacing a real frame.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def determinant(rows):
    if len(rows) == 2:
        (a, b), (c, d) = rows
        return a*d-b*c
    (a, b, c), (d, e, f), (g, h, i) = rows
    return a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g)


def cubes(p, m, second):
    """Count invertibility patterns at the four vertices in two directions."""
    rows = tuple(product(range(p), repeat=m))
    plus = {(a, b): tuple((x+y) % p for x, y in zip(a, b))
            for a, b in product(rows, repeat=2)}
    invertible = {matrix: int(determinant(matrix) % p != 0)
                  for matrix in product(rows, repeat=m)}
    histogram = Counter()
    for base, first in invertible.items():
        for x in rows:
            shifted = (plus[base[0], x],) + base[1:]
            pattern = first + 2*invertible[shifted]
            for y in rows:
                left = base[:second] + (plus[base[second], y],) + base[second+1:]
                right = shifted[:second] + (plus[shifted[second], y],) + shifted[second+1:]
                histogram[pattern + 4*invertible[left] + 8*invertible[right]] += 1
    size = p**(m*m+2*m)
    assert sum(histogram.values()) == size
    gl = prod(1-F(1, p**j) for j in range(1, m+1))
    assert F(1, p) <= 1-gl <= F(1, p)+F(2, p*p)
    for i in range(4):
        assert sum(count for mask, count in histogram.items() if mask >> i & 1) == gl*size
    for i, j in combinations(range(4), 2):
        both = sum(count for mask, count in histogram.items()
                   if not mask & ((1 << i) | (1 << j)))
        assert both*p*p <= 5*size
    # At zero spectral parameters, denominator (1-1/p)^|I|.
    # A local divisor factor on I is (1 - 1_singular)^2.
    a = F(p-1, p)
    for which, small in product(range(16), (False, True)):
        required = 15 if small else which
        expected = sum(count for mask, count in histogram.items()
                       if mask & required == required)
        ratio = F(0)
        for mask, count in histogram.items():
            value = F(count)
            for i in range(4):
                bad = 1-(mask >> i & 1)
                if which >> i & 1:
                    value *= 1-2*bad+bad**2
                elif small:
                    value *= (1-bad)/a
            ratio += value
        assert ratio / a**which.bit_count() == expected / a**required.bit_count()
    return size


def dot(row, column):
    return sum(x*y for x, y in zip(row, column, strict=True))


def projective(column, p, s):
    pivot = next(i for i in range(s, len(column)) if column[i])
    inverse = pow(column[pivot], -1, p)
    return tuple(x*inverse % p for x in column)


def canonical(line, p, s):
    """Basis of the row lattice annihilating a line, preserving free columns."""
    n = len(line)
    pivot = next(i for i in range(s, n) if line[i])
    assert line[pivot] == 1
    basis = [[int(i == j) for j in range(n)] for i in range(n)]
    for i, row in enumerate(basis):
        row[pivot] = p if i == pivot else -line[i]
    assert determinant([row[s:] for row in basis[s:]]) == p
    return basis, pivot


def frames(p, m):
    """Enumerate the bottom SL block. Give the free row its exact multiplicity."""
    rows = tuple(product(range(p), repeat=m))
    columns = Counter(tuple(row[-1] for row in block) for block in product(rows, repeat=m)
                      if determinant(block) % p == 1)
    count = sum(columns.values())
    assert count*(p-1) == prod(p**m-p**j for j in range(m))
    assert len(columns) == p**m-1 and not columns[(0,)*m]
    assert len(set(columns.values())) == 1
    nlines = 0
    for s in ((1,) if m == 2 else (0, 1)):
        weights = {top+col: multiplicity*p**(s*(m-1)) for col, multiplicity in columns.items()
                   for top in product(range(p), repeat=s)}
        lines = {projective(x, p, s) for x in weights}
        order = sum(weights.values())
        assert len(lines)*(p-1) == p**s*(p**m-1)
        assigned = Counter()
        for line in lines:
            basis, _ = canonical(line, p, s)
            valid = [x for x in weights if all(dot(row, x) % p == 0 for row in basis)]
            assert len(valid) == p-1
            assert F(sum(weights[x] for x in valid), order) == F(p-1, p**s*(p**m-1))
            assigned.update(valid)
        assert set(assigned) == set(weights) and set(assigned.values()) == {1}
        nlines += len(lines)
    return count, nlines


def integral_quotients(p, m):
    rows = tuple(product((-1, 0, 1), repeat=m))
    lines = {projective(x, p, 0) for x in product(range(p), repeat=m) if any(x)}
    tested = 0
    for block in product(rows, repeat=m):
        if determinant(block) != p:
            continue
        ordinary, = [x for x in lines if all(dot(row, x) % p == 0 for row in block)]
        for s in ((1,) if m == 2 else (0, 1)):
            for top in (rows if s else [()]):
                free = (-dot(top, ordinary) % p,) if s else ()
                line = free+ordinary
                matrix = [[0]*s+list(row) for row in block]
                if s:
                    matrix.insert(0, [1, *top])
                basis, pivot = canonical(line, p, s)
                quotient = [row.copy() for row in matrix]
                for row in quotient:
                    row[pivot], rem = divmod(dot(row, line), p)
                    assert rem == 0
                assert determinant([row[s:] for row in quotient[s:]]) == 1
                # Only the pivot column differs from the identity in the basis.
                pivot_col = [row[pivot] for row in basis]
                assert all(dot(q, pivot_col) == v[pivot] for q, v in zip(quotient, matrix))
                assert [row[:s] for row in quotient] == [row[:s] for row in matrix]
                tested += 1
    assert tested > 0
    return tested


def main():
    total = sum(cubes(p, m, j) for p, m in ((2, 2), (3, 2), (5, 2), (2, 3))
                for j in (0, 1))
    assert total == 860420
    # When a direction vanishes modulo 7, two matrices coincide.
    diagonal = 1-(1-F(1, 7))*(1-F(1, 49))
    assert diagonal == F(55, 343) > F(5, 49)
    print("PASS determinants | cubes", total, "| 48 pairs | 256 local factors")
    orders, lines = zip(*(frames(p, m) for p in (2, 3, 5) for m in (2, 3)))
    tests = sum(integral_quotients(p, m) for p, m in ((2, 2), (2, 3), (3, 3)))
    assert (sum(orders), sum(lines), tests) == (377934, 307, 61188)
    print("PASS frames | special linear matrices, lines, integral quotients",
          sum(orders), sum(lines), tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    main()
