"""Exact finite checks for Auxiliary tools for the Lonely Runner Conjecture.

Run python -B check_tools.py, Python 3.10+, standard library only.
All domains appear in the loops. These tests do not verify any asymptotic
estimate, conditional input or result of another paper.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm, prod


def nearest(x):
    return (x + Q(1, 2)) // 1


def primes(a):
    a = abs(a)
    assert a > 0
    k = 2
    while k * k <= a:
        if a % k == 0:
            yield k
            while a % k == 0:
                a //= k
        k += 1
    if a > 1:
        yield a


def val(a, p):
    assert a != 0
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


def radicals():
    cases = 0
    for m in range(1, 513):
        for pattern in product((0, 1), repeat=3):
            S = {p for p, b in zip((2, 3, 5), pattern) if b}
            factors = set(primes(m)) - S
            r = prod(factors)
            B = prod(p for p in factors if val(m, p) == 1)
            C = prod(p for p in factors if val(m, p) == 2)
            assert r**2 <= m * B
            assert r**3 <= m * B**2 * C
            assert Q(m, r**3).denominator == B**2 * C
            cases += 1
    assert 2 / Q("2.856") == Q(250, 357)
    assert 3 - Q("2.856") - 3 * Q(1, 40) == Q(69, 1000)
    return cases


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def image_size(A, moduli, d):
    # dZ^2 lies in the row lattice. Every dual representative is z/d
    # modulo Z^2. Include both integer generators separately.
    vectors = [(d, 0), (0, d)]
    vectors += [z for z in product(range(d), repeat=2)
                if all(dot(a, z) % d == 0 for a in A)]
    image = {(0,) * len(A)}
    for z in vectors:
        g = tuple((dot(a, z) // d) % m for a, m in zip(A, moduli))
        period = lcm(*(m // gcd(x, m) for x, m in zip(g, moduli)))
        image = {tuple((c + n * x) % m for c, x, m in zip(old, g, moduli))
                 for old in image for n in range(period)}
    return len(image)


def exterior():
    rows = [(1, 0), (0, 1), (1, 1), (-1, 1), (2, 0), (0, 2),
            (-2, 1), (1, -2), (2, 2), (2, -1)]
    cases = differs = 0
    for A in combinations(rows, 3):
        bases = {(i, j): abs(det(A[i], A[j])) for i, j in combinations(range(3), 2)
                 if det(A[i], A[j])}
        if not bases:
            continue
        d = gcd(*bases.values())
        for x in [(1, 1), (1, 2), (2, 3), (3, 2), (3, 1)]:
            moduli = [abs(dot(a, x)) for a in A]
            if not all(moduli):
                continue
            ratio = [Q(v, d * moduli[i] * moduli[j]) for (i, j), v in bases.items()]
            common = lcm(*(r.denominator for r in ratio))
            nums = [int(r * common) for r in ratio]
            height = max(nums) // gcd(*nums)
            actual = image_size(A, moduli, d)
            assert actual * max(ratio) == height
            local = 1
            for p in primes(prod(moduli)):
                exponent = max(val(moduli[i], p) + val(moduli[j], p)
                               - val(v // d, p) for (i, j), v in bases.items())
                assert exponent >= 0
                local *= p**exponent
            assert actual == local
            differs += int(actual != image_size(A, moduli, 1))
            cases += 1
    assert differs > 0
    return cases, differs


def trees():
    cases = 0
    for n in (2, 3, 4):
        for speeds in combinations(range(1, 9), n):
            if gcd(*speeds) != 1:
                continue
            points = (0,) + speeds
            products = []
            for edges in combinations(combinations(points, 2), n):
                reached = {0}
                for _ in range(n):
                    for a, b in edges:
                        if a in reached or b in reached:
                            reached.update((a, b))
                if len(reached) == len(points):
                    products.append(prod(b - a for a, b in edges))
            assert min(products) == prod(b - a for a, b in zip(points, speeds))
            local = 1
            for p in (2, 3, 5, 7):
                q = p
                while q <= max(points):
                    local *= p ** (len(points) - len({x % q for x in points}))
                    q *= p
            assert local == lcm(*products)
            cases += 1
    return cases


def determinants():
    count = 0
    for q, d in product(range(3, 30, 2), repeat=2):
        if gcd(q, d) != 1:
            continue
        a, b = (2, 1, 1), (2 + q * d, 1 + q * d, 1)
        assert all(x[0] == x[1] + x[2] and gcd(prod(x), q * d) == 1
                   and (x[0] - 2 * x[1]) % d == 0 for x in (a, b))
        minors = [a[i] * b[j] - a[j] * b[i] for i, j in combinations(range(3), 2)]
        assert gcd(*minors) == q * d
        count += 1
    for q in range(2, 100):
        # F=(X1-X3)^2-q^2 X2 X3 at (1+q,1,1).
        derivatives = (2 * q, -(q**2), -2 * q - q**2)
        coefficients = [q * z for z in derivatives] + [q**2, -2 * q**2, q**2, -(q**4)]
        assert gcd(*coefficients) == q**2
        assert all(z % q == 0 for z in derivatives)
    assert 3 * Q(2, 3) - 2 == 0
    assert (3 * Q(4, 11) - 2).numerator % 5 == 0 and Q(3, 11).denominator > 1
    return count, 98

def cuts(N, v, r=Q(1)):
    return {(m + sign * r / N) / v % 1 for m in range(v) for sign in (-1, 1)}


def pieces(boundaries):
    pts = sorted({Q(0), Q(1)} | boundaries)
    for a, b in zip(pts, pts[1:]):
        yield (a + b) / 2, b - a


def hit(v, t, N, r=Q(1)):
    return abs(v * t - nearest(v * t)) * N <= r


def overlap():
    cases = 0
    for N in range(3, 13):
        for v, w in combinations(range(1, 10), 2):
            g = gcd(v, w)
            for r1, r2 in [(Q(1), Q(1)), (Q(2, 3), Q(3, 4))]:
                rho, eta = r1 / (N * v), r2 / (N * w)
                hits = defaultdict(Q)
                for t, length in pieces(cuts(N, v, r1) | cuts(N, w, r2)):
                    if hit(v, t, N, r1) and hit(w, t, N, r2):
                        k = (w * nearest(v * t) - v * nearest(w * t)) // g
                        hits[k] += length
                assert hits[0] == g * 2 * min(rho, eta)
                for D in range(1, 6):
                    direct = sum(mass for k, mass in hits.items() if k and k % D == 0)
                    upper = 4 * v * w * rho * eta / D
                    assert 0 <= upper - direct <= 4 * g * min(rho, eta)
                    grid = 0
                    for k in range(D, (v + w) // (N * g) + 1, D):
                        z = Q(k * g, v * w)
                        grid += 2 * g * max(0, min(rho, z + eta) - max(-rho, z - eta))
                    assert direct == grid
                    cases += 1
    return cases


def exposed(C, N, x, m):
    for v in C:
        s = v * (N * m + 1) % (N * x)
        if 2 * s >= N * x:
            s -= N * x
        if -x <= s < x or (s == x and v < x):
            return False
    return True


def kernel(u, r, M):
    return ((u > 0) - (u < 0)) * (min(abs(u), r) - r * min(abs(u), M) / M)


def endpoints():
    M = Q(2)
    cases = marks = 0
    signs = Counter()
    for N in range(5, 12):
        for size in (1, 2):
            for C in combinations(range(1, 6), size):
                boundaries = set().union(*(cuts(N, x) for x in C))
                ends = [((m + Q(1, N)) / x, x, m) for x in C for m in range(x)]
                for t, x, m in ends:
                    right = min(b for b in boundaries | {Q(1)} if b > t)
                    gap = not any(hit(v, (t + right) / 2, N) for v in C)
                    min_speed = min(v for b, v, _ in ends if b == t)
                    assert exposed(C, N, x, m) == (gap and min_speed == x)
                    marks += 1
                for y in set(range(1, 7)) - set(C):
                    for r, kind in [(Q(1), 0), (Q(3, 4), 1), (Q(2, 3), 2)]:
                        def weight(n):
                            if kind == 0:
                                return Q(1)
                            if kind == 1:
                                return Q(1, 1 + gcd(y, n))
                            return Q(int(n % y != 0))

                        left = right = 0
                        partition = boundaries | cuts(N, y, r) | cuts(N, y, M)
                        for t, length in pieces(partition):
                            if not any(hit(v, t, N) for v in C):
                                value = hit(y, t, N, r) - (r / M) * hit(y, t, N, M)
                                left += length * value * weight(nearest(y * t))
                        for t, x, m in ends:
                            if exposed(C, N, x, m):
                                n = nearest(y * t)
                                right -= Q(2, N * y) * weight(n) * kernel(N * (y * t - n), r, M)
                        assert left == right
                        signs[(right > 0) - (right < 0)] += 1
                        cases += 1
    assert min(signs[s] for s in (-1, 0, 1)) > 0
    assert not exposed((1, 3), 4, 1, 0)
    assert exposed((1, 5), 4, 1, 0) and not exposed((1, 5), 4, 5, 1)
    return cases, marks, tuple(signs[s] for s in (-1, 0, 1))


def hits():
    cases = layers = 0
    for N in range(3, 9):
        for V in combinations(range(1, 10), 3):
            by_h = defaultdict(Q)
            for t, length in pieces(set().union(*(cuts(N, v) for v in V))):
                if not all(hit(v, t, N) for v in V):
                    continue
                m = [nearest(v * t) for v in V]
                if len({Q(x, v) % 1 for x, v in zip(m, V)}) < 3:
                    continue
                cross = [V[j] * m[k] - V[k] * m[j] for j, k in [(1, 2), (2, 0), (0, 1)]]
                h = tuple(a // gcd(*cross) for a in cross)
                if h[0] < 0:
                    h = tuple(-a for a in h)
                by_h[h] += length
                g = gcd(*V)
                for i in range(3):
                    d = gcd(V[(i + 1) % 3], V[(i + 2) % 3]) // g
                    assert h[i] % d == 0 and cross[i] % (h[i] * g) == 0
                layers += 1
            for h, mass in by_h.items():
                assert N**2 * mass * max(map(abs, h)) <= 8
            cases += 1
    v = (10, 12, 21)
    m = tuple(nearest(Q(x, 11)) for x in v)
    for h, layer in [((3, 1, -2), 0), ((9, -4, -2), 1)]:
        assert sum(a * x for a, x in zip(h, v)) == 0
        assert sum(a * x for a, x in zip(h, m)) == layer
    return cases, layers


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all assertions are active.")
    for test in (radicals, exterior, trees, determinants, overlap, endpoints, hits):
        result = test()
        print(test.__name__, "PASS", result)
