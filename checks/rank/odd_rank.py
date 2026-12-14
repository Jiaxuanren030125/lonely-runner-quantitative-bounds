"""Greedy ternary bases, rational sections and signed column orbits.

Standard Python, integer arithmetic. Run without -O.  The 3333 case is
included as a check on the sharp value, 3335 and 3355 are the new cases.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product
from math import gcd, lcm
from sys import argv


def orient(c):
    return c if next(t for t in c if t) > 0 else tuple(-t for t in c)


def extensions(columns, dimension, weight):
    """Distribute the new row, making identical old columns indistinguishable."""
    blocks = tuple(Counter(columns).items())

    def visit(i, remaining, prefix):
        if i == len(blocks):
            yield prefix + ((0,)*dimension + (1,),)*remaining
            return
        c, k = blocks[i]
        for j in range(min(k, remaining)+1):
            for v in range(j+1):
                block = (c+(-1,),)*v + (c+(0,),)*(k-j) + (c+(1,),)*(j-v)
                yield from visit(i+1, remaining-j, prefix + block)
    yield from visit(0, weight, ())


@cache
def relabel(profile):
    r = len(profile)
    cols = {orient(c) for c in product((-1, 0, 1), repeat=r) if any(c)}
    catalog = tuple(sorted(cols))
    index = {c:i for i,c in enumerate(catalog)}
    maps = []
    for p in permutations(range(r)):
        if tuple(profile[i] for i in p) != profile:
            continue
        for s in product((-1, 1), repeat=r-1):
            signs = (1,) + s
            image = [index[orient(tuple(a*c[i] for a, i in zip(signs, p)))]
                     for c in catalog]
            maps.append(bytes(image+[0]*(256-len(image))))
    return catalog, index, maps


def canonical(cols, profile):
    catalog, index, maps = relabel(profile)
    raw = bytes(index[c] for c in cols)
    best = min(sorted(raw.translate(m)) for m in maps)
    return tuple(catalog[i] for i in best)


def pivots(columns):
    """Integer row operations, tracking the transformation matrix."""
    r = len(columns[0])
    rows = [list(row) + [int(j == i) for j in range(r)]
            for i, row in enumerate(zip(*columns))]
    ids = []
    for j in range(len(columns)):
        k = len(ids)
        i = next((i for i in range(k, r) if rows[i][j]), None)
        if i is None:
            continue
        rows[k], rows[i] = rows[i], rows[k]
        pivot = rows[k]
        for i in range(r):
            if i == k or not rows[i][j]:
                continue
            q, a = rows[i][j], pivot[j]
            v = [a*x-q*y for x, y in zip(rows[i], pivot)]
            g = gcd(*v)
            rows[i] = [x//g for x in v]
        ids.append(j)
        if len(ids) == r:
            d = lcm(*(a[i] for a, i in zip(rows, ids)))
            return d, tuple(tuple(x*(d//a[i]) for x in a)
                            for a, i in zip(rows, ids))
    return None


@cache
def assignments(r):
    return tuple(sorted({orient(c) for c in product((-1, 0, 1), repeat=r) if any(c)}))


@cache
def bits(d, c):
    """One bit per nonzero pivot assignment modulo overall reversal."""
    valid = nz = 0
    for j, x in enumerate(assignments(len(c))):
        y = abs(sum(a*b for a, b in zip(c, x)))
        if y == 0 or y == d:
            valid |= 1 << j
            if y:
                nz |= 1 << j
    return valid, nz


def section(columns, profile):
    """Return the full support histogram of lines if rank, speed and greedy tests pass."""
    p = pivots(columns)
    if p is None:
        return 'rank'
    d, rows = p
    r = len(rows)
    keep = (1 << len(assignments(r)))-1
    masks = []
    restrictions = []
    for i, c in enumerate(zip(*rows)):
        g = gcd(*c, d)
        valid, nz = bits(d//g, tuple(a//g for a in c))
        if i < len(columns):
            keep &= valid
            masks.append(nz)
        elif profile[i-len(columns)] > 3:
            # The appended columns record all original row coefficients.
            # Here only zero / nonzero matters, not whether it is ternary.
            restrictions.append((profile[i-len(columns)], nz | ~valid))
    hist = Counter()
    too_short = False
    while keep:
        b = keep & -keep
        h = sum(bool(b & m) for m in masks)
        if h < 3:
            return 'speed'
        if h % 2 and any(h < limit and b & mask for limit, mask in restrictions):
            too_short = True
        hist[h] += 1
        keep -= b
    return 'greedy' if too_short else tuple(sorted(hist.items()))


def metrics(hist):
    p = max(s for s, k in hist)
    a = 1 << p
    b = 0
    for s, k in hist:
        delta = (-1)**s*k*(1 << (p+1-s))
        a += delta
        b += s*delta
    assert a > 0
    return F(10*a+b, 1 << p), F(-2*b, a), F(a, 1 << p)


@cache
def admissible(profile):
    if not profile:
        return {(): ()}
    n = len(profile)
    seen = {}
    good = {}
    for old in admissible(profile[:-1]):
        for cols in extensions(old, n-1, profile[-1]):
            cols = canonical(cols, profile)
            if cols not in seen:
                result = section(cols, profile)
                seen[cols] = result if isinstance(result, str) else 'pass'
                if seen[cols] == 'pass':
                    good[cols] = result
    counts = Counter(seen.values())
    a = min(metrics(h)[2] for h in good.values())
    m, c = min((metrics(h)[0], c) for c, h in good.items())
    k, d = max((metrics(h)[1], c) for c, h in good.items())
    low = min(map(phi15, good.values()))
    print("".join(map(str, profile)), len(seen), counts['rank'], counts['speed'],
          counts['greedy'], len(good), m, k, a, low,
          sum(metrics(h)[0] == 0 for h in good.values()), flush=True)
    if '--examples' in argv and n >= 4:
        for label, columns in (('minPhi', c), ('maxK', d)):
            print(' ', label, good[columns], 'rows',
                  *(''.join('0+-'[x] for x in row) for row in zip(*columns)))
    return good


def phi15(hist):
    cost, _, a = metrics(hist)
    return cost-F(5,2)*a


SPECIAL = {
    F(20): ((1,3), (2,3), (1,2), (1,1), (-1,0), (0,-1)),
    F(17): ((3,4), (2,3), (1,2), (1,1), (-1,0), (0,-1)),
    F(78,5): ((3,4), (1,4), (1,2), (1,1), (-1,0), (0,-1)),
}


def verify_special(cols, k):
    d, rs = pivots(cols)
    assert d == 1 and len(cols) == 6
    assert tuple(a[:4] for a in rs) == tuple(
        tuple(int(i == j) for i in range(4)) for j in range(4))
    kernel = tuple(a[4:6] for a in rs) + ((-1,0), (0,-1))
    assert kernel == SPECIAL[k]
    if k == F(78,5):
        mass = 0
        values = [0]*6
        triples = []
        for x in product((-1,0,1), repeat=4):
            m = tuple(sum(a*b for a,b in zip(x,c)) for c in list(zip(*rs))[:6])
            if max(map(abs,m)) > 1:
                continue
            h = sum(map(abs,m))
            wt = F(-1,2)**h
            mass += wt
            for i,y in enumerate(m):
                values[i] += (-wt if y else wt)
            if h == 3 and m in assignments(6):
                triples.append(tuple(i+1 for i,t in enumerate(m) if t))
        assert sorted(triples) == [(3,4,6),(4,5,6)]
        assert [5*x/mass for x in values] == [9,9,17,27,19,27]


def main():
    profiles = [tuple(map(int, s)) for s in argv[1:] if s.isdigit()]
    print("basis unique rank_fail short_line wrong_profile kept minPhi maxK minA minPhi15/2 zeroPhi")
    for profile in profiles or [(3,3,3,3), (3,3,3,5), (3,3,5,5)]:
        assert tuple(sorted(profile)) == profile and all(s >= 3 and s % 2 for s in profile)
        high = Counter()
        valid = admissible(profile)
        for cols, hist in valid.items():
            phi, k, a = metrics(hist)
            if len(profile) == 4:
                assert k <= 20 and (k < 20 or profile == (3,3,3,3))
                if k > 15:
                    high[k] += 1
                    verify_special(cols, k)
        if high:
            low = min(phi15(h) for h in valid.values() if metrics(h)[1] <= 15)
            print('  K > 15:', sorted((str(k), count) for k, count in high.items()),
                  'other minPhi15/2', low)
        if profile == (3,3,3,3):
            three = admissible((3,3,3))
            assert min(phi15(h) for c,h in three.items() if len(c)>=6) == F(21,16)
            assert min(map(phi15,three.values())) == F(17,16)
        if profile == (3,3,5,5):
            assert min(map(phi15,admissible((3,3,5)).values())) == F(47,32)
    fractional = ((1, 1, 0, 1, 0, 0, 0), (1, 0, 1, -1, 0, 0, 0),
                  (0, 1, -1, -1, 0, 0, 0), (0, 0, 0, 0, 1, 1, 1))
    assert section(tuple(zip(*fractional)), (3,3,3,3)) == 'speed'


if __name__ == "__main__":
    main()
