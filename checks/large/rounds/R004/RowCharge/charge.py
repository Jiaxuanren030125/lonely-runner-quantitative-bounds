"""Certificate for weighted row tests and signed valuation cuts (0.505).
Run charge.py with a compiled charge.c and an optional worker count.
Uses only Python's standard library. Run from a file, with assertions on."""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import isqrt, floor, ceil
from functools import cache
from multiprocessing import Pool
from contextlib import redirect_stdout
from io import StringIO
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE.parent))
from Denominator.check import Tails,hi,lo,up,down,S,tail_bound
if not __debug__: raise RuntimeError("Restore assertions")
s,T,L,k,r,f0,gamma=map(F,("1.010","2.31","1.80",".081","1.27",".09",".29"))
c=s-1
D=2*c/(s*r)+F("1e-6")
H=c+T*D
J=s*(1/r-F(1,2))/2
ell=s/2*(1-1/L)*(1-f0)-c-J*f0
sig=s*(1-9*r/16)
x0=(s-2*k)/(1-c)
A=1/(1-gamma)
R0=F("1.137")
R1=F("1.15")
@cache
def width(b):
    f=min(f0,(1-b)*D/ell)
    B=2/r*((1-b)*D+c*f+J*f*f)/(1-f)
    C=s-r*B
    h=1-c-(2+r)*B
    def X(t): return 1+2*(c+B+t)/(h-2*t)
    d0=next(F(i,1000) for i in range(1,86) if F(i,1000)*(T-X(F(i,1000)))>k)
    dL=(h-(h+2*(c+B))/L)/2
    assert 0<d0<dL<h/2 and dL*(T-L)>k and X(d0)<L
    w=1/((1-2*k/C)*(1-2*d0/h))-1
    assert 0<w<F('.481') and 1+w<2/r and C>2*k
    sig0=s/2*(1-(9*r/8-1)*(1+w))
    assert 0<sig0<min(sig,F('.26')*s)
    return C,d0,X(d0),w,sig0
def basics():
    assert 2/r>F(3,2) and 2/r<L<T
    assert f0*ell>D+F("1e-6") and k<(T-2/r)*ell-(2/r-1)*c-2*J*f0/r
    assert (1-x0)*(1+r/2)<1 and 1-H/k>F('.43')
    C,d0,x1,w,sig0=width(F(0))
    assert d0==F('.084') and F('.4')<w<F('.481')
    g=r*(1+w)/(2+w)
    l=r-g
    assert g*F(11,9)<1 and l>F(1,2) and R0*(1+g)<2
    f=lambda h,t:1/t-(t-1)/(h*t*t)
    assert f(g,R0)<F('.74') and 1-F('.74')>sig0/s
    assert 1-F('.74')>width(F(1))[-1]/s
    assert f(r/2,R0)<9*r/16
    assert g/l<2 and R1-1<F(1,4)
    assert 2/R1-1/(g*R1*R1)+f(l,R0)<9*r/8
    assert g+f(l,R1)<9*r/8
    assert (R1-1)*g*g<l*l
    assert R0*hi(R0)<F("1.10")*(R0-1) and F("1.1")*sig<1/F("1.3")
    assert A*A<2
    assert (F(".997")-F(".68"))*lo(3000)>hi(F(4,1)/F(".34"))
    assert (F(".997")-F(".04"))*lo(3000)>hi(200)
    assert F(".997")-F(".04")>F(".797")
    assert F(".32")>F("1.003")*F(".29") and F("1.003")*hi((1+F(".83"))/(1-F(".83")))<3
    assert F(".29")*lo(2)>hi(F(100,83))
    assert (R0-1)*(R1/R0)**2<R1-1
    print("Geometry",s,r,k,L,T,f0,gamma,R0,flush=True)
    tail_bound()

# Trapezoidal rule on a convex integrand; exponentials are rounded up.
@cache
def area(C,z,v,sg):
    n=16;Q=10**15
    a=F(1)+v*z/(n*2**20)
    t=ceil(Q/a)
    for _ in range(20):t=(t*t+Q-1)//Q
    u=Q
    terms=0
    for i in range(n+1):
        terms+=(1 if i in (0,n) else 2)*ceil(u/(C-sg*2*z*i/n))
        u=(u*t+Q-1)//Q
    return F(ceil(terms*z/n),Q)
@cache
def weights(b):
    C,d0,x1,w,sig0=width(b)
    prices=(0,3,6,9,12,15,18,21,24,27,30,35,40,50,60,75,90)
    out=[]
    for lp in prices:
        for ln in prices:
            W=area(C,k,lp,1)+area(C,x1*d0,ln,-1)
            assert W>F('.04')
            out.append((down(lo(s/W)),lp,ln))
    return out
def sqrtlo(x):
    return F(isqrt(floor(x*10**20)),10**10)

class Test(Tails):
    def assess(self,m,mmax,e,a,b,d,kap,x1,sig0):
        # A<2. Upper bounds are at right endpoints of the signed bins.
        dm=min(gamma*m, k/(sig0*x0))
        W=(1+x0/x1)/2
        self.send(up(hi(mmax/d)),up(A*A),up(e),up(a),up(b*x0/(x1*W)))
        eb=dm*sig0*x0
        assert eb<=k and 0<e<=F(".3")
        for l,h in self.grid:
            u=A*A*h/(1+2*(A-1)*h)
            if 2*h>=e:
                u=min(u,(h+e/2)**2/((1+e)*h))
            assert 0<u<=F('.68')
            delta=max(0,l*(1-u),(min(l*(1-l),h*(1-h))-e*e/4)/(1+e))
            q=m*max((1-h)/(1+e),1-A*h)
            z=q-dm
            need=max(1,1+l*(s*W*z-W*k/x0)/((1+e)*d))
            if s*W*z>W*k/x0:
                need=max(need,1+(T-x1)*min(s*W*q/k,(s*W*z-W*eb/x0)/(k-eb) if eb<k else s*W*q/k))
            B=d/(s*W*kap)
            ps=delta-k*A*h/(s*x0*m)
            self.send(up(u),min(3001,ceil(need)),down(delta),max(0,down(ps-B)))
        self.p.stdin.flush()
        top,lam=map(int,self.p.stdout.readline().split())
        return top,lam

def cell(i,j,h,di,dj,dh):
    z1,z2=F(i,di),F(i+1,di)
    b1,b2=F(j,dj),F(j+1,dj)
    t1,t2=F(h,dh),F(h+1,dh)
    M=1-H*(1-z1)/k
    Mtop=1-H*(1-z2)/k
    C,d0,x1,w,sig0=width(b1)
    def border(b): return k-H+(T-x1)*D*b
    B0=border(b1)
    if k*Mtop<=B0:return None
    mid=lambda x:max(M,min(x,Mtop))
    q=mid(2*B0/k)
    z=(k*q-B0)/(sig*x0*q*q)
    assert 0<z<gamma
    den=lambda t:1-z*(1+(1/gamma-1)*t)
    eps=lambda t:(1-t)*z/den(t)
    def square(b,t):
        v=t/(gamma*sig*x0)
        mu=mid(k*v/2)
        return mu*mu-(k*mu-border(b))*v
    m=sqrtlo(square(b1,t2))
    kap=m/(1+eps(t2))
    e=eps(t1)
    if e>F('.3') or kap<=F('.10') or m<=3*D:return -1,
    theta=max(D*j/sqrtlo(square(j,t2)) for j in (b1,b2))
    theta=min(theta, (k*Mtop-k+H)/((T-x1)*m))
    assert 0<theta<F(1,3)
    a=max(sig*z*(1-t*sig0/(2*sig))/(s*den(t)) for t in (t1,t2))
    b=x1*theta/(s*x0*kap)
    if a>=1 or b>=1:return -1,
    p1=up((k-B0/Mtop)*(1+e)*max((1-t*sig0/(2*sig))/sqrtlo(1-z*t/gamma) for t in (t1,t2)))
    p2=up(x1*theta*(1+e))
    rhs,lp,ln=max([(down(lo(s/hi(1+w))),0,0)]+[(w0-p*p1-q*p2,p,q) for w0,p,q in weights(b1)])
    lower=down(lo(kap))+rhs
    tail=up(A*A*F(".0076"))
    upper,price=test.assess(m,1,e,a,b,theta,kap,x1,sig0)
    return lower-upper-tail,price,lp,ln,lower,upper,tail

def prepare(exe,rate,depth):
    global test,LIMIT
    LIMIT=depth
    with redirect_stdout(StringIO()):
        test=Test(exe,F(rate))
    from multiprocessing.util import Finalize
    Finalize(None,test.close,exitpriority=1)

def one(task):
    stack=[task];rows=[];count=0;empty=0
    while stack:
        i,j,h,di,dj,dh=stack.pop()
        ans=cell(i,j,h,di,dj,dh)
        count+=1
        if ans is None:
            empty+=1
            continue
        if ans[0]>1000000:
            rows.append((i,j,h,di,dj,dh,*ans))
        elif max(di,dj,dh)>=LIMIT:
            rows.append((i,j,h,di,dj,dh,*ans))
        else:
            if 3*di<=2*dj and di<=dh*2:
                stack.extend((2*i+q,j,h,di*2,dj,dh) for q in (0,1))
            elif dj<=dh*3:
                stack.extend((i,2*j+q,h,di,dj*2,dh) for q in (0,1))
            else:
                stack.extend((i,j,2*h+q,di,dj,dh*2) for q in (0,1))
    return count,empty,rows

def run(exe,workers):
    basics()
    tasks=[(i,j,h,12,12,4) for j in range(12) for i in range(12) for h in range(4)]
    print('i j h di dj dh margin price lp ln lower upper tail')
    overall=None
    for rate,depth in [('.042',192),('.021',768)]:
        if not tasks: break
        print('PASSING TO GRID',rate,'depth',depth,'boxes',len(tasks),flush=True)
        count=empty=size=0
        pending=[]
        pool=Pool(workers,initializer=prepare,initargs=(exe,rate,depth))
        try:
            for it,(num,drop,rows) in enumerate(pool.imap(one,tasks)):
                count+=num;empty+=drop
                for row in rows:
                    print(*row)
                    size+=1
                    if row[6]<=1000000:
                        pending.append(row[:6])
                    elif overall is None or row[6]<overall[6]:
                        overall=row
                if it%48==47:
                    print('PROGRESS',it+1,count,empty,size,len(pending),overall,flush=True)
        finally:
            pool.close();pool.join()
        assert count==len(tasks)+2*(count-empty-size)
        print("total counted empty tested unresolved",count,empty,size,len(pending))
        tasks=pending
    print("minimum accepted",overall)
    assert not tasks and overall is not None
    print("PASS")
if __name__=='__main__':
    run(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 4)
