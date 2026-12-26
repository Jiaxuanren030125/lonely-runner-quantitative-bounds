"""Exact finite checks of the single-sample identities in the independent sampling appendix.
Uses integer cells on the time circle and all masks of each listed table. No asymptotic claim."""
from collections import Counter
from fractions import Fraction as Q
from math import lcm, gcd
from itertools import combinations

TABLES = (
    (4, (1, 53, 54, 55)),
    (5, (1, 2, 3, 4)),
    (6, (2, 4, 8, 9, 16)),
    (7, (11, 13, 17, 19, 23, 29)),
    (8, (11, 25, 13, 41)),
    (8, (6, 10, 15, 21, 35, 70)),
    (9, (109, 110, 111, 112, 113, 114)),
    (12, (18, 27, 36, 45, 54, 63, 72)),
    (13, (3, 5, 8, 11, 13, 21)),
)

def power_set(w):
    x = sorted(w)
    return [frozenset(a) for k in range(len(x)+1) for a in combinations(x,k)]

def cells(n,w):
    den=n*lcm(*w)
    ends=sorted({0,den}|{((n*j+d)*(den//(n*v)))%den for v in w for j in range(v) for d in (-1,1)})
    out=Counter()
    for a,b in zip(ends,ends[1:]):
        hits=[]
        for v in sorted(w):
            j=((a+b)*v+den)//(2*den)
            if n*abs((a+b)*v-2*den*j)<=2*den:
                hits.append((v,Q(j%v,v)))
        out[tuple(hits)]+=b-a
    assert sum(out.values())==den
    return [(frozenset(dict(h)),dict(h),Q(length,den)) for h,length in out.items()]

def run():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    table_splits=means=masks=flips=measured_cells=0
    pair_tests=two_rate=0
    for n,ww in TABLES:
        w=frozenset(ww)
        assert n>=len(w) and len(w)==len(ww)
        beta=Q(2,n)
        data=cells(n,w)
        measured_cells+=len(data)
        all_s=power_set(w)
        for v in w:
            assert sum(t for h,_,t in data if v in h)==beta
        for i,j in combinations(w,2):
            same=sum(t for h,c,t in data if i in h and j in h and c[i]==c[j])
            diff=sum(t for h,c,t in data if i in h and j in h and c[i]!=c[j])
            assert same==beta*Q(gcd(i,j),max(i,j)) and diff<=beta**2
            pair_tests+=1
        for r in (w,frozenset(ww[::2]),frozenset(ww[1:]),frozenset(ww[:len(ww)//2+1])):
            a=w-r
            g=sum(t for h,_,t in data if not h)
            ga=sum(t for h,_,t in data if not h&a)
            counts=[(len({ctr[i] for i in h&r}),t) for h,ctr,t in data if not h&a]
            q=sum(t for z,t in counts if z==1)
            assert q >= 2*ga-sum(z*t for z,t in counts)-2*g
            # Single-centre polynomial, with the full multiplicity of each centre.
            palm=Counter()
            for h,ctr,t in data:
                centres=Counter(ctr.values())
                for i in h&r:
                    palm[len(h)-centres[ctr[i]]]+=t
                palm[len(h)]-=t*beta*len(r)
            assert palm[0]>=q-beta*len(r)*g
            for d in (1,2,4):
                table_splits+=1
                H={i:frozenset(v for v in w if max(i,v)<=n*d*gcd(i,v)) for i in r}
                assert all(i in H[i] for i in r)
                # Combine identical indicator sets before enumerating sample masks.
                combined=Counter()
                for i in r:
                    for h,_,t in data:
                        combined[h-H[i]]+=t*((i in h)-beta)
                terms=[(c,k) for k,c in combined.items() if c]
                T={s:sum(c*max(0,len(s&k)-1) for c,k in terms) for s in all_s}
                masks+=len(T)
                for v in w:
                    for s in all_s:
                        if v not in s:
                            assert abs(T[s|{v}]-T[s])<=Q(12,n)
                            flips+=1
                u0=sum(c for c,k in terms if not k)
                assert u0>=q-Q(2,d)-2*g-Q(4,n*n)*sum(map(len,H.values()))
                poly=Counter()
                for c,k in terms:
                    poly[len(k)]+=c
                # l1 difference controls uniform error over the closed unit disk.
                assert sum(abs(poly[j]-palm[j]) for j in range(len(w)+1))<=(
                    Q(4,d)+4*beta**2*sum(map(len,H.values())))
                for pa,pr in [(Q(1),Q(1,3)),(Q(1,3),Q(2,5))]:
                    y,z=1-pa,1-pr
                    lhs=sum(pa**len(s&a)*y**len(a-s)*pr**len(s&r)*z**len(r-s)*T[s] for s in all_s)
                    u=sum(c*y**len(k&a)*z**len(k&r) for c,k in terms)
                    assert lhs==u+sum(c*(pa*len(k&a)+pr*len(k&r)) for c,k in terms)
                    if y==0:
                        f=sum(t*z**len(h&r) for h,_,t in data if not h&a)
                        df=sum(t*len(h&r)*z**(len(h&r)-1) for h,_,t in data if not h&a and h&r)
                        assert u>=df-beta*len(r)*f-beta**2*sum(map(len,H.values()))
                    two_rate+=1
                for p in (Q(1,17),Q(1,4),Q(1,2),Q(1)):
                    z=1-p
                    weights={s:p**len(s)*z**(len(w)-len(s)) for s in all_s}
                    assert sum(weights.values())==1
                    U=sum(c*z**len(k) for c,k in terms)
                    V=sum(c*(z**len(k)-1+p*len(k)) for c,k in terms)
                    assert abs(U-V)<=4*p/d
                    mean=sum(weights[s]*T[s] for s in all_s)
                    assert V==mean
                    var=sum(weights[s]*(T[s]-V)**2 for s in all_s)
                    assert 0<=var<=Q(144,n)*p*z
                    if r==w and all(len(hh)==1 for hh in H.values()):
                        f=sum(t*z**len(h) for h,_,t in data)
                        df=sum(t*len(h)*z**(len(h)-1) for h,_,t in data if h)
                        assert U==(1-beta*p)*df-beta*len(w)*f
                    means+=1
    print("Finite checks only: tables",len(TABLES),"cell types",measured_cells,
          "splits x cutoffs",table_splits,"sample masks",masks,
          "one-bit differences",flips,"exact means and variances",means,
          "pair checks",pair_tests,"two-rate means",two_rate)

if __name__=="__main__":
    run()
