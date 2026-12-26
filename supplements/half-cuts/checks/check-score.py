"""Finite exact checks for the signed return test. Uses the standard library only.
One integration uses actual probe labels. The other partitions the whole time circle.
Neither calculation proves a limit or the desired one-sided estimate.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, gcd
from pathlib import Path
import runpy

base = runpy.run_path(str(Path(__file__).with_name("check-one-sample.py")))
tables = base["TABLES"] + ((8, (1, 2, 5, 7, 11, 13, 21, 23)),
                           (9, (2, 3, 4, 7, 12, 15, 17, 19, 29)))


def probe_labels(n, w, i):
    """Integrate in u on [-1,1] using all i labels, without a common grid."""
    law = Counter()
    for a in range(i):
        cuts = {Q(-1), Q(1)}
        for v in w:
            for sign in (-1, 1):
                # v*u = n*i*j + sign*i - n*v*a .
                A, D = n*v*a-sign*i, n*i
                for j in range(-((v-A)//D), (v+A)//D+1):
                    cuts.add(Q(D*j-A, v))
        points = sorted(cuts)
        assert points[0] == -1 and points[-1] == 1
        for lo, hi in zip(points, points[1:]):
            t = (a + (hi+lo)/(2*n))/i
            h = frozenset(v for v in w if n*abs(v*t-round(v*t)) <= 1)
            assert i in h
            law[h] += (hi-lo)/(2*i)
    assert sum(law.values()) == 1
    return law


def mean(law, g):
    return sum(weight*g(h) for h, weight in law.items())


def run():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    labels = rows = groups = masks = inequalities = pairs = 0
    for n, ww in tables:
        w, m = frozenset(ww), (n+1)//2
        law = Counter()
        for h, _, value in base["cells"](n, w):
            law[h] += value
        pi = {}
        for i in w:
            pi[i] = probe_labels(n, w, i)
            assert pi[i] == {h: p*n/2 for h, p in law.items() if i in h}
            labels += i
            rows += 1
            for v in w - {i}:
                a = mean(pi[i], lambda h: int(v in h))
                assert a >= Q(1,n)
                assert abs(a-Q(2,n)) <= Q(gcd(i,v),max(i,v))
                pairs += 1
        for r in base["power_set"](w):
            M = len(r)
            if M < m:
                continue
            groups += 1
            s, x, lam = w-r, Q(m,M), Q(2*m,n)
            raw = 0
            for subset in combinations(r, m):
                y = frozenset(subset)
                raw += mean(law, lambda h: int(h <= y)*(len(h)-lam))
                masks += 1
            raw /= comb(M,m)
            def score(i, g):
                return mean(pi[i], g)-mean(law, g)
            B = sum(score(i, lambda h: int(not h & s)*x**len((h&r)-{i}))
                    for i in r)/M
            fp = mean(law, lambda h: (len(h)*x**(len(h)-1) if h and not h&s else 0))
            f = mean(law, lambda h: int(not h&s)*x**len(h))
            assert lam*B + lam*(1-x)*fp/M == x*fp-lam*f
            assert raw <= x*fp-lam*f <= lam*B + 2*lam*(1-x)/n
            for k in range(1,M+1):
                hk = Q(comb(M-k,m-k),comb(M,m)) if k<=m else Q(0)
                assert 0 <= x**k-hk <= x**(k-1)*k*(k-1)/(2*M)
            for d in (Q(1,n), Q(1), Q(2), Q(5)):
                loss = far = extra = 0
                for i in r:
                    near = {v for v in w if max(i,v)<=d*n*gcd(i,v)}
                    loss += len(near)
                    def g(h):
                        return int(not ((h-near)&s))*x**len((h-near)&r)
                    def q(h):
                        a, b = len((h-near)&s), len((h-near)&r)
                        v = g(h)-1+a+(1-x)*b
                        assert v>=0 and (a+b>=2 or v==0)
                        return v
                    far += score(i,g)
                    extra += score(i,q)
                assert B <= far/M+Q(2*loss,M*n)
                assert abs(far-extra)/M <= 1/d
                assert B <= extra/M + Q(2*loss,M*n) + 2/d
                inequalities += 1
    print("Exact finite checks:",len(tables),"tables,",rows,"probe laws,",labels,
          "return labels,",pairs,"ordered pairs,",groups,"residuals,",masks,
          "half cuts,",inequalities,"neighbourhood tests.")


if __name__ == "__main__":
    run()
