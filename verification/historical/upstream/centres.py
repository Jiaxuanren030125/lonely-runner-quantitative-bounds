"""Exact overlap, representative and inverse counts on the real lift of the circle."""
from collections import Counter, defaultdict
from itertools import product
from math import gcd, lcm


def divisors(v):
    return tuple(d for d in range(1, v+1) if v % d == 0)


def intervals(speeds, widths, denominator):
    """Return lengths in ticks of a common period with fixed active integers.

    The hit at speed v is |vt-m| <= widths[v]/denominator. A zero width
    means the empty event here. Endpoints have zero integration weight.
    """
    grid = lcm(*speeds)
    period = denominator*grid
    cuts = {0, period}
    for v in speeds:
        assert 0 <= 2*widths[v] < denominator
        for m in range(v):
            for sign in (-1, 1):
                cuts.add(((m*denominator + sign*widths[v])*(grid//v)) % period)
    ends = sorted(cuts)
    for left, right in zip(ends, ends[1:]):
        active = {}
        for v in speeds:
            x = (left+right)*v
            m = (x+period)//(2*period)
            if widths[v] and denominator*abs(x-2*period*m) <= 2*period*widths[v]:
                active[v] = m
        yield right-left, active


def check_pairs():
    pairs = filters = wrapped = 0
    for v, w, N, B, C in product(range(1, 21), range(1, 21), (5, 9, 17), (1, 2), (1, 2)):
        if v == w:
            continue
        g, grid = gcd(v, w), lcm(v, w)
        a, b, period = v//g, w//g, N*grid
        histogram = Counter()
        masked = Counter()
        for ticks, hits in intervals((v, w), {v: B, w: C}, N):
            if len(hits) != 2:
                continue
            m, n = hits[v], hits[w]
            j = b*m-a*n
            histogram[j] += ticks
            if j:
                wrapped += int(m == v or n == w)
                for d, e in product(divisors(gcd(v, m)), divisors(gcd(w, n))):
                    masked[d, e] += ticks

        # At difference j/grid, one lift has overlap of two real intervals.
        # Its g simultaneous translates account for all of this signed bin.
        A, Z = B*b, C*a
        radius = (A+Z)//N
        predicted = Counter()
        for j in range(-radius, radius+1):
            length = min(A, N*j+Z)-max(-A, N*j-Z)
            if length > 0:
                predicted[j] = g*length
        assert histogram == predicted, (v, w, N, B, C)
        assert histogram[0] > 0
        for h in (1, 2, 3, 5, 6):
            mass = sum(vv for j, vv in histogram.items() if j and j % h == 0)
            assert h*N*N*mass <= 4*B*C*period
        for d, e in product(divisors(v), divisors(w)):
            assert d*e*N*N*masked[d, e] <= 4*B*C*period
            filters += 1
        pairs += 1
    assert pairs == 4560 and wrapped > 0
    return pairs, filters, wrapped


def check_selection():
    families = ((1, 2), (1, 2, 3, 6), (2, 3, 4, 6),
                (2, 5, 6, 10), (3, 4, 6, 8, 12), (3, 5, 6, 10, 15))
    vectors = centres = changed = monotone = 0
    for speeds in families:
        N = 7
        grid = lcm(*speeds)
        period = 3*N*grid
        groups = defaultdict(list)
        for v in speeds:
            for j in range(v):
                groups[j*(grid//v)].append(v)
        for rr in product((0, 1, 3), repeat=len(speeds)):
            widths = dict(zip(speeds, rr))
            radii = {v: widths[v]*(grid//v) for v in speeds}
            ordered = all(radii[v] >= radii[w] for v, w in zip(speeds, speeds[1:]))
            monotone += ordered
            mass = 0
            for centre, owners in groups.items():
                u = min(owners)
                m = u*centre//grid
                q = u//gcd(u, m)
                assert owners == [v for v in speeds if v % q == 0]
                longest = max(radii[v] for v in owners)
                changed += longest > radii[u]
                if ordered:
                    assert longest == radii[u]
                mass += 2*longest
                centres += 1
            # Count each centre once, retaining the longest arc at that centre.
            total = second = mixed = 0
            for ticks, hits in intervals(speeds, widths, 3*N):
                present = {m*(grid//v) % grid for v, m in hits.items()}
                u = len(present)
                total += ticks*u
                second += ticks*u*u
                mixed += ticks*(len(hits)-u)*u
                if ordered:
                    for x in present:
                        slow = min(groups[x])
                        assert hits[slow]*(grid//slow) % grid == x
            assert total == mass <= 2*grid*sum(rr)
            assert second <= 6*period and mixed <= 6*period
            vectors += 1
    assert (vectors, centres, changed) == (738, 11520, 2023)
    assert monotone == 93
    return vectors, monotone, changed


def check_inverse():
    """Enumerate the images of two distinct reduced, simultaneously hittable centres."""
    pairs = trials = good = failures = boundary = multiple = 0
    for p, a, gap in product((3, 5), range(3), range(3)):
        N, step = 4*p+1, p**a
        for u, v in product(range(1, 13), repeat=2):
            d, e = step*u, step*(p**gap)*v
            if u % p == 0 or v % p == 0 or d == e:
                continue
            outputs = Counter()
            for x in range(d):
                if gcd(x, d) != 1:
                    continue
                size = (d+e)//N
                for y in range((x*e-size+d-1)//d, (x*e+size)//d+1):
                    diff = x*e-y*d
                    if not diff or gcd(e, y) != 1:
                        continue
                    assert N*abs(diff) <= d+e
                    pairs += 1
                    kept = 0
                    for b in range(step):
                        trials += 1
                        # Use the same real lift on both rows before reduction.
                        z = p*x + b*u
                        t = p*y + b*(e//step)
                        assert z*e-t*d == p*diff
                        if a and b % p == 0:
                            assert gcd(z, d) > 1
                            continue
                        assert gcd(z, d) == 1
                        h = gcd(t, e)
                        if h != (p if gap else 1):
                            assert gap == 1 and a and h % (p*p) == 0
                            failures += 1
                            continue
                        assert 0 < 2*p*abs(diff) < d*e
                        outputs[z % d, (t % e)//h] += 1
                        kept += 1
                        boundary += int(y < 0 or y >= e)
                    assert kept*p >= step*(p-2)
                    good += kept
            assert all(k <= step for k in outputs.values())
            multiple += sum(k > 1 for k in outputs.values())
    result = pairs, trials, good, failures, boundary, multiple
    assert result == (17140, 319612, 239236, 14280, 69, 15264)
    return result


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    print("PASS pair integrals | pairs, divisor filters, wrapped intervals", *check_pairs())
    print("PASS selection | widths, monotone widths, changed radii", *check_selection())
    print("PASS inverse | pairs, trials, kept, extra cancellations, wrapped, repeated",
          *check_inverse())
