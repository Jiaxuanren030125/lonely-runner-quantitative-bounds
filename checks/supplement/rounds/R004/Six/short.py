"""Self-contained rational verification for four triangles at D = 7693/100000."""
from fractions import Fraction as Q
from math import comb, factorial

if not __debug__:
    raise ValueError('assertions must be active')

D=Q(7693,100000)
T=Q(37,250)
scale=100000
O=(24850,-8902,-8902,8975,8975,-8244,-8244)
M=(22730,-5333,-8890,8123,8133,-6477,-7755)
H=(60730,-118723,73873,-53616,73073)

def atan_bounds(k):
    # 16 terms end in a negative term.
    s=sum(Q((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(16))
    return s,s+Q(1,33*k**33)


a,b=atan_bounds(5)
c,e=atan_bounds(239)
lo=Q(3141592653589793,10**15)
hi=lo+Q(1,10**15)
assert lo<16*a-4*e<16*b-4*c<hi


def cosine(x):
    """Enclose cos(pi*x) with denominator 10^12 on 0<=x<=1."""
    assert 0<=x<=1
    if x==0:return Q(1),Q(1)
    if x==Q(1,2):return Q(0),Q(0)
    if x>Q(1,2):
        l,h=cosine(1-x)
        return -h,-l
    def trunc(t,n):
        return sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(n+1))
    unit=10**12
    lower=trunc(hi*x,9)
    upper=trunc(lo*x,10)
    return Q((lower*unit)//1,unit),Q(-((-upper*unit)//1),unit)


def qmin(row,l,h):
    """Minimum of a+b*w+c*w^2 on [l,h]."""
    a,b,c=row
    assert l<=h
    if c>0 and 2*c*l<=-b<=2*c*h:
        return a-b*b/(4*c)
    return min(a+l*(b+c*l),a+h*(b+c*h))


def pol(vec,t):
    """Coefficient of u^j (row), w^k (column) in block - t*rho."""
    a,b,c,d,e,f,g=(Q(j,scale) for j in vec)
    z=t*Q(8,3)
    return [(a-b+d+2*e-f,0,-4*e+2*f-z),
            (0,2*c-6*g+2*z,0),
            (2*b-8*d-4*e-z,0,8*e+z),
            (0,8*g-2*z,0),
            (8*d+z,0,0)]



def bern(A,l,h,n):
    # Coefficients in the degree-n Bernstein basis on [l,h].
    return [sum(c*l**(i-j)*(h-l)**j*Q(comb(i,j)*comb(m,j),comb(n,j))
                for i,c in enumerate(A) for j in range(min(m,i)+1))
            for m in range(n+1)]


def constants():
    # Machin plus alternating Taylor proves all outward roundings.
    assert cosine(D)[0]>Q(9709366,10**7)
    assert cosine(2*D)[0]>Q(8854,10000)
    assert cosine(Q(1,12))[0]>Q(9659,10000)
    assert cosine(Q(1,12)+2*D)[0]>Q(7349,10000)
    for d,s in [(Q(1,12),13165),(2*D,24650),(3*D,37928),(4*D,52489)]:
        a,b=cosine(d)
        f,g=cosine(Q(1,2)-d)
        assert Q(s,10**5)<f/(1+b)<=g/(1+a)<Q(s+1,10**5)
    for k,(c,s) in TRIG.items():
        for d,w in [(k*D,c),(Q(1,2)-k*D,s)]:
            a,b=cosine(d)
            assert Q(w-1,10**9)<a<=b<Q(w+1,10**9)
    for t,u in [(T,8855),(1-T,8855),(1,9660)]:
        d=2*D if t!=1 else Q(1,12)
        assert cosine(d)[1]<Q(u,10000)
        A=pol(M,t)
        assert A[2][2]>0 and A[0][2]+A[2][2]*Q(u,10000)**2<0
        # |dP/dw| on |w|<=1.01, 0<=u<=1, directly in the trig basis.
        _,_,c,_,e,f,g=(Q(z,scale) for z in M)
        assert (2*abs(c)+2*abs(g)+(8*abs(e)+4*abs(f))*Q(101,100)
                +Q(16,3)*Q(201,100))<20
    assert Q(4,10**4)/16 - 20*Q(2,10**9)>Q(1,10**5)
    print('constants, concavity, boundary rounding PASS')


def rectangles():
    a,b,c=Q(9709366,10**7),Q(8854,10000),Q(9659,10000)
    table=[(O,0,-1,[Q(i,16) for i in (0,8,12,14,15,16)]),
           (O,1,-1,[a,(a+1)/2,Q(1)]),
           (O,T,-1,[b,(b+1)/2,Q(1)]),
           (M,0,-1,[Q(i,32) for i in (0,8,12,14,15,16,24,32)]),
           (M,1,-1,[a,Q(1)]),(M,T,-1,[b,Q(1)]),
           (M,1,Q(7349,10000),[c,Q(1)])]
    total=0
    assert all(O[j]==O[j+1] for j in (1,3,5))
    for vec,t,w,points in table:
        cols=list(zip(*pol(vec,t)))
        gap=Q(100)
        for l,h in zip(points,points[1:]):
            assert 0<=l<h<=1
            rows=zip(*(bern(col,l,h,4) for col in cols))
            gap=min(gap,min(qmin(r,w,1) for r in rows))
            total+=1
        assert gap>Q(1,10**5)
        print('rect',('O' if vec==O else 'M'),t,len(points)-1,
              'floor(1e8 lower)',(gap*10**8)//1)
    assert total==19


TRIG={2:(885435810,464761688),4:(567993147,823033283)}


def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            r[i+j]+=u*v
    return r


def edge(t,k,l,h):
    # w=cos(pi*(d+k*D)) or w=1 if k=0
    R=[1,0,1]
    U=[1,0,-1]
    W=R
    if k:
        co,si=TRIG[abs(k)]
        W=[Q(co,10**9),Q(-2*si*(1 if k>0 else -1),10**9),Q(-co,10**9)]
    A=[Q(0)]*9
    for i,row in enumerate(pol(M,t)):
        for j,c in enumerate(row):
            if c:
                term=[c]
                for f in [U]*i+[W]*j+[R]*(4-i-j):
                    term=mul(term,f)
                A=[x+y for x,y in zip(A,term)]
    gap=min(bern(A,Q(l,100000),Q(h,100000),8))
    assert gap>Q(4,10**4)
    print('edge',t,k,l,h,'floor(1e8 lower)',(gap*10**8)//1)


def edges():
    for args in [(T,4,24650,62325),(T,4,62325,100000),
                 (T,0,24650,52490),(T,-4,52489,100000),
                 (1-T,2,24650,100000),(1-T,-2,24650,100000),
                 (1,2,13165,24651),(1,0,13165,24651),
                 (1,-4,24650,37929),(1,-2,24650,37929)]:
        edge(*args)


def half():
    # X=cos^2(pi*x), Y=cos^2(pi*(y-z)).
    a,b,c,d,e=(Q(z,scale) for z in H)
    L=Q(9427,10000)
    K=Q(21601,100000)
    assert cosine(D)[0]**2>L
    assert 1-cosine(2*D)[0]**2<K
    for t,l,h in [(0,Q(0),Q(1)),(1,L,Q(1)),(1-T,Q(0),K)]:
        # For fixed X the polynomial is affine in Y. Substitute both
        # endpoints Y=0 and either Y=1 or Y=K-X.
        z=t*Q(8,3)
        rows=[]
        for intercept,slope in [(0,0),(K,-1) if t==1-T else (1,0)]:
            rows.append((a+intercept*(d-z),
                         b-z+slope*(d-z)+intercept*(e+z),
                         c+z+slope*(e+z)))
        gap=min(qmin(r,l,h) for r in rows)
        assert gap>Q(4,10000)
        print('H',t,'floor(1e10 lower)',(gap*10**10)//1)


def expected():
    # (mean, charge at a center x, charge at a center y or z).
    def prices(vec):
        a,b,c,d,e,f,g=(Q(z,scale) for z in vec)
        assert d>=0 and e>=0 and f<=0 and g<=0
        return (a,Q(12,11)*(a+b/9+d/36),Q(12,11)*(a+c/9+e/36))
    o,s,s1=prices(O)
    m,c,l=prices(M)
    assert s==s1 and c>=l
    a,b,q,d,e=(Q(z,scale) for z in H)
    hv=(a+b/2+3*q/8+d/2+e/4,(b+q)/2+e/4,0,q/8,e/8,d/2+e/4,0)
    assert hv[3]>=0 and hv[4]>=0 and hv[5]<=0
    h=hv[0]
    r=Q(12,11)*(h+hv[1]/9+hv[3]/36)
    sums=[h+3*s,o+r+2*s,m+c+2*s,o+2*l+s,o+2*c+s]
    margins=[1-u for u in sums]
    assert margins==[Q(1981,352000),Q(2979,800000),Q(1781,660000),
                     Q(30277,3300000),Q(1841,3300000)]
    bound=min(Q(11,12)*min(margins[:2])/6,Q(11,12)*min(margins[2:])/3)/Q(9,2)**4
    assert bound==Q(1841,4428675000)>Q(4,10**7)
    print('coarse measure at least',bound)
    P=Q(9,2)
    assert 2*Q(22,7)**2*D**2<Q(1,8)
    single=Q(11,12)*min(margins[:2])/(6*P**4)
    many=Q(11,12)*min(margins[2:])/(P**4+2*T*Q(2,3)*P**3)
    assert single==Q(3641,2624400000) and many==Q(1841,1540960200)
    assert single>many>Q(119,10**8)
    print('uniform measure at least',min(single,many))
    for u,g in zip(('01','34','0134','3578','3489'),margins):
        assert g>Q(1,2000)
        print('U',u,'margin',g)


if __name__=='__main__':
    constants()
    rectangles()
    edges()
    half()
    expected()
    print('PASS')
