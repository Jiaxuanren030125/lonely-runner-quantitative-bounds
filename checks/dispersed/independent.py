"""R009 independent checks on exact endpoint cells and integers.

This file neither imports the author's checkers nor assumes the existence of an
LRC counterexample.  It is not a test of any asymptotic equidistribution input.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, pairwise
from math import comb, gcd, lcm

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def label(d):
    return 3 if d % 3 == 0 else 2 if d % 2 == 0 else 1


def part(g, q):
    b = 1
    if q > 1:
        while g % (q*b) == 0:
            b *= q
    return b


def audit_table(n, speeds, radii):
    """Uniform integer ticks for all endpoints; only measure-zero cuts are omitted."""
    assert n >= 13 and list(speeds) == sorted(set(speeds)) and len(speeds) <= n
    assert list(radii) == sorted(radii, reverse=True) and len(speeds) == len(radii)
    assert all(0 <= r <= Q(1, n*v) for v, r in zip(speeds, radii))
    unit = lcm(6, *speeds, *(r.denominator for r in radii))
    radius = {v: int(r*unit) for v, r in zip(speeds, radii) if r}
    spacing = {v: unit//v for v in radius}
    stats = Counter()
    stats["tables"] += 1
    blocks = set()

    def cuts(scale):
        out = {0, unit}
        for v, r in radius.items():
            for c in range(0, unit, spacing[v]):
                out.add((c-scale*r) % unit)
                out.add((c+scale*r) % unit)
        return sorted(out)

    def read(left, right, scale):
        # Centers lifted near (left+right)/2; a center may equal a full period.
        t2 = left+right
        rows = []
        for v in radius:
            step = spacing[v]
            c = step*((t2+step)//(2*step))
            if abs(2*c-t2) < 2*scale*radius[v]:
                rows.append((v, c))
        return rows

    def delta(v, w, cv, cw):
        num = (cv-cw)*v*w
        den = gcd(v, w)*unit
        assert num % den == 0
        return num//den

    changes = defaultdict(Counter)
    observed = Counter()
    src = 0

    def add(left, width, key):
        assert 0 < width < unit
        if left < 0 or left >= unit:
            stats["period_reductions"] += 1
        a = left % unit
        b = a+width
        if b > unit:
            changes[a][key] += 1
            changes[unit][key] -= 1
            changes[0][key] += 1
            changes[b-unit][key] -= 1
            stats["wraps"] += 1
        else:
            changes[a][key] += 1
            changes[b][key] -= 1

    for lo, hi in pairwise(cuts(1)):
        stats["source_cells"] += 1
        rows = read(lo, hi, 1)
        j = len({c % unit for _, c in rows})
        eligible = hits = raw = 0
        for i, (v, cv) in enumerate(rows):
            for k in range(i+1, len(rows)):
                w, cw = rows[k]
                if cv == cw:
                    continue
                raw += 1
                diff = delta(v, w, cv, cw)
                observed[v,w,0] += hi-lo
                for q in (1, 2, 3):
                    if label(q*diff) != q:
                        continue
                    eligible += 1
                    observed[v,w,q] += hi-lo
                    if k == i+1:
                        continue
                    B = part(gcd(v, w), q)
                    strong = any(row % B == 0 for row, _ in rows[i+1:k])
                    if B == 1:
                        assert strong
                    blocks.add((q, B, strong))
                    if any(cc in (cv, cw) for _, cc in rows[i+1:k]):
                        stats["middle_with_endpoint_center"] += 1
                    # W is 1 or 1/q.  The last center cw is the narrow one.
                    hits += unit if strong else unit//q
                    if strong:
                        stats["strong_source"] += 1
                    else:
                        stats["weak_source"] += 1
                    for shift in range(B if strong else 1):
                        key = (v, w, q, B, strong, shift == 0)
                        a = 3*lo+(q-3)*cw+shift*(unit//B)
                        add(a, 3*(hi-lo), key)
                        stats["image_intervals"] += 1
        assert raw >= comb(j, 2)
        lost = eligible*unit - hits
        budget6 = 18*(raw-comb(j, 2)) + 25*max(j-1, 0) - 7*(j >= 2)
        assert 0 <= 6*lost <= unit*budget6
        src += (hi-lo)*hits

    # Rebuild all different-center pair lengths by the signed difference lattice.
    for v, w in combinations(radius, 2):
        g = gcd(v, w)
        dx = unit//lcm(v, w)
        r, s = radius[v], radius[w]
        out = Counter()
        for k in range(1, 1+(r+s)//dx):
            length = 2*g*min(2*r, 2*s, r+s-dx*k)
            out[0] += length
            for q in (1, 2, 3):
                if label(q*k) == q:
                    out[q] += length
        for q in range(4):
            assert out[q] == observed[v,w,q]
            stats["pair_lengths"] += 1
        assert out[0]*n*n <= 4*unit

    # Sweep the image of every source interval, using the true 3-fold list.
    target = charged = 0
    live = Counter()
    for lo, hi in pairwise(sorted(set(cuts(3)) | set(changes))):
        stats["target_cells"] += 1
        for key, d in changes[lo].items():
            live[key] += d
            assert live[key] >= 0
            if not live[key]:
                del live[key]
        rows = read(lo, hi, 3)
        raw = 0
        nonadj = {}
        for i, (v, cv) in enumerate(rows):
            for k in range(i+1, len(rows)):
                w, cw = rows[k]
                if cv != cw:
                    raw += 1
                    if k != i+1:
                        nonadj[v,w] = label(delta(v,w,cv,cw))
        assert len(nonadj) <= raw-len({c % unit for _,c in rows})+1
        target += (hi-lo)*len(nonadj)*unit
        per_pair = defaultdict(Counter)
        naive = Counter()
        for (v, w, q, B, strong, base), multiplicity in live.items():
            assert nonadj[v,w] == q
            per_pair[v,w,q,B][strong] += multiplicity
            if base:
                naive[v,w] += multiplicity*(unit if strong else unit//q)
        for (v, w, q, B), count in per_pair.items():
            assert len(count) == 1, "direct and spread charges hit the same pair"
            pay = count[True]*(unit//B) + count[False]*(unit//q)
            assert pay <= unit
            if B > 1:
                if count[True] == B:
                    stats["full_spread_multiplicity"] += 1
                if count[False] == q:
                    stats["full_direct_multiplicity"] += 1
            charged += (hi-lo)*pay
            stats["charged_pair_cells"] += 1
            if naive[v,w] > unit:
                stats["unspread_overload_q"+str(q)] += 1
    assert charged == 3*src <= target
    return stats, blocks


def visibility():
    total = Counter()
    blocks = set()
    batches = []
    for B in (1, 2, 3, 4, 8, 9, 16, 18, 27, 36):
        batches.append((17, (B, 2*B, 37*B)))
        if B >= 2:
            batches.append((17, (B, B+1, 2*B, 3*B, 43*B)))
    for B,q in ((4,2),(8,2),(9,3),(16,2),(27,3)):
        batches.append((17, (B,B+q,37*B)))
    batches.extend((
        (13, (1,2,3,5,6,29,37,61,97,223)),
        (15, (2,3,6,9,12,24,121,157,341,656)),
        (19, (5,10,15,20,45,65,125,175,605)),
        (13, (19,20,23,25,31,34,39,47,53,61,73,79,101)),
        (16, tuple(range(61,77))),
        (17, tuple(range(85,102))),
    ))
    for n, speeds in batches:
        for mode in ("full","ties","clip"):
            rad = [Q(1, n*v) for v in speeds]
            if mode == "ties":
                for i in range(0, len(rad)-1, 2):
                    rad[i] = rad[i+1]
            elif mode == "clip":
                rad = [max(Q(0), r-rad[-1]) for r in rad]
            stats, used = audit_table(n, speeds, rad)
            total.update(stats)
            blocks.update(used)
    assert (2,16,True) in blocks and (3,27,True) in blocks
    assert (2,4,False) in blocks and (3,9,False) in blocks
    for name in ("middle_with_endpoint_center", "full_spread_multiplicity",
                 "full_direct_multiplicity", "unspread_overload_q2",
                 "unspread_overload_q3","period_reductions"):
        assert total[name] > 0, (name, total)
    # An image may need reduction by a period, but cannot contain 0 in
    # its interior: there all active rows have the same center.
    assert total["wraps"] == 0
    print("tripling", dict(total))
    print("tripling q, B, I_B", sorted(blocks))


def grid():
    # Six grid points; background may have any of its 64 time patterns.
    # Each labeled real interval occupies a contiguous block.  Repetitions
    # do not affect existence of the receiver.  Test every tie for last exit.
    npts = 6
    full = (1 << npts)-1
    blocks = [((1 << width)-1) << lo
              for lo in range(npts) for width in range(1,npts-lo+1)]
    checks = Counter()

    def vanishes(mask):
        return ((~mask) & (mask+1)).bit_length()-1

    for num in range(4):
        for arcs in combinations(blocks,num):
            union = 0
            for a in arcs:
                union |= a
            for bg in range(full+1):
                checks["patterns"] += 1
                if (bg | union) != full:
                    continue
                checks["covered"] += 1
                if bg == full or full in arcs:
                    checks["persistent"] += 1
                    continue
                initial = [("X", a) for a in arcs if a & 1]
                if bg & 1:
                    initial.append(("B", bg))
                i = max(vanishes(a) for _, a in initial)
                assert 1 <= i < npts
                receivers = [a for a in arcs if (a >> i) & 1]
                assert all(not a & 1 for a in receivers)
                if (bg >> i) & 1:
                    assert bg & ((1 << i)-1) != (1 << i)-1
                choices = [kind for kind,a in initial if vanishes(a) == i]
                if len(choices) > 1:
                    checks["ties"] += 1
                for sender in choices:
                    if receivers:
                        checks[sender+"X"] += 1
                    if (bg >> i) & 1:
                        assert sender == "X"
                        checks["XB"] += 1
                    assert receivers or ((bg >> i) & 1 and sender == "X")
    assert min(checks[x] for x in ("XX","BX","XB","ties")) > 0
    print("grid", dict(checks))


def mixed():
    # Slice by v, then use a sparse list of the only vertices costing <936.
    small = {}
    for v in range(33):
        for u in range(33-v):
            c = 117*(v-1)*(v-4)*(3*v-13) + (6084-6301*v+1298*v*v)*u + 165*v*u*u
            f = (6084*(u+v-1) - 4838*u*v - 4446*comb(v,2)
                 + 2106*comb(v,3) + 2596*u*comb(v,2) + 330*comb(u,2)*v)
            assert c == f
            c += 7020*(u+v == 0)
            assert c >= 0
            if c < 936:
                small[u,v] = c
    expected = {(1,0):0,(0,1):0,(1,2):642,(2,2):306,
                (3,2):630,(1,3):294,(2,3):642,(0,4):0}
    assert small == expected
    sums = sorted(small[a]+small[b] for a,b in combinations(small,2)
                  if abs(a[0]-b[0])+abs(a[1]-b[1]) == 1)
    assert sums == [936,936,936,948,948]
    # f(x,2-x) and f_y(x,2-x), by binomial expansion of each monomial.
    mon = {(1,0):6084, (0,1):6084, (0,0):-6084, (1,1):-4838,
           (0,2):-2223, (0,3):351, (1,2):1298, (2,1):165}
    def boundary(terms,dy):
        out = [0]*(4-dy)
        for (i,j), c in terms.items():
            if dy and not j:
                continue
            if dy:
                c *= j
                j -= 1
            for k in range(j+1):
                out[i+k] += c*comb(j,k)*(-1)**k*2**(j-k)
        return out
    f = boundary(mon,0)
    assert f == [0,196,-141,782]
    assert boundary(mon,1) == [1404,588,-1378]
    assert 282**2 < 4*2346*196
    for x, gap in ((Q(2,5),Q(1389,125)),(Q(423,1000),Q(66890403,500000000))):
        assert 117-sum(v*x**i for i,v in enumerate(f)) == gap
    print("mixed low vertices", small, "edge sums", sums, "boundary", f)


def constants():
    m, c, z = Q(23,40), Q(1863,100000), Q(1429,100000)
    b = Q(3,4)+z/2
    # Clear the denominator first: the gap times (m^2-h) is a quadratic.
    # Its derivative increases and is still negative at h=c.
    base = m-Q(1,3)-m*m/2-(1+3*m)*c
    slope = Q(25,6)-1-3*m
    poly = [base*m*m, -base-slope*m*m, slope+Q(7,6)]
    assert poly[2] > 0 and poly[1]+2*c*poly[2] < 0
    gap = sum(v*c**j for j,v in enumerate(poly))/(m*m-c)
    assert gap == Q(87959,3255600000) > Q(1,40000)
    u = m-Q(1,2)+c/m
    assert u == Q(537,5000)
    assert 0 < z < m-Q(1,2)
    stop = c-z-(u-z)**2/2
    assert stop == Q(105279,20000000000) > 0
    assert Q(127,250)-Q(6709,10000)*b == Q(62839,2000000000)
    print("exact gaps", gap, stop, Q(127,250)-Q(6709,10000)*b)


if __name__ == "__main__":
    constants()
    mixed()
    grid()
    visibility()
    print("PASS")
