"""Exact triple cells, the primitive plane modulo q, and an affine fourth hit.

The denominator of the hit radius is N. A cell of zero length counts for
the closed test only. All coordinates are integers or rational numbers.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import floor, gcd, lcm

if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def cross(x, y):
    return tuple(x[i]*y[j] - x[j]*y[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def cells(v, h, N):
    """Scan the fastest row. Store closed intervals in units of 1/den."""
    assert max(v) == v[2] and N >= 5 and dot(v, h) == 0
    assert gcd(*h) == 1 and all(h)
    den = N*lcm(*v)
    steps = [den//(N*x) for x in v]
    out = {}
    for k in range(v[2]+1):
        # At k/v[2] the error is at most 2/N < 1/2 for a possible hit.
        m = tuple((2*x*k+v[2])//(2*v[2]) for x in v)
        if dot(h, m) or not all(cross(v, m)):
            continue
        lo = max([0] + [(N*y-1)*s for y, s in zip(m, steps)])
        hi = min([den] + [(N*y+1)*s for y, s in zip(m, steps)])
        if lo <= hi:
            assert 0 < lo and hi < den  # Distinct centres exclude the seam.
            assert len({F(y, x) % 1 for y, x in zip(m, v)}) == 3
            out[m] = lo, hi
    return den, out


def independent(v, h, N, den):
    """Sweep all row endpoints and every open cell between them."""
    cuts = {0, den}
    for x in v:
        for r in range(x+1):
            for d in (-1, 1):
                t = (N*r+d)*(den//(N*x))
                if 0 < t < den:
                    cuts.add(t)
    cuts = sorted(cuts)
    endpoints = {}
    lengths = Counter()

    def at(twice):
        m = tuple((x*twice+den)//(2*den) for x in v)
        if dot(m, h) or any(N*abs(x*twice-2*y*den) > 2*den for x, y in zip(v, m)):
            return None
        if len({F(y, x) % 1 for y, x in zip(m, v)}) == 3:
            return m
        return None

    for t in cuts:
        m = at(2*t)
        if m is not None:
            start = endpoints.get(m, (t, t))[0]
            endpoints[m] = start, t
    for a, b in zip(cuts, cuts[1:]):
        m = at(a+b)
        if m is not None:
            lengths[m] += b-a
    assert lengths == {m: hi-lo for m, (lo, hi) in endpoints.items() if hi > lo}
    return endpoints


def triples():
    total = labels = points = residues = 0
    planes = set()
    for a in range(1, 11):
        for b in range(a+1, 16):
            for x, y, z in ((1, 1, 1), (2, 1, 1), (2, 3, 2), (3, 5, 4)):
                h = (x, y, -z)
                for g in (1, 3):
                    v = (g*z*a, g*z*b, g*(x*a+y*b))
                    d = gcd(*v)
                    for N in (5, 7, 9):
                        den, intervals = cells(v, h, N)
                        total += 1
                        assert independent(v, h, N, den) == intervals
                        for m, (lo, hi) in intervals.items():
                            labels += hi > lo
                            points += hi == lo
                            mirror = tuple(x-y for x, y in zip(v, m))
                            assert intervals[mirror] == (den-hi, den-lo)
                            vec = cross(tuple(x//d for x in v), m)
                            J = vec[0]//h[0]
                            assert J and vec == tuple(J*j for j in h)
                            for i, j, k in ((1, 2, 0), (2, 0, 1), (0, 1, 2)):
                                ell = gcd(m[i], m[j])
                                c = gcd(v[i], v[j])
                                dk = c//d
                                D, rem = divmod(abs(v[i]*m[j]-v[j]*m[i]), ell*c)
                                assert not rem and not h[k] % dk
                                assert ell*D == abs(J*(h[k]//dk))
                    for q in (2, 4, 6, 9, 12):
                        x0 = tuple(u//d % q for u in v)
                        key = h, q, x0
                        if key in planes:
                            continue
                        planes.add(key)
                        # On h.r = 0 each value J in (v/d) x r = J h occurs q times.
                        inverse = {tuple(j*t % q for t in h): j for j in range(q)}
                        assert len(inverse) == q
                        counts = Counter()
                        for r in product(range(q), repeat=3):
                            if dot(h, r) % q == 0:
                                y0 = tuple(w % q for w in cross(x0, r))
                                counts[inverse[y0]] += 1
                                residues += 1
                        assert counts == {j: q for j in range(q)}
    assert (total, labels, len(planes), residues) == (2280, 10760, 545, 49350)
    assert points == 1720
    print("Triple partitions, positive cells, isolated points", total, labels, points)
    print("Residue planes, admissible residues", len(planes), residues)


def fourth():
    tests = hits = zero_hits = incompatible = contacts = tied = 0
    for x, y, z in ((1, 1, 1), (3, 5, 4), (2, 3, 2)):
        h = (x, y, -z)
        for A, B in ((47, 71), (89, 157), (139, 151)):
            v = (6*z*A, 6*z*B, 6*(x*A+y*B))
            for N in (37, 71):
                den, intervals = cells(v, h, N)
                for a0 in ((1, 1, 0), (2, -1, 0), (-1, 0, 1),
                           (1, 0, 1), (0, 1, 1), (1, 2, 1)):
                    # The large component along h vanishes on v and every m.
                    a = tuple(i+317*j for i, j in zip(a0, h))
                    for q in (1, 2, 3):
                        u, rem = divmod(dot(a, v), q)
                        assert rem == 0
                        if u <= 0 or u in v:
                            continue
                        assert 100*max(q*q, dot(a0, a0)) < N*N
                        for phase in (F(0), F(1, q), F(1, q*N), F(1, 2*q), F(1, 7)):
                            r = -floor(q*phase+F(1, 2))
                            tie = abs(q*phase+r) == F(1, 2)
                            unit = lcm(den, phase.denominator, N)
                            radius = unit//N
                            scale = u*(unit//den)
                            offset = phase.numerator*(unit//phase.denominator)
                            for m, (lo, hi) in intervals.items():
                                if hi == lo:
                                    continue  # Match the original positive-length triple sample.
                                tests += 1
                                left, right = scale*lo-offset, scale*hi-offset
                                start, stop = left-radius, right+radius
                                # Positive length uses a strict inequality in both directions.
                                actual = list(range(start//unit+1, -(-stop//unit)))
                                closed = list(range(-(-start//unit), stop//unit+1))
                                am = dot(a, m)
                                assert am == dot(a0, m)
                                for rr in ((r, r+1) if tie else (r,)):
                                    n0, rem = divmod(am+rr, q)
                                    low = q*left-(am+rr)*unit
                                    high = q*right-(am+rr)*unit
                                    assert actual == ([n0] if not rem and low < q*radius and high > -q*radius else [])
                                    assert closed == ([n0] if not rem and low <= q*radius and high >= -q*radius else [])
                                if tie:
                                    assert not closed
                                    tied += 1
                                contacts += len(closed)-len(actual)
                                hits += len(actual)
                                zero_hits += phase == 0 and bool(actual)
                                incompatible += bool((am+r) % q)
    assert (tests, hits, zero_hits, incompatible) == (61920, 19311, 6486, 24984)
    assert (tied, contacts) == (12384, 6)
    print("Fourth-row tests, positive overlaps, zero-phase overlaps", tests, hits, zero_hits)
    print("Incompatible lifts, phase ties, endpoint-only contacts", incompatible, tied, contacts)


if __name__ == "__main__":
    triples()
    fourth()
