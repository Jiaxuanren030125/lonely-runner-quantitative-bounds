"""Composite-modulus examples from the historical one-axis argument.

Check reconstruction of an actual row, then two finite product counts.
The large-N estimates and all external hypotheses are outside the test.
"""
from collections import Counter, defaultdict
from itertools import product
from math import gcd


MODULI = (2, 3, 4, 6, 12, 18, 20, 24, 27, 32, 36, 45, 60)
MOMENT_MODULI = (8, 9, 12, 16, 18, 25, 35, 49, 60, 72, 101, 128, 143, 169)


def reconstruct():
    coeffs = tuple(p for p in range(-10, 11) if p)
    generators = overlapping = repeated = cases = multiple = 0
    for D in MODULI:
        labels = defaultdict(dict)
        reconstruction = defaultdict(list)
        for x, y in product(range(1, 29), repeat=2):
            if x == y:
                continue
            M = D//gcd(D, x, y)
            X, Y = M*x//D, M*y//D
            h = gcd(X, Y)
            A, B = X//h, Y//h
            dx, dy = D//gcd(D, x), D//gcd(D, y)
            d = gcd(dx, dy)
            f, g = dx//d, dy//d
            ux, uy = x//gcd(x, D), y//gcd(y, D)
            assert M == d*f*g and (X, Y) == (g*ux, f*uy)
            # Lattice basis (fd,0), (fc,g). Compare the two primitive tests.
            c = -uy*pow(ux, -1, d) % d
            for p, q in product(coeffs, repeat=2):
                w, rem = divmod(p*x+q*y, D)
                if rem or w <= h:
                    continue
                assert p % f == q % g == w % h == 0
                j = q//g
                i, rem = divmod(p//f-c*j, d)
                assert rem == 0 and gcd(i, j) == gcd(p, q, w)
                if gcd(i, j) != 1:
                    continue
                m = w//h
                # Solve both congruences directly, without a chosen complement.
                R, = [r for r in range(m) if (A+q*r) % m == (B-p*r) % m == 0]
                assert gcd(R, m) == 1
                b = gcd(q, m)
                assert b == gcd(A, m) and gcd(q//b, m//b) == 1
                assert (A//b+q//b*R) % (m//b) == 0
                generators += 1
                overlapping += gcd(b, m//b) > 1
                labels[dx, dy, h, w, b][x] = A
                P, Q = (1 << (abs(z).bit_length()-1) for z in (p, q))
                if P*g <= Q*f and 4*Q <= m:
                    key = (dx, dy, h, w, P, Q, x, R)
                    reconstruction[key].append((p//f, q, y, ux, g))
        for (_, _, h, w, b), values in labels.items():
            m = w//h
            # Preserve the actual x labels in each residue, including collisions.
            before, after = defaultdict(set), defaultdict(set)
            for x, A in values.items():
                before[A % m].add(x)
                after[(A//b) % (m//b)].add(x)
            assert all(before[z] == after[z//b] for z in before)
            repeated += sum(len(xs) > 1 for xs in after.values())
        for group in reconstruction.values():
            initial, q, _, ux, g = group[0]
            z = gcd(q//g, ux)
            step = abs(q//g)//z
            assert all(s == q and (p-initial) % step == 0 for p, s, *_ in group)
            assert len({p for p, *_ in group}) == len(group) <= 1+4*z
            cases += 1
            multiple += len(group) > 1
    # Doubling a generator can destroy solvability. For x=1, y=2, D=3
    # and p=q=w=2, the lattice coordinates have gcd 2 and m=2.
    assert not any((1+2*r) % 2 == 0 for r in range(2))
    result = generators, overlapping, repeated, cases, multiple
    assert result == (187304, 12161, 3436, 54400, 2076)
    return result


def energies():
    tests = 0
    for m, limit in product(MOMENT_MODULI, (1, 2, 4, 7, 11, 16)):
        units = tuple(r for r in range(m) if gcd(r, m) == 1)
        factors = tuple(a for a in range(-limit, limit+1) if gcd(a, m) == 1)
        counts = Counter({1: 1})
        for _ in range(4):
            new = Counter()
            for x, weight in counts.items():
                for a in factors:
                    new[x*a % m] += weight
            counts = new
        assert sum(counts.values()) == len(factors)**4
        moment = sum(v*v for v in counts.values())
        for rows in (units, units[::3], units[:5], (1,)):
            images = Counter(a*r % m for a in factors for r in rows)
            energy = sum(v*v for v in images.values())
            assert energy**4 <= moment*len(rows)**5
            primitive = 0
            rowset = set(rows)
            for a, b in product(factors, repeat=2):
                if gcd(a, b) > 1:
                    continue
                maximum = limit//max(abs(a), abs(b))
                copies = sum(gcd(n, m) == 1 for n in range(1, maximum+1))
                slope = a*pow(b, -1, m) % m
                primitive += copies*sum(slope*r % m in rowset for r in rows)
            assert primitive == energy
            tests += 1
    assert tests == 336
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    print("PASS axis | generators, overlapping factors, repeated classes, groups, nonunique",
          *reconstruct())
    print("PASS unit group | energy identities", energies())
