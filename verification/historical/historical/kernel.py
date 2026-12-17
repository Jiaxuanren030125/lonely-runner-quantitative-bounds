"""Opposite edges, even moduli and singular lifts of a four-row quadric."""

from itertools import permutations, product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")


def determinant(C):
    value = 0
    for cols in permutations(range(4)):
        inversions = sum(cols[i] > cols[j] for j in range(4) for i in range(j))
        value += (-1)**inversions * prod(C[i][j] for i, j in enumerate(cols))
    return value


def raw_edges():
    """Impose the four gradient congruences before imposing the root equation."""
    patterns = rejected = 0
    for G in range(2, 8):
        actual = set()
        for edges in product(range(G), repeat=6):
            a, b, c, d, e, f = edges  # 12, 13, 14, 23, 24, 34
            if any(s % G for s in (a+b+c, a+d+e, b+d+f, c+e+f)):
                continue
            if gcd(G, *edges) != 1:
                continue
            if sum(edges) % G:
                # For even G the sum of all four rows only gives 2F = 0.
                assert G % 2 == 0 and sum(edges) % G == G//2
                assert (a, b, c) != (f, e, d)
                rejected += 1
                continue
            assert (a, b, c) == (f, e, d)
            actual.add(edges)
        predicted = {(r, s, (-r-s) % G, (-r-s) % G, s, r)
                     for r, s in product(range(G), repeat=2) if gcd(r, s, G) == 1}
        assert actual == predicted
        patterns += len(actual)
    assert (patterns, rejected) == (119, 48)
    print("Six-edge tests for G=2..7, admissible patterns, rejected by F", patterns, rejected)


def lifts_and_solutions():
    """Use the primitive residues left by the root and gradient conditions."""
    lifts = ((0, 0, 0), (1, -1, 0), (1, 2, -3))
    shapes = matches = three = factor_two = 0
    ranks = [0, 0]
    for G in range(2, 37):
        units = [i for i in range(1, G) if gcd(i, G) == 1]
        for r, s in product(range(G), repeat=2):
            if gcd(G, r, s) > 1:
                continue
            u = -r-s
            a, b, c = gcd(r, G), gcd(s, G), gcd(u, G)
            assert gcd(a, b) == gcd(b, c) == gcd(a, c) == 1
            A, B, C = (G//gcd(G, 2*k) for k in (b*c, a*c, a*b))
            assert lcm(B, C) == G//gcd(G, 2*a)
            assert lcm(A, B, C) == G//gcd(G, 2)
            shapes += 1
            three += min(a, b, c) > 1
            for i, j, k in lifts:
                R, S, U = r+i*G, s+j*G, u+k*G
                mat = ((0, r, s, u), (r, 0, U, S), (s, U, 0, R), (u, S, R, 0))
                assert all(sum(row) % G == 0 for row in mat)
                assert sum(map(sum, mat)) == 0
                value = determinant(mat)
                ranks[int(value != 0)] += 1
                H, K, L = r*R, s*S, u*U
                P = L-H-K
                assert P % (a*b) == 0
                assert value == P*P-4*H*K
                assert value % (G*G) == 0
            # All unit vectors in the kernel, normalized to first coordinate one.
            # Since (G,r,s,u)=1, the map z -> (uz,sz,rz) is injective.
            inverse = {(u*z % G, s*z % G, r*z % G): z for z in units}
            assert len(inverse) == len(units)
            for x, y in product(units, repeat=2):
                if (u+s*x+r*y) % G:
                    continue
                z = inverse.get(((-r*x-s*y) % G, (-r-u*y) % G, (-s-u*x) % G))
                if z is None:
                    continue
                assert all(sum(a0*t for a0, t in zip(row, (1, x, y, z))) % G == 0
                           for row in mat)
                assert (x-1) % A == (y-z) % A == 0
                assert (y-1) % B == (x-z) % B == 0
                assert (z-1) % C == (x-y) % C == 0
                factor_two += bool((x-1) % (G//(b*c)))
                matches += 1
    assert (shapes, three, matches) == (13343, 48, 65219)
    assert ranks == [13540, 26489]
    assert factor_two == 3408
    print("Primitive patterns, all three gcds nontrivial", shapes, three)
    print("Lifted matrices with zero and nonzero determinant", *ranks)
    print("Normalized kernel vectors, first matching requiring factor two", matches, factor_two)


if __name__ == "__main__":
    raw_edges()
    lifts_and_solutions()
