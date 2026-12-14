"""Add unit-shift constraints at both even and odd nearby denominators."""
from clauses import plus,minus,scale,lt,const,encode,guard,prime,F,half
from math import gcd
from itertools import combinations

def extend(raw,n,s,c,lim,cap=False):
    N=n,s
    P=plus(scale(N,2),const(c))
    U=scale(N,2) if cap else minus(P,const(1))
    zero=const(0)
    assert n>=4*c and s in (0,8)
    pr=[p for p in range(2,lim+1)if prime(p)]
    out=dict.fromkeys(raw)
    for p in pr:
        for i,j in combinations(range(p),2):
            out[tuple(sorted((-F-p*1000-i,-F-p*1000-j)))]=None
    def use(values):
        row=set(flags)
        for v in values:
            if lt(U,v):continue
            assert lt(zero,v)
            row.add(encode(v))
        out[tuple(sorted(row))]=None
    W=min(n//4,2*c+6)
    xs=set(const(i)for i in range(1,2*W+1))
    xs.update(plus(N,const(i))for i in range(-2*W,W//2+1))
    for a in range(-W,W+1):
        D=plus(scale(N,2),const(a))
        assert lt(N,D) and lt(U,scale(D,2))
        for x in sorted(xs):
            if not lt(scale(x,2),D):continue
            flags=guard(x,D,P,pr)
            if flags is None:continue
            base=[D,x,minus(D,x),plus(D,x),minus(scale(D,2),x)]
            if a<=0:
                use(base)
                continue
            z=scale(x,2)
            y=minus(D,z)
            base+= [plus(D,z),plus(D,y)]
            use(base+[z,y])
            for v,other in [(z,y),(y,z)]:
                if lt(U,v):continue
                more=base+[other]
                if not lt(const(2*a-1),v):
                    # Only constant small speeds lead to further possible hits.
                    b,h=v
                    assert h==0 and 0<b<2*a
                    for l in (1,2):
                        for j in range(max(3,l*a//b-1),l*a//b+3):
                            t=minus(scale(D,l),scale(v,j))
                            if t[0]%2==0 and abs(l*a-j*b)<2*b:more.append(half(t))
                use(more)
    return list(out)

def compute(cs):
    import clauses,extra
    from collections import Counter
    for c in cs:
        cap=(c>=31)
        stats=Counter()
        for i in range(8):
            for m,w,lim in [(320,64,31),(384,76,37),(512,84,43)]:
                n=m+i
                raw=clauses.component(n,8,c,w,lim,cap)
                cs0=extend(raw,n,8,c,lim,cap)
                result=extra.prove_raw(cs0,500000)
                if result:break
                print('retry',c,n,w,lim,int(cap),flush=True)
            assert result,(c,n)
            print('affine',c,n,w,lim,int(cap),*result,flush=True)
            stats['clauses']+=result[0]
            stats['RUP']+=result[1]
            stats['affine']+=1
        print('PASS',c,dict(stats),flush=True)
if __name__=='__main__':
    import sys
    compute([int(t) for t in sys.argv[1:]] if sys.argv[1:] else [23,25,27,29,31,33])

