"""Independent finite diagnostics for sparse sampling.

Run with Python 3.10 or later. All integrals are exact. No private inputs.
The cases exercise formulas on finite speed tables and bounded polynomials.
No asymptotic statement or conjecture is certified by the computation.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, gcd, lcm, prod


counts = Counter()


def height(x, y):
    return max(x, y) // gcd(x, y)


def bit(mask, index):
    return (mask >> index) & 1


def masks(universe):
    sub = universe
    while sub:
        yield sub
        sub = (sub - 1) & universe
    yield 0


def duration_histogram(n, w):
    # Each speed is active at 0. Group all exact simultaneous boundary
    # changes before moving to the next open time cell.
    den = n * lcm(*w)
    events = defaultdict(int)
    for j, v in enumerate(w):
        step = den // (n * v)
        for m in range(v):
            events[((n*m+1)*step) % den] -= 1 << j
            events[((n*m-1)*step) % den] += 1 << j
    assert 0 not in events
    previous = 0
    hist = Counter()
    hit = (1 << len(w)) - 1
    for end in sorted(events):
        hist[hit] += end - previous
        hit += events[end]
        assert 0 <= hit < 1 << len(w)
        previous = end
    assert hit == (1 << len(w)) - 1
    hist[hit] += den - previous
    assert sum(hist.values()) == den
    counts["time cells"] += len(events) + 1
    return den, hist


def check_rows(n, w):
    assert len(w) <= n and len(w) == len(set(w))
    counts["raw tables"] += 1
    full = (1 << len(w)) - 1
    den, hist = duration_histogram(n, w)
    idx = range(len(w))
    ks = {m: m.bit_count() for m in range(full + 1)}
    values = []
    for i in idx:
        signed = {m: a * (n*bit(m, i)-2) for m, a in hist.items()}
        assert sum(signed.values()) == 0
        linear = [sum(a for m, a in signed.items() if bit(m, j)) for j in idx]
        for j, v in enumerate(w):
            assert abs(linear[j]) * height(w[i], v) <= 4*den
            counts["pair covariance"] += 1
        values.append((signed, linear))
    for cutoff in (1, 2, 4, n):
        near = [sum(1 << j for j in idx if height(w[i], w[j]) <= cutoff)
                for i in idx]
        for i in idx:
            signed, linear = values[i]
            active = full ^ near[i]
            rows = [j for j in idx if bit(active, j)]
            total = sum(map(abs, signed.values()))
            mass = [sum(abs(a) for m, a in signed.items() if bit(m, j))
                    for j in rows]
            assert total <= 4*den
            for a, j in zip(mass, rows):
                # nu_i(B_v) <= 8/N + 2/L, including coincident centres.
                h = height(w[i], w[j])
                assert a*n*h <= den*(8*h + 2*n)
            bound = total*max(mass, default=0)
            samples = {}
            for s in masks(active):
                x = sum(a for m, a in signed.items() if not (s & m))
                t = sum(a*max(0, ks[s & m]-1) for m, a in signed.items())
                assert t - x == sum(linear[j] for j in rows if bit(s, j))
                samples[s] = x, t
                counts["pointwise differences"] += 1
            # Both heterogeneous interior probabilities and deterministic rows.
            for numer in ([(w[j]+i) % 4 + 1 for j in idx],
                          [(w[j]+2*i+j) % 6 for j in idx]):
                norm = 5**len(rows)
                ex = et = ex2 = et2 = norm_check = 0
                for s, (x, t) in samples.items():
                    weight = prod(numer[j] if bit(s, j) else 5-numer[j] for j in rows)
                    norm_check += weight
                    ex += weight*x
                    et += weight*t
                    ex2 += weight*x*x
                    et2 += weight*t*t
                assert norm_check == norm
                u = sum(a * prod(5-numer[j] if bit(m, j) else 5 for j in rows)
                        for m, a in signed.items())
                assert ex == u
                assert 5*(et-u) == norm*sum(numer[j]*linear[j] for j in rows)
                vx = norm*ex2-ex*ex
                vt = norm*et2-et*et
                assert 0 <= vx <= norm*norm*bound
                extra = sum(numer[j]*(5-numer[j])*linear[j]**2 for j in rows)
                assert 0 <= 25*vt <= 50*vx+2*extra*norm**2
                counts["both means and variances"] += 1
        # N times the derivative inequality, with its row-specific error.
        for batch in masks(full):
            if not batch:
                continue
            a_mask = full ^ batch
            indices = [i for i in idx if bit(batch, i)]
            loss = 4*den*sum(ks[near[i]] for i in indices)
            for num in (0, 1, 3):
                powers = [num**k * 3**(len(w)-k) for k in range(len(w)+1)]
                lhs = rhs = 0
                for h, a in hist.items():
                    k = ks[h & batch]
                    if not h & a_mask:
                        rhs += a*((n*k*powers[k-1] if k else 0)
                                  - 2*len(indices)*powers[k])
                    for i in indices:
                        if not h & a_mask & ~near[i]:
                            lhs += values[i][0][h]*powers[ks[h & batch & ~near[i]]]
                assert n*(rhs-lhs) <= loss*3**len(w)
                counts["derivative comparisons"] += 1


def check_interpolation():
    # A bounded model illustrates why the witness at zero need not survive
    # at the same size in the shared interior box.
    a = F(1, 128)
    assert a*2**8 <= 4 and a*a*F(3, 4)**16 < a*a/8
    polys = [(2, -1, 3, -2), (1,) + (0,)*10 + (-3,),
             tuple((-1)**j * comb(16, j) for j in range(17))]
    size = 9
    for r in (2, 5, 11):
        grid = [1-F(size-1+j, 8*r*(size-1)) for j in range(size)]
        for m in range(1, 6):
            for points in combinations(sorted(grid), m):
                scale = (-1)**m*prod(points)
                coeff = [scale*(1-t*t)/t * prod((1-t*v)/(t-v)
                          for v in points if v != t) for t in points]
                assert sum(map(abs, coeff))*factorial(m-1) <= (8*size)**(m-1)
                for poly in polys:
                    residual = poly[0]+sum(b*sum(c*t**k for k, c in enumerate(poly))
                                           for b, t in zip(coeff, points))
                    assert abs(residual) <= abs(scale)*sum(map(abs, poly))
                    counts["interpolation bounds"] += 1


def endpoint_records(n, b, v, probes):
    """Use all lifts at rational endpoints, with D=1, M=5/2 and margin 1/32."""
    c = b+v
    assert 5 < n and len(set(c+probes)) == len(c+probes) <= n
    scale = 5*n*lcm(*c)*lcm(*probes)
    records = []
    for x in c:
        for m in range(x):
            if any(z < x and m*z % x == 0 for z in c):
                continue
            lift = {z: ((n*m+1)*2*z + n*x)//(2*n*x) for z in c+probes}
            # N times the signed phase equals phase[z]/x.
            phase = {z: (n*m+1)*z-n*x*lift[z] for z in c+probes}
            for y in probes:
                if height(x, y) <= n or m*y % x == 0:
                    continue
                if any(z < y and lift[y]*z % y == 0 for z in probes):
                    continue
                under = [z for z in c if lift[y]*z % y == 0]
                u = phase[y]
                if not x <= 32*abs(u) <= 79*x:
                    continue
                if under and (32*abs(u)-x)*min(under) < 32*x*y:
                    continue
                rm = qm = 0
                for j, z in enumerate(c):
                    if z == x:
                        continue
                    if x in b and z in b:
                        if -x <= phase[z] < x or (phase[z] == x and z < x):
                            rm |= 1 << j
                            counts["R ties"] += int(abs(phase[z]) == x)
                        continue
                    if min(height(z, x), height(z, y)) <= n or 32*abs(phase[z]) > 31*x:
                        continue
                    if any(t < z and lift[z]*t % z == 0 for t in c):
                        continue
                    if lift[z]*x == m*z or lift[z]*y == lift[y]*z:
                        continue
                    qm |= 1 << j
                assert not rm & qm
                for j, z in enumerate(c):
                    if bit(rm | qm, j):
                        assert (lift[z]*x - m*z) % (x*z)
                        assert (lift[z]*y - lift[y]*z) % (y*z)
                if qm:
                    w = (5*min(abs(u), x) - 2*abs(u))*(1 if u > 0 else -1)
                    records.append((rm, rm | qm, w*(scale//(5*n*x*y))))
                    counts["records with Q"] += 1
                    counts["records with R and Q"] += int(bool(rm))
                    counts["records with multiple Q"] += int(qm.bit_count() > 1)
    return scale, records


def hypergeom(m, t, k, j):
    return comb(t, j)*comb(m-t, k-j) if j <= k else 0


def check_records(n, b, v, probes, reversal=False):
    scale, records = endpoint_records(n, b, v, probes)
    counts["endpoint tables"] += 1
    m = len(b)+len(v)
    groups = [[s for s in range(1 << m) if s.bit_count() == k] for k in range(m+1)]
    steps = []
    for j in range(m+1):
        values, energy = [], []
        for sample in range(1 << m):
            val = 0
            scores = Counter()
            for r, total, w in records:
                val += w*int((r & sample).bit_count() <= j < (total & sample).bit_count())
                for source, subset in enumerate((r, total)):
                    hits = sample & subset
                    if hits.bit_count() > j:
                        for _ in range(j+1):
                            picked = hits & -hits
                            scores[source, w > 0, picked] += abs(w)
                            hits ^= picked
            values.append(val)
            energy.append(sum(a*a for a in scores.values()))
        steps.append(values)
        for k, samples in enumerate(groups):
            cur = sum(values[s] for s in samples)
            prev = sum(steps[j-1][s] for s in samples) if j else 0
            assert cur-prev == sum(w*(hypergeom(m, r.bit_count(), k, j)
                                 - hypergeom(m, total.bit_count(), k, j))
                                 for r, total, w in records)
            count = len(samples)
            assert count*sum(values[s]**2 for s in samples)-cur*cur <= (
                4*count*sum(energy[s] for s in samples))
            counts["slice means and variances"] += 1
    for d in (3, 10):
        # A Bernoulli-p law on individual rows with p=1/d.
        poly = sum(w*((d-1)**r.bit_count()*d**(m-r.bit_count())
                   - (d-1)**total.bit_count()*d**(m-total.bit_count()))
                   for r, total, w in records)
        actual = sum((d-1)**(m-k) * sum(steps[0][s] for s in samples)
                     for k, samples in enumerate(groups))
        assert poly == actual
        if reversal and d == 10:
            high = F(steps[0][-1], scale)
            low = F(poly, scale*d**m)
            assert high == F(1, 732875) and low == F(-5249, 117260000)
            print("Full and Bernoulli(1/10) mean", high, low)


def main():
    if not __debug__:
        raise RuntimeError("Assertions are needed for these checks")
    for n in (5, 6, 9):
        for w in combinations(range(1, 10), 4):
            check_rows(n, w)
    for w in ((3, 17, 23, 29, 43), (6, 12, 18, 30, 36), (7, 13, 19, 23, 31)):
        check_rows(11, w)
    check_interpolation()
    for w in combinations((7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 31, 41), 4):
        check_records(8, w[:2], w[2:3], w[3:])
    check_records(8, (11, 25), (13,), (41,), True)
    for w in combinations((7, 8, 11, 13, 16, 17, 19, 23, 29), 7):
        check_records(8, w[:3], w[3:5], w[5:])
    assert all(counts[name] > 0 for name in
               ("records with multiple Q", "records with R and Q", "R ties"))
    for label, n in sorted(counts.items()):
        print(label, n)
    print("All finite checks passed.")


if __name__ == "__main__":
    main()

