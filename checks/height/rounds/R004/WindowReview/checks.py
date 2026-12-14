"""Independent checks for the tiny cases, the odd-tail constants and local margins."""
from itertools import product
from math import isqrt,gcd,prod
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
if not __debug__:raise RuntimeError('assertions required')
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT.parent/'Windows'
def sources():
    for line in (ROOT/'sources.sha256').read_text().splitlines():
        h,f=line.split()
        assert sha256((ROOT/f).read_bytes()).hexdigest()==h,f
    for f in ('prime_window','larger_offsets','through663'):
        assert (SOURCE/(f+'.log')).read_text().splitlines()==(ROOT/(f+'.log')).read_text().splitlines()
    print('source hashes and three logs OK')
def prime_table(limit):
    keep=bytearray([1])*(limit+1)
    for i in range(2,isqrt(limit)+1):
        if keep[i]:
            for t in range(i*i,limit+1,i):keep[t]=0
    return [i for i in range(2,limit+1) if keep[i]]
PR=prime_table(100000)
def isprime(n):
    assert 2<=n<10**10
    for p in PR:
        if p*p>n:break
        if n%p==0:return False
    return True
def tiny(n,U):
    # All rational times in [0,1/2], unreduced pairs allowed.
    # Keep a bit per time and one incidence mask per speed.
    bad={tuple(v for v in range(1,U+1)if (v*a%nq)*n<nq or (v*a%nq)*n>(n-1)*nq)
         for nq in range(2,2*U+1)for a in range(1,nq//2+1)}
    bad=sorted(bad,key=lambda t:(len(t),t))
    cover=[0]*(U+1)
    for j,cc in enumerate(bad):
        for v in cc:cover[v]|=1<<j
    @cache
    def possible(todo,steps):
        if todo==0:return True
        if not steps:return False
        ix=(todo&-todo).bit_length()-1
        if not bad[ix]:return False
        if max((todo&mask).bit_count() for mask in cover)*steps<todo.bit_count():return False
        b=todo
        # Greedily select disjoint remaining time constraints.
        for i in range(steps):
            if not b:break
            row=bad[(b&-b).bit_length()-1]
            if not row:return False
            for z in row:b&=~cover[z]
        if b:return False
        return any(possible(todo&~cover[z],steps-1)for z in bad[ix])
    assert not possible((1<<len(bad))-1,n-1),(n,U)
    return possible.cache_info().misses
def odd():
    counts=[]
    for c in (1,3,5):
        ns=range(2,17) if c==1 else [n for n in range(2,4*c) if isprime(2*n+c)]
        total=sum(tiny(n,2*n+c-1)for n in ns)
        print('tiny offset',c,'cases',len(ns),'states',total)
    n=17;ps=[]
    while n<4_000_000_000:
        p=next(t for t in range(9*n//4,129*n//64,-1)if isprime(t))
        last=(64*p-1)//129
        assert 64*p>129*last and 4*p<=9*n and n<=last
        ps.append(p)
        n=last+1
    assert (len(ps),ps[0],ps[-1],n-1)==(179,37,8996710399,4463484228)
    assert prod(PR[:10])>10**9 and prod(Q(p-1,p)for p in PR[:9])>Q(4,25)
    c8=prod(1+(Q(p,p-1)**8-1)/p for p in PR if p<=100)
    assert c8<4320 and 8*Q(101,100)**9<9 and 4320*Q(100,91)<5000
    assert 33*5000<6**7 and Q(6,840)<Q(1,128)
    assert Q(8,3)**3*22>20**2 and Q(99,600)>Q(4,25)
    print('odd-tail intervals',len(ps),'last N',n-1,'constants OK')
def local():
    counts=Counter()
    def norm(a,b):return min(a%b,(-a)%b)
    for N in range(20,121):
        for c in range(1,N//10+1,2):
            D=2*N+c
            for y in range(16*c+1,2*N+1):
                if gcd(y,D)!=1:continue
                a=2*pow(y,-1,D)%D
                T=a*y*N+2*c;Q0=y*N*D
                for v in range(1,2*N+1):
                    if norm(a*v,D)<3 and v!=y:continue
                    assert norm(v*T,Q0)*N*D>=Q0*(D+c)
                counts['fold']+=1
        for d in range(1,N//10+1):
            for a in range(d):
                if gcd(d,a)!=1:continue
                # 2/5 shift, threshold 6/(5N).
                for v in range(1,2*N+1):
                    if v not in (d,2*d):assert norm(v*(5*N*a+2),5*N*d)>=6*d
                counts['small']+=1
            for r in range(3*N//2+d+1,2*N-2*d+1):
                if gcd(r,d)!=1:continue
                Q0=2*r+d
                a=pow(r,-1,Q0)
                assert Q0<=4*N-3*d
                assert all(norm(v*a,Q0)>=4 for v in range(1,2*N+1) if v not in (d,r-d,r,r+d,r+2*d))
                counts['high']+=1
            if d%2:continue
            # epsilon = 1/1000 in the top-pair shift.
            for r in range(2*N-2*d+1,2*N-d):
                if gcd(d,r)!=1:continue
                a=-pow(r,-1,d)
                for v in range(1,2*N+1):
                    if v in (d,r,r+d):continue
                    assert norm(v*(2000*N*a+1001),2000*N*d)>=2002*d
                counts['top']+=1
        for z in range(2,2*N,2):
            for w in range(1,2*N,2):
                q=z+w
                if not(N<q<2*N and min(z,w)+q>2*N and gcd(z,w)==1):continue
                a=pow(z,-1,q)
                assert all(norm(v*a,q)>=2 for v in range(1,2*N+1) if v not in (q,z,w))
                counts['odd reflection']+=1
    print('local fixed checks',dict(counts))
def spectral():
    # The product kernel is a rational rank-one perturbation locally.
    for p in PR[1:25]:
        g=[p-1]+[-1]*(p-1)
        assert sum(g)==0 and sum(x*x for x in g)==p*(p-1)
        for i in (0,1):
            row=[1-Q(g[i]*x,(p-1)**2)for x in g]
            assert min(row)>=0 and sum(row)==p
            assert row[0]==(0 if i==0 else Q(p,p-1))
    print('local odd-prime product factors OK')
if __name__=='__main__':
    sources();odd();local();spectral()
    print('OK')
