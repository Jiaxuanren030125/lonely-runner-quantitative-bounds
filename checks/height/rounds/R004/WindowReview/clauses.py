"""Audit affine clauses and RUP traces from Windows. Standard Python, -B, no -O."""
from pathlib import Path
import sys,re
from math import gcd,isqrt
from itertools import combinations
from collections import Counter
from functools import cache
if not __debug__:raise RuntimeError("assertions required")
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'Windows'))
import larger_offsets as engine
import prime_window as small
B=1<<32
F=1<<64
stats=Counter()
@cache
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def plus(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def minus(x,y):return (x[0]-y[0],x[1]-y[1])
def scale(x,j):return (x[0]*j,x[1]*j)
def half(x):
    assert x[0]%2==x[1]%2==0
    return x[0]//2,x[1]//2
def le(x,y):return x[0]<=y[0] and x[1]<=y[1]
def lt(x,y):return x[0]<y[0] and x[1]<=y[1]
def const(i):return (i,0)
def encode(x):
    assert abs(x[0])<10**5 and abs(x[1])<1000
    return x[0]+B*x[1]
def guard(x,r,mod,pr):
    # A common prime divides the determinant. Enumerate all simultaneous
    # residue roots explicitly, retaining even a possible root at k=0.
    a,b=x;u,v=r
    if b==v==0:return [] if gcd(a,u)==1 else None
    d=abs(a*v-u*b)
    if d==0:return None
    flags=[]
    for q in pr:
        if d%q:continue
        while d%q==0:d//=q
        hits=[i for i in range(q)if not (a+b*i)%q and not (u+v*i)%q]
        if len(hits)>1:return None
        for i in hits:
            if (mod[0]+mod[1]*i)%q:
                assert mod[0]>q
                flags.append(F+q*1000+i)
    return flags if d==1 else None

def validate(cs,n0,step,c,width,limit,cap):
    """Prove that every actual input clause is in a directly justified superset.
    Use pairs (intercept,slope) until final serialization to the audited labels."""
    short=c<=5
    assert n0>=4*c and step in (0,8) and (step or prime(2*n0+c))
    N=n0,step
    T=scale(N,2)
    M=scale(N,3)
    H=scale(N,4)
    p=plus(T,const(c))
    U=T if short or cap else minus(p,const(1))
    O=(0,0)
    pending=set(cs)
    assert len(pending)==len(cs)
    def permit(lits=(),tags=()):
        out=list(tags)
        for v in lits:
            if lt(O,v):
                if not lt(U,v):out.append(encode(v))
            else:
                assert lt(v,O),v
                if lt(U,neg(v)):return
                out.append(encode(v))
        pending.discard(tuple(sorted(set(out))))
    primes=[q for q in range(2,limit+1) if prime(q)]
    for q in primes:
        for i,j in combinations(range(q),2):permit(tags=[-F-1000*q-i,-F-1000*q-j])
    groups=[(const(i),half(minus(p,const(i)))) for i in range(1,c,2)]
    ev=[const(i)for i in range(2,c,2)]
    g=0
    while ev:
        i=ev.pop(0);bundle=[i]
        if scale(i,2) in ev:
            ev.remove(scale(i,2));bundle.append(scale(i,2))
        g+=1;groups.append(bundle)
    if short:assert g==1
    special={t:2*F+encode(t) for group in groups for t in group}
    fees=[]
    for group in groups:
        tags=[special[t]for t in group]
        if not short:
            fees.append(3*F+encode(group[0]))
            tags.append(fees[-1])
        permit(tags=tags)
        for t in group:
            y=scale(t,2) if t==const(t[0]) and t[0]<c else minus(p,scale(t,2))
            assert y[1]==0 and 0<y[0]<2*c
            for v in (neg(t),minus(t,p),y,minus(y,p)):permit([v],[-special[t]])
            if not short:
                block=[]
                for m in (1,2):
                    for j in range(3,2*c+2):
                        b=minus(scale(p,m),scale(y,j))
                        if abs(j*y[0]-m*c)<2*y[0] and not b[0]%2:
                            block.append(half(b))
                permit(block,[-special[t]])
    # Same candidate centres, written as pairs. The subset of charged
    # probes is reconstructed to check the actual threshold network.
    centres=set()
    for q in range(9):
        w=width*gcd(q,4)//4
        for d in range(-w,w+1):
            t=(q*n0//4+d,step*q//4)
            if lt(O,t) and le(t,U):centres.add(t)
    trials=set()
    for h in centres:
        for z in (h,minus(p,h)):
            if lt(O,z) and lt(scale(z,2),p):trials.add(z)
            if not z[0]%2 and not z[1]%2 and lt(O,z) and lt(z,p):trials.add(half(z))
    last=O
    for x in sorted(trials,key=lambda z:(z[1],z[0])):
        if not short:
            if not lt(last,x):continue
            last=x
        if x not in special and not all(lt(x,j) or lt(j,x)for j in special):continue
        w=minus(p,x)
        q=scale(x,2)
        z=minus(p,q)
        assert lt(O,x) and lt(q,p)
        for y in (q,z):permit((x,w,y),[special[x]]if x in special else [])
        tags=[]
        if not short:
            fees.append(4*F+encode(x));tags=fees[-1:]
        for y in (x,w):permit((neg(q),neg(z),neg(y)),tags)
    if not short:
        assert 1<g<1000
        idx=lambda i,j:5*F+1000*i+j
        for i,f in enumerate(fees):
            permit(tags=(-f,idx(i,0)))
            if i==0:continue
            for j in range(g):permit(tags=(-idx(i-1,j),idx(i,j)))
            for j in range(1,g):permit(tags=(-f,-idx(i-1,j-1),idx(i,j)))
        permit(tags=[-idx(len(fees)-1,g-1)])
    for x in centres:
        if not le(x,N):continue
        xx=scale(x,2);xxx=scale(x,3)
        if le(plus(U,xxx),M) or lt(U,xxx):permit([x,xx])
        if lt(U,scale(x,4)):permit([x,xx,xxx])
        for t in centres:
            guards=guard(x,t,p,primes)
            if guards is None:continue
            for r in (t,minus(t,x)):
                if not lt(O,r):continue
                q=plus(scale(r,2),x)
                # For Q>U residues +/-1, +/-2; if Q>3N allow +/-3.
                if lt(U,q) and le(q,H) and (le(q,M) or lt(N,r)):
                    cand=[x,r,plus(r,x),scale(r,2)]
                    if not le(q,M):cand.extend((minus(r,x),plus(r,xx)))
                    permit(cand,guards)
                if not (lt(minus(T,xx),r) and le(plus(r,x),T)):continue
                top=[x,r,plus(r,x)]
                if not short:
                    top.extend([plus(r,xx),plus(r,xxx)])
                    low=minus(H,xx)
                    if not le(U,low):
                        if not lt(scale(N,7),scale(x,8)):continue
                        for j in range(-4,5):
                            v=plus(scale(r,2),scale(x,j))
                            if not le(v,low):top.append(v)
                        if any(not lt(O,v) for v in top):continue
                permit(top,guards)
    assert not pending,(n0,step,c,len(pending),list(pending)[:4])
def solve(cs):
    stats['clauses']+=len(cs)
    # Alternative unit propagation checker, on the untouched input.
    if () in cs:return 0
    units={cc[0]for cc in cs if len(cc)==1}
    if any(-u in units for u in units):return 0
    snapshot=cs[:]
    proof=engine.cdcl(cs,40000)
    assert proof and cs==snapshot
    for lemma,hints in proof:
        true={-t for t in lemma}
        for key in hints:
            assert type(key)==int and 0<=key<len(snapshot)
            u=0
            for t in snapshot[key]:
                if -t not in true:
                    assert not u
                    u=t
            if not u:break
            true.add(u)
        else:raise AssertionError('no conflict')
        snapshot.append(lemma)
    assert not snapshot[-1]
    stats['learned']+=len(proof)
    return len(proof)

def component(n,s,c,w,limit,cap=False):
    if c<=5:cs=small.gen(n,s,c,w,4,limit)
    else:cs=engine.gen(n,s,c,w,4,limit,cap)
    validate(cs,n,s,c,w,limit,cap)
    return cs
def run():
    for c in (3,5,7,9,11,13):
        first=256 if c in (3,5,11)else 192
        # Confirm the infinite families first.
        for n in range(first,first+8):
            if c<=5:w=36 if c==5 else 31 if n==259 else 30
            else:w=42 if c<=9 else 48
            cs=component(n,8,c,w,7 if c<=5 else 13)
            length=solve(cs)
            stats['affine']+=1
            print('affine',c,n,len(cs),length,flush=True)
        count=0
        for n in range(4*c,first):
            if not prime(2*n+c):continue
            if c<=5:cs=component(n,0,c,32,7)
            else:
                for w in (18,28,42):
                    cs=engine.gen(n,0,c,w,4,7)
                    if engine.cdcl(cs,6000):break
                validate(cs,n,0,c,w,7,False)
            solve(cs)
            count+=1
        stats['finite']+=count
        print('finite',c,count,'cumulative',dict(stats),flush=True)
    for n in range(2,664):
        ds=[j for j in range(1,34,2) if prime(2*n+j)]
        if any(j<=13 and (n>=4*j or j in (3,5)) for j in ds):continue
        assert len(ds)>=2 and ds[0]>=15
        joint={}
        for i,c in enumerate(ds[:2]):
            for row in component(n,0,c,26,7,True):
                renamed=tuple(x if abs(x)<F else (1 if x>0 else -1)*(abs(x)+10*i*F) for x in row)
                joint[renamed]=1
        print('double',n,ds[:2],len(joint),solve(list(joint)),flush=True)
        stats['doubles']+=1
    assert (stats['affine'],stats['finite'],stats['doubles'])==(48,405,13)
    print('OK',dict(stats))
if __name__=='__main__':run()
