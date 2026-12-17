"""Small exact checks of the coordinate identities, with no asymptotic claim."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
from random import Random

rng = Random(1491722)


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def diagonal(values):
    return [[values[i] * (i == j) for j in range(len(values))]
            for i in range(len(values))]


def mul(a, *args):
    for b in args:
        a = [[sum(x * y for x, y in zip(v, w, strict=True))
              for w in zip(*b, strict=True)] for v in a]
    return a


def sample_basis(s, m):
    n = s + m
    g, gi = identity(n), identity(n)
    for _ in range(3*n):
        i = rng.randrange(n)
        j = rng.choice([k for k in range(s, n) if k != i])
        b = rng.choice([-2, -1, 1, 2])
        g[i] = [x + b*y for x, y in zip(g[i], g[j])]
        for a in gi:
            a[j] -= b*a[i]
    assert mul(g, gi) == identity(n)
    return g, gi


def shear(w, t):
    u = identity(len(w)+1)
    for i, x in enumerate(w):
        u[i][-1] = x*t
    return u


def mod_column(g, p):
    return [int(a[-1]) % p for a in g]


def frame_trials():
    count, kernels = 0, 0
    for s, d, p in product(range(3), (1, 2, 3), (2, 3, 5)):
        m = d + 1
        n = s + m
        h = diagonal([1]*(n-1) + [p])
        hi = diagonal([1]*(n-1) + [Q(1, p)])
        lengths = [2, 3, 7][:d]
        scale = diagonal([1]*s + [Q(1, v) for v in lengths] + [prod(lengths)])
        for _ in range(3):
            g, gi = sample_basis(s, m)
            gp, _ = sample_basis(s, m)
            w = [p*rng.randint(-5, 5) if not count % 3 else rng.randint(-7, 7)
                 for i in range(n-1)]
            t = Q(rng.randint(-17, 17), 31)
            old = mul(g, shear(w, t), scale)
            # Section 17, the basis at multiplied time.
            k = mul(gp, diagonal([p]*(n-1)+[1]), gi)
            k_over_p = [[Q(x, p) for x in row] for row in k]
            assert mul(k_over_p, old, h) == mul(gp, shear(w, p*t), scale)
            assert mul(k_over_p, g, h) == gp
            # Sections 18 and 21, including the sign on the carry in the last column.
            for a in range(p):
                b = 7
                c = mul(gp, h, shear(w, b*a), gi)
                assert mul(c, old, hi) == mul(gp, shear(w, (t+b*a)/p), scale)
                assert mul(c, g, shear(w, -b*a), hi) == gp
                if not a:
                    assert not any(mod_column(mul(c, g), p))
                    valid = [v for v in product(range(p), repeat=n) if any(v[s:])]
                    hits = sum(not any(mod_column(mul(c, [[x] for x in v]), p))
                               for v in valid)
                    assert Q(hits, len(valid)) == Q(p-1, p**s * (p**m-1))
                    kernels += 1
                count += 1
    print(f"basis identities {count}, finite-field kernel counts {kernels}")


def denominators():
    branches, divisibilities, strict = 0, 0, 0
    for d, pp, qq in product(range(1, 42), range(4), range(3)):
        if gcd(d, 6) > 1:
            continue
        delta = 2**pp * 3**qq
        for h in range(d):
            if gcd(h, d) != 1:
                continue
            h0 = delta * 6**2 * (pow(delta * 6**2, -1, d)*h % d)
            image = set()
            for j in range(delta):
                t = Q(h0+j*d, d*delta) % 1
                assert t.denominator == d*delta // gcd(j, delta)
                assert (t*delta) % 1 == Q(h, d)
                image.add(t)
                branches += 1
            assert len(image) == delta
    # The numerator multiplier can delete a retained centre. It can never add one.
    for X, p in product(([4, 6, 9, 12, 18, 27, 36], [1, 5, 10, 14, 25]), (2, 3, 5, 7)):
        for x in X:
            for j in range(x):
                a = all(y*j % x for y in X if y < x)
                ap = all(y*p*j % x for y in X if y < x)
                assert ap <= a
                strict += int(ap < a)
                divisibilities += 1
    assert strict
    print(f"prime-power branches {branches}, centre selections {divisibilities}, strict losses {strict}")


def signs():
    count = 0
    for u, v in product((Q(i, 5) for i in range(-5, 6)), repeat=2):
        law = {(s, t): (1+(s*u+t*v)/2)/4 for s, t in product((-1, 1), repeat=2)}
        assert min(law.values()) >= 0 and sum(law.values()) == 1
        assert sum(s*w for (s, t), w in law.items()) == u/2
        assert sum(t*w for (s, t), w in law.items()) == v/2
        assert sum(s*t*w for (s, t), w in law.items()) == 0
        count += 1
    print(f"opposite-sign laws {count}")


if __name__ == "__main__":
    frame_trials()
    denominators()
    signs()
