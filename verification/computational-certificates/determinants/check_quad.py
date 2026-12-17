"""Finite checks for the column deletion. No external packages or data."""
from fractions import Fraction as Fr
from itertools import combinations, permutations
from math import gcd, lcm, prod


def kernel_test():
    patterns = vectors = mixed = even_loss = 0
    for G in (*range(2, 43), 60, 72, 84, 90, 105, 120):
        units = [s for s in range(G) if gcd(s, G) == 1]
        for u in range(G):
            ys = {}
            for y in units:
                ys.setdefault(u*y % G, []).append(y)
            for v in range(G):
                if gcd(u, v, G) > 1:
                    continue
                h = -u-v
                a, b, c = (gcd(G, x) for x in (u, v, h))
                assert gcd(a, b) == gcd(b, c) == gcd(a, c) == 1
                patterns += 1
                mixed += min(a, b, c) > 1
                mods = [G//gcd(G, 2*d) for d in (b*c, a*c, a*b)]
                assert lcm(*mods[1:]) == G//gcd(G, 2*a)
                assert lcm(*mods) == G//gcd(G, 2)
                # Enumerate every normalized unit solution. The last row
                # selects y, then the first three rows determine z jointly.
                zs = {(h*z % G, v*z % G, u*z % G): z for z in units}
                assert len(zs) == len(units)
                for x in units:
                    for y in ys.get((-h-v*x) % G, []):
                        z = zs.get(((-u*x-v*y) % G, (-u-h*y) % G,
                                    (-v-h*x) % G))
                        if z is None:
                            continue
                        vectors += 1
                        pairs = ((1-x, y-z), (1-y, x-z), (1-z, x-y))
                        for (s, t), m in zip(pairs, mods):
                            assert s % m == t % m == 0
                        even_loss += bool((x-1) % (G//(b*c)))
    assert mixed and even_loss
    print("primitive patterns, all gcds > 1, normalized vectors, "
          "first matching needs 2:", patterns, mixed, vectors, even_loss)


def matrix_test():
    numer = [127, -131, 137, -139]
    denom = [149, 151, 157, 163]
    t = [Fr(a, b) for a, b in zip(numer, denom)]
    pairs = tuple(combinations(range(4), 2))
    signs = [(p, (-1)**sum(p[i] > p[j] for i, j in pairs))
             for p in permutations(range(4))]
    counts = [0, 0]
    for G in range(2, 61):
        for u, v in [(1, 1), (2, 3), (5, 7), (7, 8), (11, 13), (17, 19)]:
            a, b = u+G, v+G
            h = -a-b
            for k in (0, G):
                values = (a, b, h, h, b-k, a+k)
                raw = [Fr(V*prod(numer), 1)/t[i]/t[j]
                       for V, (i, j) in zip(values, pairs)]
                assert all(x.denominator == 1 for x in raw)
                divisor = gcd(*(int(x) for x in raw))
                assert gcd(G, divisor) == 1
                C = [[0]*4 for _ in range(4)]
                coeff = [int(x)//divisor for x in raw]
                for x, (i, j) in zip(coeff, pairs):
                    C[i][j] = C[j][i] = x
                grad = [sum(x*y for x, y in zip(row, t)) for row in C]
                assert all(x.numerator % G == 0 for x in grad)
                assert sum(x*y for x, y in zip(t, grad)) == 0
                det = sum(s*prod(C[i][j] for i, j in enumerate(p))
                          for p, s in signs)
                assert (det == 0) == (k == 0)
                assert C[0][1]*C[0][2]*C[1][2] != 0  # rank at least three
                counts[int(det != 0)] += 1
                A, B, H = [coeff[i]*coeff[-1-i] for i in range(3)]
                P = H-A-B
                assert P % (gcd(G, u)*gcd(G, v)) == 0
                assert det == P*P-4*A*B and det % (G*G) == 0
                q = G*12
                lin = [x.numerator for x in grad]
                content = gcd(*(q*x for x in lin), *(q*q*x for x in coeff))
                assert content == q*gcd(q, *lin)
    print("signed rational roots, rank 3 and 4:", *counts)


def endpoint_test():
    # Units of 1/10000. Verify the uniform affine bounds at simplex vertices.
    for r, cap in [(4, 720), (5, 30)]:
        margins = []
        for lam in [0, cap]:
            extent = 1440-2*lam
            for ell, c in [(0, 0), (extent, 0), (0, extent//2)]:
                for E in [0, 1440+ell]:
                    b = 10000-lam-ell-c
                    g = 28560-ell+E
                    j = 14210+(4*lam if r == 4 else 0)+ell+5*c+4*E-1
                    gamma = g-j
                    margins.append(3*b-max(2*gamma, 6*gamma-2*g))
        assert min(margins) == (1014 if r == 4 else 924)
        print("large-modulus margin for r =", r, "is", Fr(min(margins), 10000))


if __name__ == "__main__":
    kernel_test()
    matrix_test()
    endpoint_test()
