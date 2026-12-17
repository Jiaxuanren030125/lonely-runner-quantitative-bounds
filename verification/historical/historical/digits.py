"""First digits on actual hit triples and simultaneous modular comparisons."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def digit(u, p):
    return ((u - u**p) // p) % p


def basis(N, v, h):
    # h[2] is the omitted coefficient, and v[0] >= v[1].
    H = abs(h[2])
    g = gcd(H, h[0])
    a = (H // g, 0)
    b = ((-h[1] * pow(h[0] // g, -1, H // g)) % (H // g), g)
    assert det(a, b) == H
    assert all(dot(h[:2], r) % H == 0 for r in (a, b))

    def image(r):
        return 2 * r[0], N * det(v[:2], r)

    for _ in range(200):
        u, w = image(a), image(b)
        uu = dot(u, u)
        if uu > dot(w, w):
            a, b = b, a
            continue
        uw = dot(u, w)
        if 2 * abs(uw) <= uu:
            assert abs(det(a, b)) == H
            return a, b, uu, abs(det(u, w))
        q = (2 * uw + uu) // (2 * uu)
        b = (b[0] - q * a[0], b[1] - q * a[1])
    raise AssertionError("Gauss reduction")


def nearest_hits(N, v, h):
    # Every solution is within 1/(NV) of the center of the fastest row.
    V = max(v)
    for center in range(V + 1):
        m = tuple((2 * center * x + V) // (2 * V) for x in v)
        if dot(h, m) != 0:
            continue
        if any(v[i] * m[j] == v[j] * m[i] for i, j in ((0, 1), (0, 2), (1, 2))):
            continue
        lo = max(Fraction(0), *(Fraction(N * y - 1, N * x) for x, y in zip(v, m)))
        hi = min(Fraction(1), *(Fraction(N * y + 1, N * x) for x, y in zip(v, m)))
        if lo <= hi and lo < 1:
            yield m


def local(p, h, a, b, stats):
    H = abs(h[2])
    assert H % p and det(a, b) % p
    log_values = {
        x: sum(pow(x, r, p) * pow(r, -1, p) for r in range(1, p)) % p
        for x in range(p)
    }
    point_to_B = {}
    sparse = Counter()
    for s in range(p):
        seen = set()
        for r in range(p):
            x = r * a[0] + s * b[0]
            y = r * a[1] + s * b[1]
            m = (x, y, -(h[0] * x + h[1] * y) // h[2])
            assert dot(h, m) == 0
            key = (x % p, y % p)
            assert key not in point_to_B
            B = dot(h, tuple(digit(t, p) for t in m)) % p
            point_to_B[key] = B
            W = -h[2] * m[2] % p
            if W:
                ratio = h[0] * x * pow(W, -1, p) % p
                if s:
                    assert ratio not in seen
                    seen.add(ratio)
                left = W * log_values[ratio]
            else:
                left = 0
            assert (left - B - dot(m, tuple(digit(t, p) for t in h))) % p == 0
            # Coefficients in the ray variable for three monic test polynomials.
            for i, poly in enumerate(((0, B - x + y, 0), (1, B + y, x * y),
                                      (0, -x, B**2 - x**2 - y**2))):
                if sum(poly) % p == 0 and any(c % p for c in poly):
                    sparse[i] += 1
            stats["local points"] += 1
        if s:
            assert len(seen) >= p - 1
            stats["nonzero slices"] += 1
    for ct in sparse.values():
        assert ct <= 2 * (p + 1) + 1
    for (x, y), B in point_to_B.items():
        for j in range(p):
            assert point_to_B[(x * j % p, y * j % p)] == j * B % p
    return point_to_B


def local_tests():
    stats = Counter()
    for N, u, v0, (a0, b0, c0) in product((7, 13, 19), (701, 1301), (211, 307),
                                          ((1, 1, 1), (1, 2, 3), (2, 3, 5), (2, 4, 5))):
        while (a0 * u + b0 * v0) % c0:
            u += 1
        v = (u, v0, (a0 * u + b0 * v0) // c0)
        h = (a0, b0, -c0)
        assert len(set(v)) == 3 and dot(h, v) == 0 and gcd(*h) == 1
        V, H = max(v), max(map(abs, h))
        A = Fraction(V, N * H)
        a, b, norm, area = basis(N, v, h)
        data = {p: local(p, h, a, b, stats) for p in (3, 5, 7, 11, 13)
                if (a0 * b0 * c0) % p}
        for m in nearest_hits(N, v, h):
            stats["physical m"] += 1
            lam = gcd(*m)
            z = [x // lam for x in m]
            assert abs(z[0]) * lam <= V
            assert N * abs(det(v, z)) * lam <= 2 * V
            r = det(m, b) // det(a, b)
            s = det(a, m) // det(a, b)
            assert tuple(r * ai + s * bi for ai, bi in zip(a, b)) == m[:2]
            assert r**2 * norm <= (8 * V)**2
            assert s**2 * area**2 <= (4 * V)**2 * norm
            if lam**2 > 25 * A:
                assert s == 0
                stats["long multiples"] += 1
            if s:
                stats["off line"] += 1
            for p, vals in data.items():
                B = dot(h, tuple(digit(t, p) for t in m)) % p
                assert vals[(m[0] % p, m[1] % p)] == B
                assert lam * vals[(z[0] % p, z[1] % p)] % p == B
                stats["physical m and p"] += 1
        stats["triples"] += 1
    assert stats == {"local points": 17088, "nonzero slices": 1488,
                     "physical m": 4716, "off line": 4121, "physical m and p": 21066,
                     "triples": 48, "long multiples": 8}
    print("Speed triples, local points, nonzero slices", stats["triples"],
          stats["local points"], stats["nonzero slices"])
    print("Actual labels, off-line labels, long multiples, label-prime pairs",
          stats["physical m"], stats["off line"], stats["long multiples"],
          stats["physical m and p"])


def factors(lo):
    return [p for p in range(lo + 1, 2 * lo + 1) if all(p % d for d in range(2, p))]


def frame(lo):
    ps = factors(lo)
    P = prod(ps)
    D = lcm(*(p - 1 for p in ps))
    E = P * pow(P, -1, D)
    assert 1 < E <= P * P
    for p in ps:
        assert (E - p) % (p * (p - 1)) == 0
        for x in range(-2 * p, 2 * p + 1):
            assert pow(x, E, p * p) == pow(x, p, p * p)
    return ps, P, E


def val(x, p):
    if not x:
        raise AssertionError("A tested determinant was zero")
    a = 0
    while x % p == 0:
        a += 1
        x //= p
    return a


def main():
    counts = [0] * 5
    for lo in (17, 29, 47):
        ps, P, E = frame(lo)
        for N, a, b in product((7, 13), (307, 1009), (149, 211)):
            v = (a, b, a + b)
            h = (1, 1, -1)
            assert P > max(v)
            for m in nearest_hits(N, v, h):
                counts[0] += 1
                cross = [v[i - 2] * m[i - 1] - v[i - 1] * m[i - 2] for i in range(3)]
                G = gcd(*cross)
                R = [[pow(u, E, P**2) for u in row] for row in (v, m)]
                J = [[(x - y) // P for x, y in zip(r, row)] for r, row in zip(R, (v, m))]
                assert all(0 <= x < P for row in J for x in row)
                for p in ps:
                    counts[1] += 1
                    for u, r, j in zip(v + m, R[0] + R[1], J[0] + J[1]):
                        assert r == u + P * j
                        assert (j * (P // p) + digit(u, p)) % p == 0
                    if prod(v) % p == 0:
                        continue
                    B = dot(h, tuple(digit(x, p) for x in m))
                    C = dot(h, tuple(digit(x, p) for x in v))
                    failed = any((B * v[i] - C * m[i]) % p == 0 for i in range(3))
                    failures = (B % p == 0, (B + dot(m, tuple(digit(t, p) for t in h))) % p == 0, failed)
                    vals = (dot(h, R[1]), sum(pow(x * y, E, P**2) for x, y in zip(h, m)),
                            *(v[i] * dot(h, R[1]) - m[i] * dot(h, R[0]) for i in range(3)))
                    assert all(t % p == 0 for t in vals)
                    assert any(failures) == any(t % (p * p) == 0 for t in vals)
                    counts[2] += 1
                    if any(failures):
                        continue
                    assert val(dot(cross, J[1]), p) == val(G, p)
                    assert val(dot(cross, R[1]), p) == val(G, p) + 1
                    for i in range(3):
                        f = tuple(v[i] * x - m[i] * y for x, y in zip(J[1], J[0]))
                        assert val(dot(cross, f), p) == val(G, p)
                    counts[3] += 1
                    counts[4] += 5
    assert counts == [4404, 27892, 26932, 20970, 104850]
    print("Window labels, prime pairs, usable pairs, all five simple, determinants", *counts)


if __name__ == "__main__":
    local_tests()
    main()
