"""Finite checks for the uncoloured two-time formulas.

Use exact integer and rational arithmetic.  These tests check small
congruence classes and frame transformations, not equidistribution.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product


PRIME_POWERS = ((2, 4), (3, 3), (5, 1), (7, 1))


def valuation(a, p):
    assert a
    v = 0
    while a % p == 0:
        v += 1
        a //= p
    return v


def check_ordinary_lifts(h, p, k):
    # e_2 gamma^-1 is (-c,a) for determinant one.
    counts = [defaultdict(Counter) for _ in range(k + 1)]
    n = 0
    for a, b, c, d in product(range(h), repeat=4):
        if (a * d - b * c - 1) % h:
            continue
        n += 1
        for nu in range(k + 1):
            reduced = tuple(x % (p**nu) for x in (a, b, c, d))
            counts[nu][reduced][(-c % h, a)] += 1
    for nu, layer in enumerate(counts):
        for frame, lifts in layer.items():
            assert len(set(lifts.values())) == 1
            if nu == 0:
                assert len(lifts) == h**2 - (h // p)**2
            else:
                assert len(lifts) == (h // p**nu)**2
            for c, a in lifts:
                assert c % p or a % p
                assert (c + frame[2]) % (p**nu) == 0
                assert (a - frame[0]) % (p**nu) == 0
    return n


def check_characters(h, p, k, m):
    # A histogram constant within each residue class modulo h/p gives
    # an exactly zero sum against a primitive h-th root of unity.
    n = 0
    for nu in range(k):
        groups = defaultdict(list)
        for row in product(range(h), repeat=m):
            if any(x % p for x in row):
                groups[tuple(x % (p**nu) for x in row)].append(row)
        for rows in groups.values():
            for beta in product(range(h), repeat=m):
                if not any(beta):
                    continue
                v = min(valuation(x, p) for x in beta if x)
                for j in range(1, h):
                    w = valuation(j, p)
                    if k > v + w + max(1, nu):
                        add_zero = False
                    elif k == 1 and v == w == nu == 0:
                        add_zero = True
                    else:
                        continue
                    counts = [0] * h
                    for row in rows:
                        dot = sum(x * y for x, y in zip(row, beta))
                        counts[j * dot % h] += 1
                    if add_zero:
                        counts[0] += 1
                    assert counts == counts[h // p:] + counts[:h // p]
                    n += 1
    return n


def multiply(x, y):
    return tuple(tuple(sum(a * b for a, b in zip(r, c))
                       for c in zip(*y)) for r in x)


def inverse(x):
    (a, b), (c, d) = x
    assert a * d - b * c == 1
    return ((d, -b), (-c, a))


def upper(z):
    return ((1, z), (0, 1))


def check_torus(h):
    n = 0
    N = 11
    t = Q(-7, 17)
    scale = ((Q(1, N), 0), (0, N))
    for b, j, multiple, M, x in product(
            (1, 2, 3, 4, 6, 12), (-2, 1, 2, h), (-3, 1),
            (0, 1, h, -2), (0, 1, 2)):
        delta = multiply(upper(1 - x), ((1, 0), (x, 1)))
        D = multiple * h
        shift = Q(b * j, h)
        delta1 = multiply(delta, upper(-shift * D))
        for r, s in zip(delta, delta1):
            assert all((a - z) % b == 0 for a, z in zip(r, s))
        base = multiply(upper(t * D), scale)
        base1 = multiply(upper((t + shift) * D), scale)
        g = multiply(delta, base)
        assert g == multiply(delta1, base1)
        K = ((-b, 2*b),)
        B = multiply(K, base)[0]
        B1 = multiply(K, base1)[0]
        diff = ((B1[0] - B[0], B1[1] - B[1] + N * M * shift),)
        torus = multiply(diff, inverse(g))[0]
        r = inverse(delta)[1]
        for z, y in zip(torus, r):
            assert (Q(z, b) - Q(j * M * y, h)).denominator == 1
        n += 1
    return n


def main():
    ordinary = characters = torus = periods = 0
    for p, k_max in PRIME_POWERS:
        for k in range(1, k_max + 1):
            h = p**k
            ordinary += check_ordinary_lifts(h, p, k)
            if h <= 9:
                characters += check_characters(h, p, k, 2)
            if h <= 4:
                characters += check_characters(h, p, k, 3)
            torus += check_torus(h)
            for b in range(1, 17):
                nu = valuation(b, p)
                H = h * p**nu
                shifts = Counter(Q(b * j, H) % 1 for j in range(H))
                assert shifts == {Q(a, h): p**nu for a in range(h)}
                periods += 1
    print(f"PASS {ordinary} ordinary frames, {characters} character sums,"
          f" {torus} torus comparisons, {periods} period identities")


if __name__ == "__main__":
    main()
