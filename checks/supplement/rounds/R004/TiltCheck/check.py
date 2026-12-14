"""Replay TiltReview/certificate.txt from rational bounds. No project imports.
Build bound.c in this directory. Pass --tight for the tightest cell alone."""
from pathlib import Path
from math import isqrt, ceil, floor
from fractions import Fraction as R
from functools import cache
from hashlib import sha256
from subprocess import Popen, PIPE
import sys

if not __debug__:
    raise RuntimeError('assertions must be enabled')
here = Path(__file__).resolve().parent
witnesses = here.parent / 'TiltReview' / 'certificate.txt'
scale = 10**9
radix = 10**21
nend = [201, 300, 470, 800, 1600, 4000, 13000, 52000, 250000, 1500000,
        10**7, 10**8, 10**9, 10**10, 10**11, 10**12, 10**13, 10**15, None]
c, r, D, L, T, k, f0, W = map(R, '.005 1.2 .00830 1.8 2.2 .050 .043 2.22'.split())
s = 1+c
H = c + T*D
K = s*(1+1/r)
J = s*(1/r-R(1,2))/2
ell = s*(1-1/L)*(1-f0)/2-c-J*f0
x0 = (s-2*k)/(1-c)
sigma = s*(1-9*r/16)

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
    return R(result,radix)

log2 = series(2,1)
assert 2*9*radix < 8*49*3**49
@cache
def lower(x):
    assert isinstance(x,(R,int)) and x > 0
    if x < 1:
        return -upper(1/x)
    a,b = x.numerator, x.denominator
    h = a.bit_length()-b.bit_length()
    h -= int(a < b << h)
    return h*log2+series(a,b<<h)
@cache
def upper(x):
    assert isinstance(x,(R,int)) and x > 0
    if x < 1:
        return -lower(1/x)
    return lower(x)+R(25*(1+x.numerator.bit_length()-x.denominator.bit_length()),radix)

def root(x,gran=10**13):
    return R(isqrt(floor(x*gran*gran)),gran)
def numerics():
    g = R(1,10**12)
    gamma = R('0.9995')
    assert (2+r)*s < 4
    assert min(s,2-s)/2 > 90*(c+2*g)
    assert s*(1-(4*s/90)**2/6) > 200*(c+2*g)
    cost = 2*((c+g)/gamma+g+3*(2+r)*g*upper(1/g)/(r*(1-gamma)))/(r*s)
    assert cost < D
    assert r*L/2>1 and T>L and (1-x0)*(1+r/2)<1
    assert ell>0 and D>0 and H<k
    for f in [f0,f0+R(1,201)]:
        assert f*(s*(1-1/L)*(1-f)/2-c-J*f)>D
    assert k+(2/r-1)*c+2*J*f0/r < (T-2/r)*ell
    lo=r/R('2.24')
    hi=r-lo
    assert R(1,2)<lo<hi<R(2,3) and (1+hi)*r<2
    assert lo*r>R(4,9) and 9*(lo*r)**2/8-lo*r+r-1>0
    assert r*upper(r)<R('1.1')*(r-1)
    assert lower(4*R('1.24')/R('.24')**2)>2*W and W>2
    assert lower(4)>1+R(2,7) and down(log2)>=693147180
    # Check exact E4 thresholds, refinement, and separation for primes < 13
    table=[('.25','.75','1.15'),('.21','.80','1.10'),
           ('.16','.825','1.075'),('.13','.85','1.06')]
    prev=None
    for row in table:
        a,x,y=map(R,row)
        assert (1/x-1)*(3/(2*x)-1)>a
        assert (1-1/y)*(1+3/(2*y))>a
        if prev:
            assert (prev-1+R(1,13))/3<a
        else:
            assert 1+3/(2*y)>2
            assert min(R(7,3),R(11,5),R(13,7),R(17,11))>y/x
        prev=y/x
    assert prev<R(5,4)
    assert 2*(R(19,8)-R(25,16))>R(5,4)-R(3,8)
    print('S1 upper x 1e12:', ceil(cost*10**12), 'ell lower x 1e9:', down(ell))

def rect(path):
    # two dyadic fractions with coordinates recombined from the path
    assert set(path)<=set('0123')
    axes = [''.join(str(int(x)%2) for x in path if x in group) for group in ('01','23')]
    l,m = (R(int('0'+a,2),2**len(a)) for a in axes)
    h,j = (x+R(1,2**len(a)) for x,a in zip((l,m),axes))
    return 1-(1-l)*H/k,1-(1-h)*H/k,D*m,D*j

def read():
    chunks = witnesses.read_bytes()
    print('trace SHA256',sha256(chunks).hexdigest())
    groups = [{} for _ in nend[:-1]]
    records = []
    for line in chunks.decode('utf8').splitlines():
        words = line.split()
        if words[0] in ('ok','skip'):
            n = int(words[1]); path = words[2]
            assert n==len(records) and path not in groups[n]
            if words[0]=='ok':
                raw = int(words[3])
                hints = [tuple(map(int,item.split('/'))) for item in words[4:]]
                assert raw>0 and 1<=len(hints)<=9
                assert all(len(h)==3 and min(h)>=0 for h in hints)
            else:
                assert len(words)==3
                raw,hints = 0,[]
            groups[n][path] = raw,hints
        elif words[0]=='end':
            n,keep,skip,unresolved,margin = map(int,words[1:6])
            assert n==len(records) and unresolved==0
            entries = [(d,p) for p,(d,_) in groups[n].items() if d]
            assert keep==len(entries) and skip==len(groups[n])-keep
            assert min(entries)==(margin,words[6])
            records.append((keep,skip,margin))
        else:
            assert words==['PASS',str(len(groups))]
    assert len(records)==len(groups)
    # bottom-up reduction: every pair of siblings must tile a full rectangle
    for group in groups:
        nodes=set(group)
        while nodes!={''}:
            w=max(nodes,key=len)
            assert w and w[:-1] not in nodes
            nodes.remove(w)
            nodes.remove(w[:-1]+str(int(w[-1])^1))
            nodes.add(w[:-1])
    print('coverage',len(groups),'ranges,',sum(p for p,_,_ in records),'kept,',
          sum(p for _,p,_ in records),'omitted,',sum(len(v) for g in groups for _,v in g.values()),'bands')
    return groups

@cache
def position(dl):
    f = min((D-dl)/ell,f0)
    B = 2*(D-dl+c*f+J*f*f)/(r*(1-f))
    h = 1-c-(2+r)*B
    C = s-r*B
    assert C>10*k and h>R('0.94')
    def X(u):
        return (h+2*(c+B))/(h-2*u)
    dL = (h-(h+2*(c+B))/L)/2
    assert R('.05')<dL<h/2 and dL*(T-L)>k
    d0 = next(d for i in range(400,501) if (d:=R(i,10000))*(T-X(d))>k)
    x1 = X(d0)
    ratio = C*h/((C-2*k)*(h-2*d0))
    assert 0<d0<=R('.05') and 1<x1<L and 1<ratio<R('1.24')
    rate = max(K*x1/ell,3*s*(L+x1)/h)/x0
    missing = k/(s*x0*(1-(9*r/8-1)*ratio)/2)
    return x1,rate,missing

def graph(path,nl,nu):
    ml,mh,dl,dh = rect(path)
    x1,rate,missing = position(dl)
    I = ml/nu if nu else R(0)
    Y = H-k*(1-mh)
    E = Y-(T-x1)*dl
    if E<s*x0*I:
        return None
    d = min(dh,(Y-s*x0*I)/(T-x1))
    if not d:
        d = min(dh,D/10000)
    assert 0<3*d<ml and d<=D and ml>missing
    rho = ml**2-I-(E-s*x0*I)/(sigma*x0)
    assert rho>0
    kap = rho/ml
    A = ml/(ml-missing)
    e = ml**2/rho-1
    a = (E-s*x0*I)/(x0*rho)
    b = x1*d/(x0*rho)
    R0 = (D-dl)*rate/kap
    assert A*A<=R('2.7') and 0<e<=R('.1') and 0<=a<=sigma*e
    assert 2*(a+b)<R('.225')
    tau = (1-root(1-4*(1+e)*(a+b)-e*e))/2
    assert 0<tau<R('.5')
    Q = kap*nl
    assert Q>2
    eps = (upper(Q)+W+1)/Q
    alpha = R(ceil(500*(W-eps)/lower(Q)),500)
    assert alpha>=0 and W/2>=(1+alpha)*upper(2)
    floor10 = lower(s*kap)+W-eps-2*tau*upper(2)
    # Use 9 equal subintervals, and the original 1e-8 lattice to identify
    # omissions in the trace. No derivative assumption is required.
    def budget(x):
        return b+(a*x+R0*x*x/2)/(1-x)
    width = (4*budget(R(1,4))-a)/9
    assert width>=0
    bands = []
    for j in range(9):
        l=a+j*width
        assert l+R0/2>0
        x=min(R(1,4),max(R(0),1-root((a+R0/2)/(l+R0/2),10**8)))
        q=budget(x)-l*x
        if q>=0:
            bands.append((j,l+width,q))
    return A,e,a,b,upper(mh/d),alpha,floor10,bands

@cache
def tail(A2,E,alpha,lam):
    P=3000
    assert A2<=R('2.7') and E<=R('.1')
    assert (1+lam)*R('1.10')*sigma<=1/(1+E)
    if lam:
        coef=(1+lam)/(1+alpha)
        base=lam/(A2*(1+lam))
    else:
        assert alpha<=R('.07') and R('1.07')*R('.93')<1
        coef=R('.93')
        base=R('.02')
    while base<R(1,2):
        h=min(R(1,2),base*R('1.15'))
        U=min(R('.55'),A2*h,h+3*E/2)
        c0=(1-U)*coef if lam else coef-U
        assert c0*lower(P)>upper(4/base)
        base=h
    if lam:
        return R(0)
    a,t,w,G=map(R,'.93 .02 1.76 4.5'.split())
    assert (a-A2*t)*lower(P)>50*upper(R(101,99))+upper(100)
    assert (a-A2*t)*lower(P)>1+t+upper(R(2)/(t*t))/2
    assert (1-a)*upper(P)<lower(w) and G*w/P<t and a*lower(P)>1
    assert lower(G*G/2)/2>1+(1+A2*upper(P))*G*w/P
    return A2*G*G*2*a*upper(4)*w*w/((2*a-1)*P)

def geometry(groups):
    tasks = []
    skipped = 0
    for i,g in enumerate(groups):
        nl,nu=nend[i:i+2]
        for path,(raw,hints) in g.items():
            geo=graph(path,nl,nu)
            if geo is None:
                assert not raw
                skipped+=1
                continue
            assert raw
            A,e,a,b,ent,alpha,lb,bands=geo
            assert len(bands)==len(hints)
            for L in sorted({h[0] for h in hints}):
                lam=R(L,1000)
                assert (not nu)==(not lam)
                large=tail(R(ceil(20*A*A),20),R(ceil(100*e),100),alpha,lam)
                floor10=lb-large-(lam*upper(nu/s) if lam else 0)
                coeff=[]
                for (j,h,q),(l,x,y) in zip(bands,hints):
                    if l==L:
                        coeff.append((j,x,y,up(h),up(ent*x/1000+q*y)))
                tasks.append((raw,i,path,L,down(floor10),up(1+alpha),
                              up(A),up(e),up(a),up(b),coeff))
    print('geometry and tails OK:',skipped,'exclusions,',len(tasks),'lambda cells',flush=True)
    return tasks

def frames():
    # Round t,u on the same rational boxes, use independently enclosed logs.
    odds=[]
    for j in range(1,217):
        d=R(j,24)
        y=R(1)
        z=R(0)
        for i in range(1,41):
            y=y*d/i
            z+=y
        odds.append(-lower(z))
    step=10**8
    i=0
    while i<step//2:
        j=min(step//2,ceil(R(25*i,24))) if i else step//2000
        for k in range(10):
            a,b=i*10,j*10
            c,d=10*(i*k//10),10*((j*(k+1)+9)//10)
            assert c*10<=a*k and d*10>=b*(k+1) and c<=a and d<=b
            x,y,z=a+b,c+d,2*scale-a-b-c-d
            assert min(x,y,z)>0
            # tangent at (x,y)/(2*scale); include slope errors with nonnegative factors
            c0=upper(R(2*scale,z))
            t=upper(R(z,x))
            u=upper(R(z,y))
            vals=[]
            for o in odds:
                p,q=up(t+o),up(u+o)
                vals.append(up(c0)-((-max(a*p,b*p)-max(c*q,d*q))//scale))
            yield a,b,c,d,*vals
        i=j

def solve(tasks):
    ps=[True]*3001
    for i in range(2,55):
        for v in range(i*i,len(ps),i):ps[v]=False
    primes=[p for p in range(2,len(ps)) if ps[p]]
    assert len(primes)==430 and up(log2)>693147180
    f=list(frames())
    assert len(f)==1710
    print('finite table',len(f),'boxes',len(primes),'primes',flush=True)
    binary=here/('bound.exe' if sys.platform=='win32' else 'bound')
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
                if (i,path)==(10,'1303121303'):
                    print('tight',i,*result,flush=True)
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

if __name__=='__main__':
    numerics()
    groups=read()
    todo=geometry(groups)
    if sys.argv[1:]==['--tight']:
        todo=[t for t in todo if t[1:3]==(10,'1303121303')]
    else:
        assert not sys.argv[1:]
    assert todo
    solve(sorted(todo,key=lambda t:(t[5],t[0])))
