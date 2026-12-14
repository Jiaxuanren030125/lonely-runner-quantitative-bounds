"""Cross-check every untagged positive clause of finite.py by a rational time."""
from math import gcd
from collections import Counter
from pathlib import Path
import finite
if not __debug__:raise RuntimeError('assertions required')

def test(N,w,local,npr=2):
    U=2*N
    primes,n,cs=finite.model(N,w,local,npr)
    positive={c for c in cs if all(0<t<=U for t in c)}
    assert () not in positive
    stats=Counter(pure=len(positive))
    occ=[[] for i in range(U+1)]
    for row in positive:
        for v in row:occ[v].append(row)
    def clear(c,q,r,s=0,b=1):
        # r is inverse of the numerator a modulo q.
        # t=(a+s/(b*N))/q. Compute exact hits through the residue m=av-kq.
        c=tuple(sorted(set(x for x in c if 1<=x<=U)))
        if c not in positive:return
        assert gcd(r,q)==1 and s>=0 and b>0
        M=(q*b+s*U)//(b*N)
        for m in range(-M,M+1):
            lo,hi=1,U
            if s==0:
                if abs(m)*N>=q:continue
            else:
                lo=max(1,(-q*b-m*b*N)//s+1)
                hi=min(U,(q*b-m*b*N-1)//s)
            for v in range(lo+(r*m-lo)%q,hi+1,q):
                assert v in c,(N,v,c,q,r,s,b)
                stats['bad incidences']+=1
        positive.remove(c)
    for x in range(1,N+1):
        if x*3<=N:clear([x,2*x],x,1,1,3)
        if 3*x>U:clear([x,2*x],x,1)
        if 4*x>U:clear([x,2*x,3*x],x,1)
        if N<3*x and 2*x<=N:
            q=next((d for d in range(U-x+1,3*N-3*x+1) if gcd(x,d)==1),None)
            if q:clear([x,2*x],q,-x,1)
    for d in range(1,w+1):
        for r in range(U-3*w,U-d+1):
            if gcd(d,r)!=1:continue
            if r>U-2*d:clear([d,r,r+d],d,-r,1,2)
            if r<=U-2*d and 2*r+d>3*N:clear([d,r-d,r,r+d,r+2*d],2*r+d,r)
    # Allow both the full and the restricted grids. Check only if an input
    # clause remains, on a copy with no SAT-level gates.
    for D in range(U-w,U+1):
        for x in range(U-D+1,D//2+1):
            if local and x>3*w and x<N-3*w:continue
            if gcd(x,D)==1:clear([x,D-x,D],D,x)
    for c in range(1,w+1):
        D=U+c
        for x in range(1,D//2+1):
            if local and x>3*w and x<N-3*w:continue
            if gcd(x,D)!=1:continue
            clear([x,D-x,2*x,D-2*x],D,x)
            for y,r in ((2*x,x),(D-2*x,-x)):
                if y>U:continue
                # Enumerate the possible extra terms without using the two
                # multipliers in finite.py. m ranges over all signed residues.
                relevant=[x,D-x,D-y]
                M=(D*y+U*c)//(N*y)
                for m in range(-M,-2):
                    v=m*r%D
                    if v and abs(m*N*y+c*v)<D*y:relevant.append(v)
                if D%2:
                    clear(relevant,D,r,c,y)
                else:
                    # For even D, clearing the factor of two in the modular
                    # equality can produce extra candidates. Allow supersets,
                    # then recompute all hits (including m>=-2) in clear().
                    need={v for v in relevant if v<=U}
                    for key in min((occ[v] for v in need),key=len):
                        if key in positive and need.issubset(key):
                            clear(key,D,r,c,y)
    # A prime fold with a non-special predecessor can also leave a purely
    # positive clause when its flag disappears, even outside the grid width.
    for p in primes:
        for x in range(p-p//2):
            if x<p-U or p-2*x<p-U:continue
            clear([x,p-x,p-2*x],p,x,p-U,2*x)
            clear([x,p-x,2*x],p,-x,p-U,p-2*x)
    assert not positive,(N,len(positive),list(positive)[:5])
    return stats

def run():
    log=Path(__file__).with_name('finite.log').read_text().splitlines()
    assert log[-1].startswith('PASS 664 2000 ')
    seen=set()
    counts=Counter()
    for line in log:
        if not line.startswith('OK '):continue
        _,N,p,q,w,loc,n,m,sz=line.split()
        N=int(N)
        assert N not in seen
        seen.add(N)
        counts.update(test(N,int(w),int(loc)))
    # Independent enumeration by crossing off composite numbers.
    P=set(range(2,4501))
    for i in range(2,68):P.difference_update(range(i*i,4501,i))
    assert seen=={N for N in range(664,2001)if P.isdisjoint(range(2*N+1,2*N+14))}
    print('PASS',len(seen),dict(counts))
if __name__=='__main__':run()
