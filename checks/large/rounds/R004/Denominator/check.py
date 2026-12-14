"""Signed valuation certificate for the weighted denominator increment.
Uses only the independent log intervals from EntropyReview and tails.c."""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from math import ceil,floor,factorial
from subprocess import Popen, PIPE
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'EntropyReview'))
from independent import lo,hi
if not __debug__: raise RuntimeError("Assertions required")
S,M,N=10**9,32,288
P=3000
def up(y):return ceil(S*y)
def down(y):return floor(S*y)

def primes(n):
    ar=bytearray([1])*(n+1)
    for p in range(2,n+1):
        if ar[p]:
            yield p
            for j in range(p*p,n+1,p):
                ar[j]=0

def grid(rate):
    i=0
    while i<S//2:
        j=(S//10000 if i==0 else min(S//2,ceil((1+rate)*i)))
        yield F(i,S),F(j,S)
        i=j

def zgrid():
    z=1
    r=F("1.000000002")/sum(F(1,M**i*factorial(i)) for i in range(10))
    for j in range(1,N+1):
        z=F(ceil(z*r*10**13),10**13)
        assert 0<z<1 and lo(z)>=-F(j,M)
        yield z,hi(z/(1-z))

@cache
def entropy(x):
    return -x*lo(x)-(1-x)*lo(1-x)

class Tails:
    def send(self,*args):
        self.p.stdin.write(' '.join(map(str,args))+'\n')
    def __init__(self,exe,rate):
        self.p=Popen([str(Path(exe).resolve())],stdin=PIPE,stdout=PIPE,text=True,bufsize=65536)
        self.grid=list(grid(rate))
        self.prices=[0,2,4,6,8,10,12,15,18,21,25,29,34,40,46,53,60,68,77,87,98,110,125,140,160,180,200,230,260,300,350,400,500,600]
        self.send(S,M,N,len(self.grid)+1,len(self.prices))
        self.send(*self.prices)
        yy=[S]
        while yy[-1]<P*S:yy.append(min(P*S,yy[-1]*101//100))
        self.send(len(yy))
        for q in yy:
            y=F(q,S)
            self.send(q,max(0,down(y*lo(y)-y+1)),down((y-1)**2/2))
        for l,h in self.grid:self.send(down(l),up(h))
        self.send(*([0]*N))
        zs=list(zgrid())
        for l,h in self.grid:
            vals=[]
            for z,odds in zs:
                t=max(l,min(h,z))
                vals.append(up(entropy(t)+t*odds))
            self.send(*vals)
        ps=list(primes(P))
        assert len(ps)==430 and hi(P)<9
        for p in ps:
            self.send(p,down(lo(p)),down(lo(F(p,p-1))))
        self.p.stdin.flush()
        assert self.p.stdout.readline().strip()=='READY'
        print('Setup',len(self.grid),len(ps),len(zs),len(yy),len(self.prices),flush=True)

    def test(self,m,mmax,A,e,a,b,d,kap,x0,x1,T,k,sig0,dm):
        def U(t):
            V=A*A*t/(1+2*(A-1)*t)
            pe=2*e/(1+e) if A<=2 else A*A*e/(2*(A-1)*(1+e))
            if t<e/2:return V if A<=2 else min(V,pe)
            return min(V,max(pe,(t+e/2)**2/((1+e)*t)))
        restrictions=[]
        for i,(l,h) in enumerate(self.grid):
            u=U(h)
            assert 0<u<=F('.6')
            delta=max(0,l*(1-u),(min(l*(1-l),h*(1-h))-e*e/4)/(1+e))
            q=max(kap*(1-h),m*(1-A*h))
            # On a positive tail, the row test with x divisible by p is mandatory.
            need=1
            if q>dm+k/x0:
                need=1+(q*x0)*(T-x1)/(k*x1)
            need=max(need,1+kap*l*(x0*(q-dm)-k)/(x1*d))
            restrictions.append((up(u),min(P+1,ceil(need)),down(delta)))
        self.send(up(hi(mmax/d)),up(A*A),up(e),up(a),up(b))
        for vals in restrictions:self.send(*vals)
        self.p.stdin.flush()
        response=self.p.stdout.readline().strip()
        assert response
        u,lam=map(int,response.split())
        return F(u,S),lam

    def close(self):
        self.send(0)
        self.p.stdin.flush()
        assert self.p.wait()==0

@cache
def expo(v,z):
    if not v:return z
    y=floor((1-v*z/65536)*10**15)
    assert y>0
    for j in range(16):
        y=y*y//10**15
    return (1-F(y,10**15))/v

class Proof:
    def __init__(self):
        c,T,k,r,L=map(F,("0.008","2.3","0.065","1.2","1.85"))
        s=1+c;D=2*c/(s*r)+F(".000001")
        J=s*(1/r-F(1,2))/2
        f=F('.001')
        while f*(s/2*(1-1/L)*(1-f)-c-J*f)<=D and f<F('.3'): f+=F('.001')
        ell=s/2*(1-1/L)*(1-f)-c-J*f
        B=2/r*(D+c*f+J*f*f)/(1-f)
        C=s-r*B;h=1-c-2*(1+r/2)*B
        x0=(s-2*k)/(1-c)
        dL=(h-(h+2*(c+B))/L)/2
        d0=F('.001')
        while d0*(T-(1+2*(c+B+d0)/(h-2*d0)))<=k and d0<dL:d0+=F('.001')
        x1=1+2*(c+B+d0)/(h-2*d0)
        w=1/((1-2*k/C)*(1-2*d0/h))-1
        R0=F('1.186')
        sig=s*(1-9*r/16); sig0=s/2*(1-(9*r/8-1)*(1+w))
        H=c+T*D
        k0=(T-2/r)*ell-(2/r-1)*c-2*J*f/r
        kL=(T-L)*dL
        dm=k/(sig0*x0)
        assert 2/r<L<T and f*ell>D+F('1e-6') and ell>0
        assert f==F('.068') and d0==F('.062')
        assert 0<k<min(k0,kL) and d0<dL
        assert d0*(T-x1)>k and h>2*d0 and C>2*k
        assert 1-1/(1+r/2)<x0<1 and x1<L
        assert 0<w<F("0.336") and 1+w<2/r
        gmin=r/(2+w);gmax=r-gmin
        assert gmin>F(".51") and gmax<F(".69") and R0*(1+gmax)<2
        assert R0*hi(R0)<F("1.1")*(R0-1)
        assert 1/R0-(R0-1)/(R0**2*gmax)<F(".66")
        assert F("1.1")*sig<F(1,1)/F("1.2")
        assert 1-H/k>dm and (1-H/k)**2<10*(1-H/k-dm)**2
        print('Geometry PASS',c,T,k,L,f,d0,R0)
        self.par=s,c,r,D,T,k,f,ell,B,C,h,x0,d0,x1,w,R0,sig,sig0,H,dm
        self.weights=[]
        for lp in (0,5,10,15,20,25,30,40,50,70,90,130):
            for ln in (0,5,10,15,20,25,30,40,50,70,90,130):
                W=2*expo(lp,k)/(C-2*k)+2*expo(ln,x1*d0)/C
                self.weights.append((lo(s/W),lp,ln))
    def cell(self,a1,a2,b1,b2,tails):
        s,c,r,D,T,k,f,ell,B,C,h,x0,d0,x1,w,R0,sig,sig0,H,dm=self.par
        m=1-(1-a1)*H/k
        mmax=1-(1-a2)*H/k
        f=min(f,(D-b1*D)/ell)
        J=s*(1/r-F(1,2))/2
        B=2/r*(D-b1*D+c*f+J*f*f)/(1-f)
        h=1-c-2*(1+r/2)*B
        C=s-r*B
        previous=d0
        d0=F('.001')
        while d0*(T-(1+2*(c+B+d0)/(h-2*d0)))<=k:
            d0+=F('.001')
            assert d0<=previous
        x1=1+2*(c+B+d0)/(h-2*d0)
        w=1/((1-2*k/C)*(1-2*d0/h))-1
        sig0=s/2*(1-(9*r/8-1)*(1+w))
        dm=k/(sig0*x0)
        d=min(b2*D,a2*H/(T-x1))
        E=a2*H-b1*D*(T-x1)
        if E<=0:return None
        rho=m*m-E/(sig*x0)
        kap=rho/m
        e=m*m/rho-1
        A=m/(m-dm)
        Ea=E
        a=Ea/(x0*rho)
        b=x1*d/(x0*rho)
        assert E>0 and rho>0 and m>dm and A*A<=10 and w<F("0.336")
        if e>F(".2"): return (F(-1),)
        assert 0<d<=D<m and D*3<m and kap>F(".1")
        upper,lam=tails.test(m,mmax,A,e,a,b,d,kap,x0,x1,T,k,sig0,dm)
        base,lp,ln=max([(lo(s/hi(1+w)),0,0)]+[(z-(p*Ea+q*x1*d)/kap,p,q) for z,p,q in self.weights])
        lower=lo(kap)+base
        tail=A*A*F(".0076")
        return lower-upper-tail,lower,upper,tail,lam,lp,ln,e,A,kap,a,b,d

def tail_bound():
    alpha=F(".997")
    for a,b in [(F('.02'),F('.2')),(F('.039'),F('.39')),(F('.14'),F('.49')),
                (F('.28'),F('.60'))]:
        assert (alpha-b)*lo(P)>hi(4/a)
    assert F('2.16')**2<5 and F(10,12)/F('2.16')<F('.39')
    assert F('.797')*lo(P)>50*hi(F(101,99))+hi(100)
    assert F('.797')*lo(P)>F('1.02')+hi(5000)/2
    assert F('.003')*hi(P)<lo(F('1.025'))
    assert lo(F('4.5'))-hi(2)/2-1>F('4.5')*F('1.025')*(1+10*hi(P))/P
    assert alpha*lo(P)>1 and F('4.5')*F('1.025')/P<F('.02')
    m=100000
    assert F('.006')*hi(m)<lo(F('1.072'))
    total=sum(ceil(10**16*hi(p)/p**2) for p in primes(m) if p>P)
    cost=F('4.5')**2*F('1.072')*(F(total,10**16)+F(1994,994)*hi(4)/m)
    assert cost<F('.0076')
    print("Large-prime coefficient <=",up(cost),"/",S)

def run(exe):
    proof=Proof()
    tail_bound()
    t=Tails(exe,F('.057'))
    best=[]; counts=[0]*4
    print("i j depth lam lp ln floor(lower) ceil(finite) ceil(tail) floor(slack)")
    def step(i,j,h):
        counts[0]+=1
        u,v=12<<h,10<<h
        res=proof.cell(F(i,u),F(i+1,u),F(j,v),F(j+1,v),t)
        if res is None:
            counts[1]+=1
            return
        margin=res[0]
        if margin>F('.001'):
            counts[2]+=1
            _,lower,upper,tail,lam,lp,ln,*_=res
            best.append((down(margin),i,j,h))
            print(i,j,h,lam,lp,ln,down(lower),up(upper),up(tail),down(margin),flush=True)
        elif h<5:
            for a in range(2):
                for b in range(2):
                    step(2*i+a,2*j+b,h+1)
        else:
            counts[3]+=1
            print('UNRESOLVED',i,j,h,down(margin),flush=True)
    for i in range(12):
        for j in range(10):
            step(i,j,0)
    t.close()
    print("total empty accepted unresolved",*counts)
    print("minimum",min(best),"max depth",max(x[-1] for x in best))
    assert min(best)[0]>10**6 and counts[-1]==0
    assert counts[0]==120+4*(counts[0]-sum(counts[1:]))
    print("PASS",S)

if __name__=='__main__':
    run(sys.argv[1])
