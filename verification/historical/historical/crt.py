"""Prime residue construction and four independent common-time sweeps."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod, isqrt


if not __debug__:
    raise RuntimeError("Verification needs assertions. Omit -O and -OO.")


def isprime(x):
    return x > 1 and all(x % j for j in range(2, isqrt(x) + 1))


def crt(pairs):
    residue, modulus = 0, 1
    for x, d in pairs:
        assert gcd(modulus, d) == 1
        residue += ((x - residue) * pow(modulus, -1, d) % d) * modulus
        modulus *= d
    assert 0 <= residue < modulus
    return residue, modulus


def construction(N, size):
    primes = [p for p in range(N // 2 + 1, N + 1) if isprime(p)]
    primes = primes[:3 * size]
    assert len(primes) == 3 * size
    p1, p2, p3 = [primes[j * size:(j + 1) * size] for j in range(3)]
    period = prod(primes)
    residue, modulus = crt([(1, N)] + [(0, p) for p in p1] +
                           [(-1, p) for p in p2] + [(-pow(2, -1, p), p) for p in p3])
    assert modulus == N * period
    a = residue + 100 * modulus
    velocities = list(range(1, N - 3 * size)) + [a // p for p in p1] + [
        (a + 1) // p for p in p2] + [(2 * a + 1) // p for p in p3]
    assert len(set(velocities)) == N - 1 and gcd(*velocities) == 1
    assert all(v % N != 0 for v in velocities)
    # At t=1/N the minimum distance is exactly 1/N.
    assert min(min(v % N, (-v) % N) for v in velocities) == 1
    seen = set()
    for p, q, r in product(p1, p2, p3):
        chosen = {p, q, r}
        k0, howlong = crt([(0 if s in chosen else 1, s) for s in primes])
        assert howlong == period
        k = k0 + ((a - 16 * k0 + 16 * period - 1) // (16 * period)) * period
        assert a <= 16 * k <= 2 * a
        assert k not in seen
        seen.add(k)
        assert set(s for s in primes if k % s == 0) == chosen
        v = [a // p, (a + 1) // q, (2 * a + 1) // r]
        h = [p, q, -r]
        m = [k // p, k // q, 2 * k // r]
        assert gcd(*h) == 1
        assert sum(x * y for x, y in zip(v, h)) == 0
        terms = [x * y for x, y in zip(m, h)]
        assert terms == [k, k, -2 * k]
        assert [w // gcd(*terms) for w in terms] == [1, 1, -2]
        assert all(gcd(u, w) == 1 for u, w in combinations(v, 2))
        assert len(set(F(x, y) for x, y in zip(m, v))) == 3
        for theta in [F(0), F(1, 100)]:
            t = (k + theta) / a
            assert all(abs(t * u - x) < F(1, N) for u, x in zip(v, m))
        density = F(prod(s - 1 for s in primes if s not in chosen), period)
        assert density == F(1, p * q * r) * prod(
            F(s - 1, s) for s in primes if s not in chosen)
    print(f"CRT N={N} primes/group={size} tested triples={len(seen)} table height bits={max(velocities).bit_length()}")
    return len(seen)


def prime_product(j, avoid, first_only):
    ans = 1
    j = abs(j)
    assert j != 0
    p = 2
    while p * p <= j:
        k = 0
        while j % p == 0:
            k += 1
            j //= p
        if k and avoid % p and (k == 1 or not first_only):
            ans *= p
        p += 1
    if j > 1 and avoid % j:
        ans *= j
    return ans


def selected_subtable(rows, m):
    g = gcd(*rows)
    js, marks = [], []
    raw = []
    for u, v in combinations(rows, 2):
        cross = u * m[v] - v * m[u]
        assert cross != 0 and cross % gcd(u, v) == 0
        js.append(abs(cross) // gcd(u, v))
        raw.append(abs(cross) // g)
        marks.append((u + 1) * (v + 1))
    t = gcd(*js)
    assert gcd(*raw) == t
    for restricted in (False, True):
        mm = marks if restricted else [1] * len(js)
        e = lcm(*(j // prime_product(j, y, False) for j, y in zip(js, mm)))
        chosen = prod(mm) * prod(j // t for j in js)
        assert e % (t // prime_product(t, chosen, False)) == 0
        assert e**2 % (t // prime_product(t, chosen, True)) == 0
    if len(rows) == 3 and all(m[u] for u in rows):
        x = [m[u] // gcd(*(m[j] for j in rows)) for u in rows]
        h = [(rows[j] * m[rows[k]] - rows[k] * m[rows[j]]) // (g * t)
             for j, k in [(1, 2), (2, 0), (0, 1)]]
        assert gcd(*h) == 1 and sum(y * z for y, z in zip(h, x)) == 0
        f = [gcd(x[(i+1) % 3], x[(i+2) % 3]) for i in range(3)]
        div = gcd(*(y * z for y, z in zip(h, x)))
        for i in range(3):
            scale = f[(i + 1) % 3] * f[(i + 2) % 3]
            assert x[i] % scale == 0 and h[i] % f[i] == 0
            e0 = gcd(x[i] // scale, h[i])
            assert h[i] % (e0 * f[i]) == 0
            p_i = prime_product(h[i] * x[i] // div, 1, True)
            assert p_i * scale * e0 % prime_product(x[i], rows[i], True) == 0


def check_times(N, velocities):
    cuts = {F(0), F(1)}
    for u in velocities:
        for k in range(u + 1):
            for sign in (-1, 1):
                a = F(N * k + sign, N * u)
                if 0 < a < 1:
                    cuts.add(a)
    cuts = sorted(cuts)
    aggregate = [F(0) for _ in range(N + 1)]
    first, second = F(0), F(0)
    inverse_count, subtable_count = 0, 0
    for lower, upper in zip(cuts, cuts[1:]):
        s = (lower + upper) / 2
        m = {u: int(u * s + F(1, 2)) for u in velocities}
        active = [u for u in velocities if N * abs(u * s - m[u]) <= 1]
        first += (upper-lower) * len(active)
        second += (upper-lower) * len(active)**2
        pairs = [(u, v) for u in active for v in active if u * m[v] != v * m[u]]
        aggregate[len(active)] += len(pairs) * (upper - lower)
        if not pairs:
            continue
        distinct = list({F(m[u], u): u for u in active}.values())[:6]
        for length in range(2, min(4, len(distinct)) + 1):
            for rows in combinations(distinct, length):
                selected_subtable(rows, m)
                subtable_count += 1
        for k in range(2, N // 4 + 1):
            ell = int(k * s)
            t = k * s - ell
            mm = {u: int(u * t + F(1, 2)) for u in active}
            assert all(mm[u] == k * m[u] - u * ell for u in active)
            for u, v in pairs:
                if gcd(k, u) == 1:
                    assert (-mm[u] * pow(u, -1, k)) % k == ell
                    assert u * mm[v] - v * mm[u] == k * (u * m[v] - v * m[u])
                    inverse_count += 1
    assert first == F(2 * len(velocities), N)
    divs = max(sum(u % j == 0 for j in range(1, u + 1)) for u in range(1, max(velocities) + 1))
    assert second - first**2 <= 6 * divs
    assert sum(aggregate) <= 8
    for cutoff in range(1, N + 1):
        assert cutoff * sum(aggregate[cutoff:]) <= 1500 * divs**3
    print(f"Time N={N} rows={len(velocities)} intervals={len(cuts)-1} inverse={inverse_count} exterior-products={subtable_count}")
    return len(cuts)-1, inverse_count, subtable_count


def main():
    count = sum(construction(N, i) for i, N in enumerate([32, 64, 128, 256], start=1))
    assert count == 100
    print("CRT triples total", count)
    cases = [(32, list(range(1, 32))), (32, [60*j for j in range(1, 16)]),
             (32, [x for x in range(110, 135)]), (64, [u*u + 17 for u in range(1, 25)])]
    totals = tuple(map(sum, zip(*(check_times(*case) for case in cases))))
    assert totals == (32040, 150272, 19318)
    print("Intervals, inverse tests, exterior tests", *totals)


if __name__ == "__main__":
    main()
