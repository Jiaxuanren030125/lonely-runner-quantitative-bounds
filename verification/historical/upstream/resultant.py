"""Exact two-point resultant checks in a family of biquadratic examples.

Both binary forms are pulled back by U=A/B and V=(Y+1)/(2Y-1).
The second form has a coefficient t in {2,3}. The t=2 family includes
examples in which the degree drops after dehomogenizing in X.
"""
from itertools import permutations, product
from math import gcd


def add(*polys):
    assert len(set(map(len, polys))) == 1
    return [sum(col) for col in zip(*polys)]


def times(c, poly):
    return [c*x for x in poly]


def multiply(*polys):
    out = [1]
    for poly in polys:
        next_poly = [0]*(len(out)+len(poly)-1)
        for i, x in enumerate(out):
            for j, y in enumerate(poly):
                next_poly[i+j] += x*y
        out = next_poly
    return out


def terms():
    for perm in permutations(range(4)):
        powers = tuple(col-shift for col, shift in zip(perm, (0, 1, 0, 1)))
        if min(powers) < 0 or max(powers) > 2:
            continue
        assert sum(powers) == 4
        inv = sum(a > b for i, a in enumerate(perm) for b in perm[i+1:])
        yield (-1)**inv, powers


SYLVESTER = tuple(terms())


def pullback(A, B, t):
    # F = U^2 + U V^2 + 2 V and G = U + V^2 + t U^2 V.
    # Each is multiplied by B^2 E^2 for C=Y+1 and E=2Y-1.
    aa, ab, bb = multiply(A, A), multiply(A, B), multiply(B, B)
    C, E = (1, 1), (-1, 2)
    cc, ce, ee = multiply(C, C), multiply(C, E), multiply(E, E)
    f = [add(times(ee[i], aa), times(cc[i], ab), times(2*ce[i], bb)) for i in range(3)]
    g = [add(times(ee[i], ab), times(cc[i], bb), times(t*ce[i], aa)) for i in range(3)]
    return f, g


def resultant(f, g):
    return add(*(times(sign, multiply(f[i], f[j], g[k], g[l]))
                 for sign, (i, j, k, l) in SYLVESTER))


def norm(poly, radius):
    return max(abs(x)*radius**j for j, x in enumerate(poly))


def primitive(form):
    content = gcd(*(x for row in form for x in row))
    assert content
    return content, [[x//content for x in row] for row in form]


def run():
    assert len(SYLVESTER) == 8
    bases = boxes = drops = scaled = 0
    for a, b, c, d in product((-4, -3, -2, -1, 1, 2, 3, 4), repeat=4):
        q = abs(a*d-b*c)
        if q < 2 or gcd(a, b) > 1 or gcd(c, d) > 1:
            continue
        A, B = (b, a), (d, c)
        bases += 1
        for t in (2, 3):
            f, g = pullback(A, B, t)
            P = resultant(f, g)
            # Before the V substitution the binary quadratic resultant is
            # A B (t A^3 - 2 B^3)^2. The V determinant is -3, raised to 4.
            H = add(times(t, multiply(A, A, A)), times(-2, multiply(B, B, B)))
            assert P == times(81, multiply(A, B, H, H)) and any(P)
            degree = max(i for i, z in enumerate(P) if z)
            assert degree == (6 if t == 2 and a == c else 8)
            drops += int(degree < 8)
            cf, f = primitive(f)
            cg, g = primitive(g)
            scaled += int(cf*cg > 1)
            reduced = resultant(f, g)
            assert P == times((cf*cg)**2, reduced)
            for rx, ry in ((1, 1), (2, 3), (5, 2), (13, 17)):
                L = max(norm(poly, rx)*ry**j for eq in (f, g)
                        for j, poly in enumerate(eq))
                assert norm(reduced, rx)*ry**4 <= len(SYLVESTER)*3**4*L**4
                # The numerical constant below is tested only on these inputs.
                assert norm(reduced, rx) >= 4*q*rx
                boxes += 1
    assert (bases, boxes, drops, scaled) == (1624, 12992, 196, 600)
    print("PASS resultants | bases, norms, degree drops, content reductions",
          bases, boxes, drops, scaled)


def nonprimitive_example():
    # Rescaling both rows does not change U or the normalized equations.
    A, B = (1, 1), (-1, 1)
    f, g = pullback(A, B, 3)
    h = 10**6
    enlarged = pullback(times(h, A), times(h, B), 3)
    for small, large in zip((f, g), enlarged):
        assert [times(h*h, row) for row in small] == large
    enlarged_det = 2*h*h
    assert norm(resultant(f, g), 1) < 4*enlarged_det


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    nonprimitive_example()
    run()
