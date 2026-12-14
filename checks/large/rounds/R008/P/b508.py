"""Paired test and shell-entropy certificate. Python 3.10+, assertions on.
Pass the executable built from ../../R004/RowCharge/charge.c, then worker count.
Only integer and Fraction operations participate in the bounds.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from math import ceil, floor, isqrt
from contextlib import redirect_stdout
from io import StringIO
from multiprocessing import Pool
import sys
if not __debug__:
    raise RuntimeError("restore assertions")
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE.parents[1]/'R004'/'RowCharge'))
from charge import up,down,S,hi,lo,tail_bound,sqrtlo

s,T,L,k,r,f0,gamma,R0,sig=map(F,('1.016','2.70','2.21','.104','1','.071','.37','1.20','.254'))
c=s-1
D=c/s+F('1e-6')
H=c+T*D
J=s*(1/r-F(1,2))/2
ell=s/2*(1-1/L)*(1-f0)-c-J*f0
x0=(s-2*k)/(1-c)
A=1/(1-gamma)
tail=up(A*A*F('.0076'))
from charge import Tails

class Test(Tails):
    def assess(self,m,mmax,e,a,b,d,kap,x1,sig0):
        # A<2. Upper bounds are at right endpoints of the signed bins.
        dm=min(gamma*m, k/(sig0*x0))
        W=(1+x0/x1)/2
        self.send(up(hi(mmax/d)),up(A*A),up(e),up(a),up(b*x0/(x1*W)))
        eb=dm*sig0*x0
        assert eb<=k and 0<e<=F(".4")
        for l,h in self.grid:
            u=A*A*h/(1+2*(A-1)*h)
            if 2*h>=e:
                u=min(u,(h+e/2)**2/((1+e)*h))
            assert 0<u<=F('.70')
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


@cache
def width(b):
    f=min(f0,(1-b)*D/ell)
    B=2/r*((1-b)*D+c*f+J*f*f)/(1-f)
    C=s-r*B
    h=1-c-(2+r)*B
    def X(t): return 1+2*(c+B+t)/(h-2*t)
    d0=next(F(i,1000) for i in range(1,110) if F(i,1000)*(T-X(F(i,1000)))>k)
    dL=(h-(h+2*(c+B))/L)/2
    assert 0<d0<dL<h/2 and dL*(T-L)>k and X(d0)<L
    w=1/((1-2*k/C)*(1-2*d0/h))
    assert 1<w<3 and C>2*k
    sig0=F('.25')
    return C,d0,X(d0),w,sig0

def basics():
    assert 2/r<L<T and r==1
    assert f0*ell>D+F('1e-6') and k<(T-2/r)*ell-(2/r-1)*c-2*J*f0/r
    assert (1-x0)*(1+r/2)<1 and 1-H/k>F('.4')
    C,d0,x1,w,sig0=width(F(0))
    assert 1<w<F('1.6') and d0<F('.1') and R0*(1+w/(1+w))<2
    assert sig<=s/4 and sig0<=s*F('.25')
    z=k*k/(4*(k-H)*sig*x0)
    assert 0<z<gamma and z/(1-z)<F('.4')
    assert A*A<F('2.53')
    assert (F('.997')-F('.506'))*lo(3000)>hi(20)
    assert (F('.997')-F('.0506'))*lo(3000)>hi(200)
    assert F('.50')**2<F('.60')*F('1.40')*F('.30')
    assert F('.60')**2<F('.65')*F('1.40')*F('.40')
    assert (F('.997')-F('.65'))*lo(3000)>hi(F(4,1)/F('.30'))
    assert (F('.997')-F('.60'))*lo(3000)>hi(20)
    assert (F('.997')-F('.70'))*lo(3000)>hi(F(4,1)/F('.4'))
    assert (F('.997')-F('.051'))*lo(3000)>hi(200)
    assert F('.997')-F('.051')>F('.797')
    assert F('.30')>F('1.003')*F('.29') and F('1.003')*hi((1+F('.83'))/(1-F('.83')))<3
    assert F('.29')*lo(2)>hi(F(100,83))
    print('Coefficients',s,r,k,L,T,f0,gamma,R0,sig,flush=True)
    print('Bounds',d0,up(w),down(sig0),up(z),flush=True)
    tail_bound()

RATES=(5,8,11,14,17,20,23,26,29,32,36,40,45,51,58,66,75,85,98,112,130,155,190,240,360,500)
def loss(x):
    # Lower bound on the mean two-direction relative saving.
    if x<=1:
        return min(F(1,2),(1-x)*(2+x)/(x*(2-x)))
    return 1-1/x**2

@cache
def areas():
    # Upper rectangles using the end nearer 1, then (1+y/2**22)**(-2**22).
    # Round upwards to multiples of 10**-16 after the division and every square.
    N=4000
    assert (N*R0).denominator==1
    grid=[loss(F(i,N)) for i in range(N//2+1,N+1)]
    grid.extend(loss(F(i,N)) for i in range(N,int(N*R0)))
    q=10**16
    out=[]
    for rate in RATES:
        total=0
        for u in grid:
            a=ceil(q/(1+rate*u/2**22))
            for j in range(22):
                a=(a*a+q-1)//q
            total+=a
        out.append((rate,down(lo(s*q*N/(2*total)))))
    return out

def box(cell):
    i,j,h,u,di,dj,dh,du=cell
    z1,z2=F(i,di),F(i+1,di)
    b1,b2=F(j,dj),F(j+1,dj)
    t1,t2=F(h,dh),F(h+1,dh)
    e1,e2=F(2*u,5*du),F(2*(u+1),5*du)
    M=1-H*(1-z1)/k
    Mtop=1-H*(1-z2)/k
    C,d0,x1,w,sig0=width(b1)
    def border(b): return k-H+(T-x1)*D*b
    B0=border(b1)
    if k*Mtop<=B0:
        return None
    mid=lambda x:max(M,min(x,Mtop))
    q=mid(2*B0/k)
    z=(k*q-B0)/(sig*x0*q*q)
    assert 0<z<gamma
    def frac(t):return (1-t)*z/(1-z*t/gamma)
    f=frac(t1)
    e=min(e2,f/(1-f))
    if e<e1:
        return None
    assert 0<e<=F('.4')
    v=t2/(gamma*sig*x0)
    mu=mid(k*v/2)
    def mlo(b):
        return sqrtlo(mu*mu-(k*mu-border(b))*v)
    m=mlo(b1)
    kap=m/(1+e)
    assert kap>F('.10') and m>3*D
    theta=max(D*j/mlo(j) for j in (b1,b2))
    theta=min(theta, (k*Mtop-k+H)/((T-x1)*m))
    assert 0<theta<F(1,3)
    omega=F('.25')
    a=sig*z*(1+e)/s*max((1-t*omega*s/(2*sig))/(1-z*t/gamma) for t in (t1,t2))-omega*e1/2
    b=x1*theta/(s*x0*kap)
    assert 0<=a<1 and 0<b<1
    eloss=sig/s*(f*(1+e1)-e1)
    assert 0<=eloss<1
    rhs,rate=max((price-rate*up(eloss),rate) for rate,price in AREA)
    lower=down(lo(kap))+rhs
    upper,price=TEST.assess(m,1,e,a,b,theta,kap,x1,sig0)
    return lower-upper-tail,price,rate,lower,upper,tail

def prepare(exe,rate,area,depth):
    global TEST,LIMIT,AREA
    LIMIT=depth;AREA=area
    with redirect_stdout(StringIO()):
        TEST=Test(exe,F(rate))
    from multiprocessing.util import Finalize
    Finalize(None,TEST.close,exitpriority=1)

def split(cell):
    i,j,h,u,di,dj,dh,du=cell
    idx=min(range(4),key=lambda a: cell[4+a]*[6,4,8,6][a])
    for b in (0,1):
        nxt=list(cell)
        nxt[idx]=2*nxt[idx]+b
        nxt[idx+4]*=2
        yield tuple(nxt)

def one(cell):
    stack=[cell];rows=[];count=empty=0
    while stack:
        cell=stack.pop()
        ans=box(cell)
        count+=1
        if ans is None:
            empty+=1
            continue
        if ans[0]>1000000 or max(cell[4:])>=LIMIT:
            rows.append((*cell,*ans))
        else:
            stack.extend(split(cell))
    return count,empty,rows

def run(exe,workers):
    basics()
    area=areas()
    print('Areas',area,flush=True)
    tasks=[(i,j,h,u,6,8,4,4) for j in range(8) for i in range(6) for h in range(4) for u in range(4)]
    print('i j h u di dj dh du margin price rate lower upper tail')
    overall=None
    for rate,depth in [('.055',32),('.035',64),('.022',128)]:
        if not tasks:break
        print('Grid',rate,'depth',depth,'boxes',len(tasks),flush=True)
        count=empty=size=0
        pending=[]
        with Pool(workers,initializer=prepare,initargs=(exe,rate,area,depth)) as pool:
            for it,(num,drop,rows) in enumerate(pool.imap(one,tasks)):
                count+=num;empty+=drop
                for row in rows:
                    print(*row)
                    size+=1
                    if row[8]<=1000000:
                        pending.append(row[:8])
                    elif overall is None or row[8]<overall[8]:
                        overall=row
                if it%128==127:
                    print('Progress',it+1,count,empty,size,len(pending),overall,flush=True)
            pool.close()
            pool.join()
        assert count==len(tasks)+2*(count-empty-size)
        print('Summary',count,empty,size,len(pending),flush=True)
        tasks=pending
    print('Minimum',overall)
    assert not tasks and overall is not None
    print('PASS')

if __name__=='__main__':
    if sys.argv[1]=='check':
        basics()
        print(areas())
    else:
        run(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 6)
