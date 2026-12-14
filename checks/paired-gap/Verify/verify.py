"""Replay the rational certificate for the uniform 0.504/n bound.

Derived from R008/Q/504-replay.py and R004/TiltCheck/check.py.
Run the paired-kernel endpoint checks separately, with assertions enabled.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from math import isqrt, ceil, floor
from hashlib import sha256
from subprocess import Popen, PIPE
import sys
import argparse

if not __debug__:
    raise RuntimeError("enable assertions")

here = Path(__file__).resolve().parent
scale = 10**9
radix = 10**21
witnesses = here.parent/"P"/"all504-result.txt"
nend = [170,201,300,470,800,1600,4000,13000,52000,250000,1500000,
            10**7,10**8,10**9,10**10,10**11,10**12,10**13,10**17,None]
s,c,g,ep,T,L,k,f0,W = map(F,"1.008 .008 1e-18 1e-6 2.38 2.08 .053 .035 2.24".split())
D = c/s+ep
H = c+T*D
J = sigma = s/4
x0 = (s-2*k)/(1-c)

def down(x):
    return floor(x*scale)
def up(x):
    return ceil(x*scale)

def series(a,b):
    assert b <= a <= 2*b
    # 2 atanh((a-b)/(a+b)), 24 terms, floor each after scaling
    p, q = a-b, a+b
    y, z = 2*radix*p, q
    y2, z2 = p*p, q*q
    result = 0
    for i in range(1,49,2):
        result += y//(z*i)
        y *= y2
        z *= z2
    return F(result,radix)

log2 = series(2,1)
assert 2*9*radix < 8*49*3**49
@cache
def lower(x):
    assert isinstance(x,(F,int)) and x > 0
    if x < 1:
        return -upper(1/x)
    a,b = x.numerator, x.denominator
    h = a.bit_length()-b.bit_length()
    h -= int(a < b << h)
    return h*log2+series(a,b<<h)
@cache
def upper(x):
    assert isinstance(x,(F,int)) and x > 0
    if x < 1:
        return -lower(1/x)
    return lower(x)+F(25*(1+x.numerator.bit_length()-x.denominator.bit_length()),radix)

def root(x,gran=10**13):
    return F(isqrt(floor(x*gran*gran)),gran)

ell = s*(1-1/L)*(1-f0)/2-c-J*f0
m0 = 1-H/k
w3 = W+F(".405")
dmiss = k/(sigma*x0)

def global_inequalities():
    assert s==1+c and L>2 and k>H and T>L and ell>0
    assert min(s,2-s)>110*(c+2*g)
    assert s*(1-(4*s/55)**2/6)>124*(c+2*g)
    A=s*(1-(4*s/125)**2/6)
    B=A-2*s*s/125-340*g
    assert B>0 and B**2>338*(c+g)*(169*(c+2*g)-A)
    assert F(1,2)/(1-F(2,21))<F(".56")
    assert 1+F(2,7)+F(".56")*F(4,49)<F(4,3)
    assert (c+g)/(1-ep)+g+18*g*upper(1/g)/ep<s*D
    for f in (f0,f0+F(1,170)):
        assert f*(s*(1-1/L)*(1-f)/2-c-J*f)>D
    assert k+c+2*J*f0<(T-2)*ell and 3*(1-x0)<2
    assert 6*upper(F(6,5))<F("1.10")
    assert W>2 and lower(4*F("1.235")/F(".235")**2)>2*W
    assert lower(4)>1+F(2,7)
    assert lower(F(3,2))>w3-W
    assert F("1.5")*upper(2)<W/2
    for j,w in ((1,W),(2,w3)):
        assert F(16-j,16)*(lower(16-j)+w)>F("1.5")*upper(16)
    assert (F("2.32")+w3-W)/lower(250)+F(1,500)<F(".5")
    assert down(lower(2))>=693147180
    print("constants OK, minimal m", down(m0), "loss upper", up(D))

def rect(path):
    assert set(path)<=set("0123")
    lr=[]
    for a in (0,2):
        n=0
        d=1
        for c_ in map(int,path):
            if a<=c_<a+2:
                n=2*n+c_-a
                d*=2
        lr.extend((F(n,d),F(n+1,d)))
    i,j,l,r=lr
    return m0+i*(1-m0), m0+j*(1-m0), l*D, r*D

@cache
def row(dl):
    f=min((D-dl)/ell,f0)
    B=2*(D-dl+c*f+J*f*f)/(1-f)
    C=s-B
    h=1-c-3*B
    assert h>F(".93") and C>10*k
    def X(y):
        return (h+2*(c+B))/(h-2*y)
    dL=(h-(h+2*(c+B))/L)/2
    assert F(".05")<dL<h/2 and dL*(T-L)>k
    d0=next(y for j in range(1,501) if (y:=F(j,10000))*(T-X(y))>k)
    x1=X(d0)
    assert d0<dL and 1<x1<L and k<(T-x1)*d0
    assert C*h<F("1.235")*(C-2*k)*(h-2*d0)
    ratio=C*h/((C-2*k)*(h-2*d0))
    w=F(floor(250*lower(4*ratio/(ratio-1)**2)),500)
    assert W<=w<F("2.32")
    return x1,w

def geom(path,nl,nu):
    ml,mh,dl,dh=rect(path)
    x1,Wg=row(dl)
    I=ml/nu if nu else F(0)
    Y=H-k*(1-mh)
    E=Y-(T-x1)*dl
    if E<s*x0*I:
        return None
    d=min(dh,(Y-s*x0*I)/(T-x1)) or min(dh,D/10000)
    assert 0<3*d<ml and d<=D and ml>dmiss
    rho=ml**2-I-(E-s*x0*I)/(sigma*x0)
    assert rho>0
    kap=rho/ml
    A=ml/(ml-dmiss)
    e=ml**2/rho-1
    a=(E-s*x0*I)/(s*x0*rho)
    b=2*x1*d/((x1+x0)*s*rho)
    assert A*A<=F("3.6") and 0<e<=F(".14") and 0<=a<=e/4
    Q=kap*nl
    assert Q>2
    color=250<=Q<10**15
    w=Wg+(w3-W if color else 0)
    penalty=F(0)
    for p in range(2,4 if color else 3):
        delta=a+(p-1)*b
        assert 4*delta<F(".43")
        twice=1-root(1-4*(1+e)*delta-e*e)
        assert 0<twice<1
        penalty+=twice*upper(p)
    eps=(2 if color else 1)*(upper(Q)+w+1)/Q
    alpha=F(ceil(500*(w-eps)/lower(Q)),500)
    assert alpha>=0 and Wg/2>=(1+alpha)*upper(2)
    assert eps+alpha*lower(Q)>=w
    if color:
        assert alpha<=F(".5")
    lb=lower(s*kap)+w-eps-penalty
    curv=F(".56")*a
    step=(F(7,2)*b+curv*F(2,7))/10
    assert step>0
    bands=[]
    for i in range(10):
        t=min(F(2,7),i*step/(2*curv)) if curv else F(2,7)
        cap=b+t*(curv*t-i*step)
        if cap>=0:
            bands.append((i,a+(i+1)*step,cap))
    return A,e,a,b,upper(mh/d),alpha,lb,bands,color

@cache
def large(A2,e,alp,lam):
    P=3000
    assert A2<=F("3.6") and e<=F(".14")
    assert 0<=lam<=F(".4") and (1+lam)*F("1.10")*sigma<=1/(1+e)
    a,t,w,G=map(F,".93 .02 1.76 4.5".split())
    if lam:
        x=lam/(A2*(1+lam))
    else:
        assert alp<=F(".07") and (1+alp)*a<1
        x=t
    while x<F(1,2):
        y=min(F(1,2),x*F("1.15"))
        U=min(F(".57"),A2*y,y+3*e/2)
        factor=(1+lam)*(1-U)/(1+alp) if lam else a-U
        assert factor*lower(P)>upper(4/x)
        x=y
    if lam:
        return F(0)
    assert (a-A2*t)*lower(P)>50*upper(F(101,99))+upper(100)
    assert (a-A2*t)*lower(P)>1+t+upper(2/(t*t))/2
    assert (1-a)*upper(P)<lower(w) and G*w/P<t and a*lower(P)>1
    assert lower(G*G/2)/2>1+(1+A2*upper(P))*G*w/P
    return A2*G*G*2*a*upper(4)*w*w/((2*a-1)*P)

def read_groups():
    content=witnesses.read_bytes()
    print("trace SHA256",sha256(content).hexdigest())
    lines=iter(content.decode("utf-8-sig").splitlines())
    groups=[]
    for i in range(len(nend)-1):
        entries={}
        skips=0
        for line in lines:
            kind,sid,path,*tail=line.split()
            assert int(sid)==i
            if kind=="end":
                count,skip,bad,minval=map(int,[path,*tail[:3]])
                assert bad==0 and skips==skip and len(entries)==count+skip
                assert min(v for v,_ in entries.values() if v)==minval==entries[tail[3]][0]
                break
            assert kind in ("ok","skip") and path not in entries
            assert len(path)<=20 and set(path)<=set("0123")
            if kind=="skip":
                assert not tail
                skips+=1
                entries[path]=(0,[])
            else:
                hints=[tuple(map(int,s.split("/"))) for s in tail[1:]]
                assert all(len(h)==3 and min(h)>=0 for h in hints)
                assert int(tail[0])>0 and 1<=len(hints)<=10
                entries[path]=(int(tail[0]),hints)
        else:
            raise ValueError("incomplete partition")
        parents={}
        for path in entries:
            for j,v in enumerate(path):
                parents.setdefault(path[:j],set()).add(v)
        assert all(k not in entries and v in (set("01"),set("23")) for k,v in parents.items())
        assert sum(F(1,2**len(path)) for path in entries)==1
        groups.append(entries)
    assert list(lines)==["PASS 19"]
    return groups

def tasks():
    global_inequalities()
    groups=read_groups()
    counts=[0,0,0]
    cells=[]
    for i,group in enumerate(groups):
        lo,hi=nend[i:i+2]
        for path,(raw,hints) in group.items():
            geo=geom(path,lo,hi)
            if geo is None:
                assert not raw and not hints
                counts[0]+=1
                continue
            assert raw
            A,e,a,b,ent,alpha,lb,bands,color=geo
            counts[1+int(color)]+=1
            assert len(hints)==len(bands)
            for mult in sorted({h[0] for h in hints}):
                lam=F(mult,1000)
                assert bool(lam)==bool(hi)
                tail=large(F(ceil(20*A*A),20),F(ceil(100*e),100),alpha,lam)
                right=lb-tail-(lam*upper(hi/s) if hi else 0)
                ctr=[]
                for (j,h,cap),(ell_,xi,psi) in zip(bands,hints):
                    if ell_==mult:
                        ctr.append((j,xi,psi,up(h),up(ent*xi/1000+cap*psi)))
                cells.append((raw,i,path,mult,down(right),up(1+alpha),
                              up(A),up(e),up(a),up(b),ctr))
    print("geometry OK, skipped/plain/color", counts, "lambda requests",len(cells),flush=True)
    return sorted(cells,key=lambda t:(t[5],t[0]))

def frames():
    # Round t,u on the same rational boxes, use independently enclosed logs.
    odds=[]
    for j in range(1,217):
        d=F(j,24)
        y=F(1)
        z=F(0)
        for i in range(1,41):
            y=y*d/i
            z+=y
        odds.append(-lower(z))
    step=10**8
    i=0
    while i<step//2:
        j=min(step//2,ceil(F(25*i,24))) if i else step//2000
        for k in range(10):
            a,b=i*10,j*10
            c,d=10*(i*k//10),10*((j*(k+1)+9)//10)
            assert c*10<=a*k and d*10>=b*(k+1) and c<=a and d<=b
            x,y,z=a+b,c+d,2*scale-a-b-c-d
            assert min(x,y,z)>0
            # tangent at (x,y)/(2*scale); include slope errors with nonnegative factors
            c0=upper(F(2*scale,z))
            t=upper(F(z,x))
            u=upper(F(z,y))
            vals=[]
            for o in odds:
                p,q=up(t+o),up(u+o)
                vals.append(up(c0)-((-max(a*p,b*p)-max(c*q,d*q))//scale))
            yield a,b,c,d,*vals
        i=j

def solve(tasks, binary):
    ps=[True]*3001
    for i in range(2,55):
        for v in range(i*i,len(ps),i):ps[v]=False
    primes=[p for p in range(2,len(ps)) if ps[p]]
    assert len(primes)==430 and up(log2)>693147180
    f=list(frames())
    assert len(f)==1710
    print('finite table',len(f),'boxes',len(primes),'primes',flush=True)
    scores={}
    with Popen([str(binary)],text=True,stdin=PIPE,stdout=PIPE) as child:
        out=child.stdin
        print(scale,len(f),len(primes),file=out)
        for p in primes:
            print(p,down(lower(p)),file=out)
        for line in f:
            print(*line,file=out)
        total=0
        for raw,i,path,L,lb,beta,A,e,a,b,coeff in tasks:
            print(beta,A,e,a,b,L*(scale//1000),len(coeff),file=out)
            for j,x,y,h,q in coeff:
                print(x,y,h,q,file=out)
            out.flush()
            row=child.stdout.readline().split()
            assert len(row)==len(coeff),row
            for (j,x,y,h,q),cost in zip(coeff,map(int,row)):
                net = lb-cost
                result=(net,path,j,L,x,y,lb,q,cost,raw)
                assert net>0,(i,result)
                scores.setdefault(i,[]).append(result)
            total+=1
            if total%1000==0:
                print('checked',total,'lambda cells',flush=True)
        print(0,file=out,flush=True)
        assert child.wait()==0
    print('scale',scale,'columns: range, bands, min_slack, path, h_index, 1000lambda, 1000xi, psi, lower_after_tail, budget, upper, trace_slack_x1e8')
    for i,group in sorted(scores.items()):
        print(i,len(group),*min(group))
    print('PASS',len(scores),'ranges,',sum(map(len,scores.values())),'bands, minimum',min(min(g) for g in scores.values())[0],'units')

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--input",type=Path,default=witnesses)
    parser.add_argument("--tight",action="store_true")
    parser.add_argument("--parts",type=int,default=1)
    parser.add_argument("--part",type=int,default=0)
    parser.add_argument("--program",type=Path,default=here/("bound.exe" if sys.platform=="win32" else "bound"))
    args=parser.parse_args()
    witnesses=args.input
    assert 0<=args.part<args.parts
    cells=tasks()
    if args.tight:
        tiny=min(x[0] for x in cells)
        cells=[x for x in cells if x[0]==tiny]
    else:
        cells=[x for x in cells if x[1]%args.parts==args.part]
    assert cells
    solve(cells,args.program.resolve())
