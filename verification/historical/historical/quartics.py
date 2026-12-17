"""Exact coefficient tests for a family of quartic forms and small perturbations."""
from itertools import combinations, permutations, product
from math import comb, gcd, prod


if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")

I = range(4)
pairs = list(combinations(I, 2))
arcs = list(permutations(I, 2))
inds = list(e for e in product(range(3), repeat=4) if sum(e) == 4)
assert len(inds) == 19


def matching(i, j):
    return (i ^ j) - 1


def others(i, j):
    return tuple(t for t in I if t not in (i, j))


def coeffs(f):
    u, v = {}, {}
    for i, j in arcs:
        u[i, j] = 2 * f.get(tuple(1 + (t == i) - (t == j) for t in I), 0)
        v[i, j] = -4 * f.get(tuple(2 * (t in (i, j)) for t in I), 0)
    return -f.get((1, 1, 1, 1), 0), u, v


def add_linear(f, i, j, n=1):
    g = {}
    for t, c in f.items():
        for k, s in ((i, 1), (j, -n)):
            if not s:
                continue
            w = tuple(r + (l == k) for l, r in enumerate(t))
            g[w] = g.get(w, 0) + c*s
    return g


def model(alpha):
    f = {e: 0 for e in inds}
    for i in (1, 2, 3):
        j, k = others(0, i)
        h = {(0, 0, 0, 0): -alpha[i-1]}
        for x, y in ((0, i), (0, i), (j, k), (j, k)):
            h = add_linear(h, x, y)
        for w, n in h.items():
            f[w] += n
    return f


def shift(f, x, q):
    g = {}
    for t, c in f.items():
        if not c:
            continue
        for w in product(*(range(i+1) for i in t)):
            n = c*prod(comb(i, j)*s**(i-j)*q**j for i, j, s in zip(t, w, x))
            g[w] = g.get(w, 0) + n
    return g


def scaled(f, x):
    return {t:c*prod(s**i for s, i in zip(x, t)) for t, c in f.items()}


def recover(f):
    s, u, v = coeffs(f)
    a = [u[0, i]*u[i, 0] for i in (1, 2, 3)]
    b = [v[0, i]*v[others(0, i)] for i in (1, 2, 3)]
    e = {}
    if s:
        w = [s*s+x-y for x, y in zip(a, b)]
        assert sum(w) == 2*s*s and all(t*t == 4*s*s*x for t, x in zip(w, a))
    else:
        assert a == b
        for i, j in product(range(3), repeat=2):
            e[i, j] = a[i] if i == j else (a[3-i-j]-a[i]-a[j])//2
        assert all(sum(e[i, j] for j in range(3)) == 0 for i in range(3))
        assert all(e[i, j]*e[k, l] == e[k, j]*e[i, l] for i, j, k, l in product(range(3), repeat=4))
    cycles = []
    for i, j, k, l in permutations(I):
        r, t = matching(i, j), matching(j, k)
        assert u[i, j]*u[j, i] == a[r] and v[i, j]*v[k, l] == b[r]
        assert u[i, j]*u[j, k]*u[k, l]*u[l, i] == a[r]*a[t]
        tri = u[i, j]*u[j, k]*u[k, i]
        assert tri == u[j, i]*u[k, j]*u[i, k]
        mixed = v[i, j]*u[k, i]*u[l, j]
        assert mixed == v[k, l]*u[i, k]*u[j, l]
        h = matching(k, i)
        if s:
            assert tri*(2*s)**3 == prod(w)
            assert mixed*2*s == (2*s*s-w[r])*a[h]
        else:
            cycles.extend(((tri, (0, 1, 2)), (-mixed, (r, h, h))))
    if not s:
        for x, first in cycles:
            for y, second in cycles:
                assert x*y == prod(e[i, j] for i, j in zip(first, second))


def test_lifts():
    hits = count = 0
    for a in product(range(-2, 3), repeat=3):
        if not any(a):
            continue
        for x in ((1, 1, 1, 1), (1, 5, 7, 11), (7, 1, 7, 5)):
            f = scaled(model(a), x)
            recover(f)
            count += 1
            hits += sum(a) == 0
    return count, hits


def test_perturbations():
    count = 0
    # All shifts X are p-adic units.  Add lower-order terms of prescribed depth.
    for x in ((1, 1, 1, 1), (1, 5, 7, 11), (7, 1, 7, 5)):
        X = tuple(prod(x)//s for s in x)
        for q in (4, 9, 13, 29, 36, 13*29):
            assert gcd(prod(X), q) == 1
            for a in ((1, -2, 1), (0, 0, 3), (1, 2, 3)):
                for j in range(4):
                    f = model(a)
                    h = {(0, 0, 0, 0): q**(4-j)}
                    for idx, (i, l) in enumerate(((0, 1), (0, 1), (2, 3), (2, 3))):
                        h = add_linear(h, i, l, int(idx < j))
                    for t, y in h.items():
                        f[t] += y
                    f = scaled(f, x)
                    cont = gcd(*f.values())
                    f = {t:y//cont for t, y in f.items()}
                    assert gcd(cont, q) in (1, 2, 3, 4, 6, 9, 12, 18, 36)
                    g = shift(f, X, q)
                    det = q**4 // gcd(q**4, *g.values())
                    G = q//gcd(q, det)
                    G2 = G*G
                    s, u, v = coeffs(scaled(f, X))
                    for i, j in arcs:
                        k, l = others(i, j)
                        assert (u[i, j]-u[j, i]) % G == 0
                        assert (v[i, j]-v[k, l]) % G == 0
                        assert (u[i, j]+u[j, i]-u[k, l]-u[l, k]) % G2 == 0
                        assert (v[i, j]+v[k, l]+u[i, j]+u[j, i]-2*s) % G2 == 0
                        assert (u[i, j]*u[j, i]-u[k, l]*u[l, k]) % G2 == 0
                    count += 1
    return count


if __name__ == "__main__":
    nm, nz = test_lifts()
    changes = test_perturbations()
    assert (nm, nz, changes) == (372, 54, 216)
    print("Exact models, models with S=0, shifts", nm, nz, changes)
