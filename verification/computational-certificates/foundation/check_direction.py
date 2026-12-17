"""Small exact tests for selected steps in the direction comparison.

Run with Python 3.10 or newer, without -O. No input files are required.
These are finite checks of identities and inequalities, with no test of
the asymptotic constants or the conjecture.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, gcd, lcm


def pieces(speeds, radius):
    """Integrate closed hit sets up to their null endpoints."""
    assert 0 < radius < F(1, 2)
    # The signs of the rows do not affect their sets on the circle.
    v = tuple(abs(x) for x in speeds)
    den = radius.denominator * lcm(*v)
    edge = den * radius.numerator // radius.denominator
    cuts = {0, den}
    for x in v:
        for j in range(x):
            for signed in (-edge, edge):
                assert (den * j + signed) % x == 0
                cuts.add(((den * j + signed) // x) % den)
    cuts = sorted(cuts)
    for left, right in zip(cuts, cuts[1:]):
        mid = left + right  # In units of 1/(2*den).
        hits = {}
        for i, x in enumerate(v):
            m = (mid * x + den) // (2 * den)
            if abs(mid * x - 2 * den * m) <= 2 * edge:
                hits[i] = m
        yield F(right - left, den), hits


def excess(speeds, radius):
    return sum(dt * max(len(hits) - 1, 0)
               for dt, hits in pieces(speeds, radius))


def check_assignment(cases):
    for size in (3, 4):
        for v in combinations_with_replacement(range(1, 8), size):
            signed = tuple(x * (-1)**i for i, x in enumerate(v))
            owner = {}
            for i, x in enumerate(v):
                for j in range(x):
                    owner.setdefault(F(j, x), i)
            loss = excess(signed, F(1, size))
            for scale in (F(1, 2), F(1), F(5, 4)):
                radius = scale / size
                deleted = F(0)
                pair = Counter()
                for dt, hits in pieces(signed, radius):
                    kept = {i for i, m in hits.items()
                            if owner[F(m % v[i], v[i])] == i}
                    assert bool(hits) == bool(kept)
                    deleted += dt * (len(hits) - len(kept))
                    for ij in combinations(sorted(kept), 2):
                        pair[ij] += dt
                assert deleted <= scale * loss
                assert all(x <= 4 * radius**2 for x in pair.values())
                cases["center assignments"] += 1


def valuation(x, p):
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def check_s4(cases):
    # A zero prime entry designates a modulus with distinct prime factors.
    moduli = {2: 2, 3: 3, 4: 2, 6: 0, 8: 2, 9: 3, 10: 0, 12: 0}
    for n in (3, 4):
        for v in combinations(range(1, 9), n):
            for y in (F(1, 2), F(1), F(2)):
                radius = y / (2*n)
                arcs = list(pieces(v, radius))
                for q, p in moduli.items():
                    target = q * excess(v, radius/q)
                    first = last = any_side = special = F(0)
                    for dt, hits in arcs:
                        marks = [set() for _ in range(4)]
                        for i, j in combinations(hits, 2):
                            a = v[j] * hits[i] - v[i] * hits[j]
                            if a % (q * gcd(v[i], v[j])):
                                continue
                            marks[0].add(j)
                            marks[1].add(i)
                            marks[2].update((i, j))
                            if p:
                                later = (j if valuation(v[i], p)
                                         >= valuation(v[j], p) else i)
                                marks[3].add(later)
                        first += dt * len(marks[0])
                        last += dt * len(marks[1])
                        any_side += dt * len(marks[2])
                        special += dt * len(marks[3])
                    assert max(first, last) <= target
                    assert any_side <= 2 * target
                    cases["S4 fixed orders"] += 2
                    if p:
                        assert special == target
                        cases["S4 prime powers"] += 1


def check_s5(cases):
    for x in range(1025):
        # The expression is affine in the number of central triples.
        for z in {0, comb(x, 3)}:
            y = comb(x, 3) - z
            weight = F(z, x - 2) if x >= 3 else F(0)
            lhs = 6*y - 6*x*(x-1) + 16*x - 16 + 36*weight
            assert lhs >= 2*(x not in (1, 4)) - 18*(x == 0)
            cases["S5 integer endpoints"] += 1
    # Use an upper rational bound for sqrt(10^-5).
    top = F(19, 6000)
    assert top**2 > F(1, 100000)
    assert (18 + 24)*F(1, 100000) + 16*top + F(36, 200) < F(1, 4)


def minors(a, b):
    return [a[i]*b[j] - a[j]*b[i] for i, j in combinations(range(len(a)), 2)]


def check_lattice(cases):
    labels = [(b, m)
              for b in [(1, 0, 0), (0, 2, 0), (2, 4, 0), (6, 0, 6),
                        (0, -3, 3), (-4, 2, 2), (6, -3, 9), (1, 1, 1),
                        (5, -7, 11), (8, 4, -8), (0, 6, 12), (0, 0, 10)]
              for m in range(1, 5) if gcd(*b, m) == 1]
    for (a, m), (b, n) in combinations(labels, 2):
        dets = minors(a, b)
        if not any(dets):
            continue
        for q in range(2, 13):
            # Project all lifts of the two residues. Clearing denominators
            # requires searching modulo q*m and q*n separately.
            image = set()
            for k, j in product(range(q*m), range(q*n)):
                if all((k*n*x + j*m*y) % (q*m*n) == 0 for x, y in zip(a, b)):
                    image.add((k % q, j % q))
            t = lcm(*(q // gcd(q, k, j) for k, j in image))
            s, remainder = divmod(len(image), t)
            assert not remainder and not t % s and not q % t
            assert not gcd(*a, *b) % s
            assert all(d % t == 0 for d in dets)
            for offset in ((0, 0, 0), (2, -3, 5), (-4, 7, 6)):
                da = 3*m*q - sum(x*u for x, u in zip(a, offset))
                db = -n*q - sum(y*u for y, u in zip(b, offset))
                assert all(d % t == 0 for d in minors(a+(da,), b+(db,)))
                cases["extended-column choices"] += 1
            cases["lattice pairs and moduli"] += 1
            if s > 1:
                cases["lattice with s > 1"] += 1
            if t > 1 and gcd(q, m*n) > 1:
                cases["nonunit denominators with t > 1"] += 1


def check_extensions(cases):
    for r, bound in ((1, 12), (2, 7), (3, 4)):
        for m in range(1, bound+1):
            vectors = list(product(range(m), repeat=r))
            for u in vectors:
                s = m // gcd(m, *u)
                distribution = Counter(sum(i*j for i, j in zip(u, b)) % m
                                       for b in vectors)
                assert distribution == {k*(m//s): m**r//s for k in range(s)}
                cases["character extensions"] += 1
                for h in (1, 2, 3, 4, 6):
                    for ell in range(-2*m, 2*m+1):
                        eligible = all(ell*x % m == 0 for x in u)
                        assert eligible == (ell % s == 0)
                        if not eligible:
                            continue
                        y = tuple(ell*x//m for x in u)
                        count = Counter(sum(i*j for i, j in zip(y, a)) % h
                                        for a in product(range(h), repeat=r))
                        g = gcd(h, *y)
                        assert count == {k*g: g*h**(r-1) for k in range(h//g)}
                        assert (len(count) == 1) == all(ell*x % (h*m) == 0 for x in u)
                        cases["character sums"] += 1


def main():
    if not __debug__:
        raise SystemExit("This check needs assertions. Run Python without -O.")
    cases = Counter()
    for check in (check_assignment, check_s4, check_s5,
                  check_lattice, check_extensions):
        check(cases)
    for test, count in cases.items():
        print(f"{test} = {count}")


if __name__ == "__main__":
    main()
