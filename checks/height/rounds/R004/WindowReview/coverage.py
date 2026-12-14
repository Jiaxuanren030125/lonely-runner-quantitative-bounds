"""Separate check of new unit guards, offset log coverage, and the numeral cutoff."""
from collections import Counter
from itertools import combinations
from functools import cache
from pathlib import Path
import mix
if not __debug__:raise RuntimeError('assertions required')
ROOT=Path(__file__).resolve().parent
# All tested prime intervals, affine local differences and guards fit below 10000.
PR=set(range(2,10001))
for i in range(2,101):PR.difference_update(range(i*i,10001,i))
B=2**32
F=B*B
@cache
def factors(m):
    assert 0<m<=1000
    return [p for p in range(2,m+1) if p in PR and m%p==0]

def probes(c,n,lim,cap):
    # For x=i or N+i, use gcd(i,D) or gcd(N+i,a-2i) directly.
    assert 320<=n<=519 and 23<=c<=33 and n>=4*c
    pending=set(mix.extend([],n,8,c,lim,cap))
    size=len(pending)
    T=n+8*B
    U=2*T+(0 if cap else c-1)
    for p in range(2,lim+1):
        if p in PR:
            for i,j in combinations(range(p),2):
                pending.discard((-F-1000*p-j,-F-1000*p-i))
    def permit(row):
        v=set(flags)
        for z in row:
            b=(z+B//2)//B
            start=z-b*B
            assert start>0 and b>=0
            if z>U:
                assert b>=16 and start>U-16*B
            else:v.add(z)
        pending.discard(tuple(sorted(v)))
    W=2*c+6
    assert 4*W<n
    for a in range(-W,W+1):
        D=2*T+a
        for h in range(2):
            for i in (range(-2*W,W//2+1) if h else range(1,2*W+1)):
                if h and 2*i>=a:continue
                x=h*T+i
                flags=[]
                f=factors(abs(a-2*i) if h else i)
                if any(p>lim for p in f):continue
                g0,inc=(n+i,8) if h else (2*n+a,16)
                if 2 in f and g0%2==0:continue
                for p in f:
                    if p==2:continue
                    k=-g0*pow(inc,-1,p)%p
                    if (2*(n+8*k)+c)%p:flags.append(F+1000*p+k)
                r=[D]
                for t in range(1,2+(a>0)):
                    r.extend((t*x,D-t*x,D+t*x,2*D-t*x))
                permit(r)
                if a<=0:continue
                for y in [2*x,D-2*x]:
                    if y>U:continue
                    candidates=[u for u in r if u!=y]
                    if y<2*a:
                        # Sum over j first, without the integer-division window in mix.py.
                        for j in range(3,3+2*a//y):
                            for l in (1,2):
                                v=l*D-j*y
                                if v%2==0 and -2*y<j*y-l*a<2*y:candidates.append(v//2)
                    else:
                        assert y-((y+B//2)//B)*B>=2*a
                    permit(candidates)
    assert not pending,(n,c,len(pending),list(pending)[:2])
    return size

def run():
    offsets={}
    for name,values in [('extra',range(15,22,2)),('mix',range(23,34,2))]:
        rows=[row.split() for row in (ROOT/(name+'.log')).read_text().splitlines()]
        for c in values:
            assert sum(row[:2]==['PASS',str(c)] for row in rows)==1
            affine={}
            fixed=set()
            checks=Counter()
            for row in rows:
                if row[0] not in ('fixed','affine') or int(row[1])!=c:continue
                n=int(row[2])
                checks['clauses']+=int(row[-2]);checks['RUP']+=int(row[-1])
                assert n>=4*c and min(map(int,row[-2:]))>0
                if row[0]=='fixed':
                    assert n not in fixed and 2*n+c in PR
                    fixed.add(n)
                else:
                    assert n%8 not in affine
                    affine[n%8]=n
                    if name=='mix':
                        lim,cap=map(int,row[4:6])
                        assert cap==int(c>=31)
                        checks['probes']+=probes(c,n,lim,cap)
            assert len(affine)==8
            if name=='extra':
                assert fixed=={n for n in range(4*c,max(affine.values())) if n<affine[n%8] and 2*n+c in PR}
            else:assert not fixed
            offsets[c]=affine
            print('OK',c,'starts',sorted(affine.values()),'fixed',len(fixed),dict(checks),flush=True)
    cover=Counter()
    for n in range(664,4776):
        c=next(k for k in range(1,34,2) if 2*n+k in PR)
        if c>13:assert n>=offsets[c][n%8]
        cover[c]+=1
    assert sum(cover.values())==4112 and PR.isdisjoint(range(9553,9586,2)) and 9587 in PR
    print('PASS 664..4775',dict(sorted(cover.items())))
if __name__=='__main__':run()
