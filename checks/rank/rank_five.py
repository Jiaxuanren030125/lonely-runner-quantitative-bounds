"""Generate the rank-four prefixes and verify rank_five.c for the sharp constant.

Only the positive census mode is used. Use Python 3.10+ without -O or -OO.
"""
from collections import Counter
from functools import cache
from itertools import product
from math import comb, gcd, prod
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys

from odd_rank import admissible, metrics, pivots, section

SHORT = ("3333","3335","3355","3555","5555")
DEFAULT = ("33333",) + tuple(old+str(s) for s in (5,7,9,11) for old in SHORT)
DEFAULT += ("33377","33577","33777")
LAMBDA = F(417,40)


def profile_for(label):
    return tuple(map(int,label[:4])) + (int(label[4:]),)


def price(h):
    return (LAMBDA+h)/2**(h-1)


def phi(h):
    m, _, a = metrics(h)
    return m+(LAMBDA-10)*a


def outside_cost(cols, r, s):
    # At least r old line supports, or 2^(r-1) odd codewords if all old
    # coordinates together are fewer than the requested support.
    slots = 16-(2**(r-1) if len(cols)<s else r)
    return slots*price(s)


def normal(cols):
    d, rows = pivots(cols)
    ids = []
    locations = tuple(zip(*rows))[:len(cols)]
    for i in range(4):
        ids.append(locations.index(tuple(d*int(i==j) for j in range(4))))
    order = ids+[j for j in range(len(cols)) if j not in ids]
    return tuple(cols[j] for j in order), d, [locations[j] for j in order[4:]]


@cache
def census(p, s, counts):
    total = 0
    free = p-sum(counts)
    for t in range(s+1):
        ranges = (range(max(0,c-t),c+1) for c in counts)
        for selected in product(*ranges):
            k = s-t-sum(selected)
            if not 0 <= k <= free:
                continue
            positions = comb(free,k)*prod(comb(c,j) for c,j in zip(counts,selected))
            total += positions*2**(s-t-int(t==0))
    return total


def prepare(label, pref):
    profile = profile_for(label)
    s = profile[-1]
    heavy = [i for i,h in enumerate(profile[:4]) if h==s]
    cases = []
    payload = []
    total = 0
    for cols, hist in pref.items():
        if s >= 7 and phi(hist) > outside_cost(cols, 4, s):
            continue
        cols, d, q = normal(cols)
        unique = [sum(1<<j for j,c in enumerate(cols)
                      if c[i] and sum(map(abs,c))==1) for i in heavy]
        total += census(len(cols),s,tuple(sorted(v.bit_count() for v in unique)))
        a = metrics(hist)[2] * 2**28
        b = metrics(hist)[0] * 2**28 - 10*a
        assert a.denominator == b.denominator == 1
        data = [len(cols),d,int(a),int(b),*unique,*(x for c in q for x in c)]
        payload.append(" ".join(map(str,data)))
        cases.append(cols)
    payload.insert(0,f"{label} {s} {len(heavy)} {len(cases)}")
    return cases, total, ("\n".join(payload)+"\n").encode('ascii')


def verify_high(label,k,cols,h):
    assert F(417,20)<k<=26
    if k==26:
        assert label=='33335' and len(cols)==6 and h==((3,4),(4,3),(5,3))
        d,rows=pivots(cols)
        free=next(i for i in range(6) if
                  all(tuple(row[i] for row in rows)!=tuple(d*int(u==j) for j in range(5))
                      for u in range(5)))
        a=[d]+[abs(row[free]) for row in rows]
        assert sorted(t//gcd(*a) for t in a)==[1,3,4,5,7,11]


def small_inputs():
    pref = admissible((3,3,3,3))
    assert max(dict(h)[3] for h in pref.values())==6
    assert min(metrics(h)[2] for h in pref.values() if metrics(h)[1]<20)==F(1,4)
    for basis in ((3,3,3),(3,3,5)):
        for cols,h in admissible(basis).items():
            m, _, a = metrics(h)
            assert a>=F(3,8) and m-3*a >= (4 if len(cols)<7 else 5)*F(14,64)
    v = (1,3,4,5,7,11)
    counts = Counter(sum(map(abs,x)) for x in product((-1,0,1),repeat=6)
                     if not sum(a*b for a,b in zip(v,x)))
    assert counts == {0:1,3:8,4:6,5:6}


def run(label, pref, exe):
    cases, by_formula, payload = prepare(label,pref)
    if not cases:
        print(label, 'all prefixes safe by estimate')
        return
    raw = subprocess.run([str(exe)], input=payload,check=True,capture_output=True).stdout
    *report,last = raw.decode('ascii').strip().splitlines()
    high = Counter()
    checks = 0
    for line in report:
        kind,ref,aa,bb,word=line.split()
        old=cases[int(ref)]
        v=tuple("0+-".index(i) if i!='-' else -1 for i in word)
        c=tuple((old[j] if j<len(old) else (0,)*4)+(x,) for j,x in enumerate(v))
        h=section(c,profile_for(label))
        if kind=='CK':
            checks+=1
        if isinstance(h,str):
            assert kind=='CK' and int(aa)==int(bb)==0
            continue
        m,k,a=metrics(h)
        assert a*2**28==int(aa) and m*2**28==10*int(aa)+int(bb)
        if kind=='HI':
            high[k]+=1
            verify_high(label,k,c,h)
        else:
            assert kind=='CK'
    tokens = last.split()
    profile, count, total, kept, bad, equal, low, a, b, i = map(int,tokens[:-1])
    assert profile == int(label) and count == len(cases) and bad == 0
    assert 0 <= i < count and kept > 0
    assert total == by_formula and checks == (total+100002)//100003
    assert low >= 0 and equal == high[F(26)]
    print('  cross-checks',checks,'high',sorted((str(k),v) for k,v in high.items()))
    cols = cases[i]
    w = tuple("0+-".index(x) if x!='-' else -1 for x in tokens[-1])
    assert len(w)>=len(cols) and sum(map(abs,w))==profile_for(label)[-1]
    cols = tuple((cols[j] if j<len(cols) else (0,)*4)+(x,) for j,x in enumerate(w))
    hist = section(cols,profile_for(label))
    m,k,mass = metrics(hist)
    assert mass*2**28==a and m*2**28==10*a+b and k==F(-2*b,a)
    print('scan',label,'prefixes',count,'total',total,'kept',kept,'K',k,'minPhi13',F(low,2**28),
          'equal',equal,'argmax',i,'hist',hist,'rows',
          *(''.join('0+-'[x] for x in row) for row in zip(*cols)),flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    exe = Path(sys.argv[1]).resolve(strict=True)
    small_inputs()
    for label in sys.argv[2:] or DEFAULT:
        assert label in DEFAULT
        pref = admissible(tuple(map(int,label[:4])))
        run(label,pref,exe)


if __name__ == '__main__':
    main()
