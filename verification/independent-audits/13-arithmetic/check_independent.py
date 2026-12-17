"""Exact independent checks for the arithmetic report. Python standard library."""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,comb,prod

def det(mat):
    """Fraction-free elimination with row pivoting."""
    a = [list(row) for row in mat]
    n = len(a)
    denominator = sign = 1
    for i in range(n-1):
        j = next((k for k in range(i,n) if a[k][i]),None)
        if j is None: return 0
        if j != i:
            sign *= -1
            a[j],a[i] = a[i],a[j]
        pivot = a[i][i]
        for k in range(i+1,n):
            for ell in range(i+1,n):
                x = pivot*a[k][ell] - a[i][ell]*a[k][i]
                assert x % denominator == 0
                a[k][ell]=x//denominator
        denominator = pivot
    return sign * a[-1][-1]

def ordp(a,p):
    if a == 0: return float('inf')
    n=0
    while not a%p:
        a//=p
        n+=1
    return n

def digit(t,p):
    return (t-t**p)//p

def powers(x,y,p):
    d=lambda z: digit(z,p)
    return [d(p*x)-p*d(x), d(p*y)-p*d(y)] + [
        d(y+j*x)-d(y)-d(j*x) for j in range(1,p)]

def check_digits():
    tested=0
    for p in (2,3,5,7,11,13):
        assert len({(i%p,digit(i,p)%p) for i in range(p*p)}) == p*p
    assert [digit(t,7)%7 for t in (3,10,13)] == [3,4,2]
    assert [digit(t,3)%3 for t in (-1,2)] == [0,1]
    for p in (2,3,5):
        labels=[(i,1) for i in range(p)]+[(1,0),(p,1),(p*p,1),(1,p)]
        for scale in ([1]*len(labels),[p**(i%3) for i in range(len(labels))]):
            entries=[powers(x*k,y*k,p) for (x,y),k in zip(labels,scale)]
            for ell in range(1,p+2):
                for subset in combinations(range(len(labels)),ell):
                    ex=sum(ordp(det([labels[i],labels[j]]),p) for i,j in combinations(subset,2))
                    ex+=p*sum(ordp(scale[i],p) for i in subset)
                    found=[]
                    for rows in combinations(range(p+1),ell):
                        found.append(ordp(det([[entries[i][j] for j in rows] for i in subset]),p))
                        tested+=1
                    assert ex==min(found)
    print("Carry rows verified. Individual minors checked:",tested)

def check_examples():
    F0=lambda X,Y,Z:(Y-Z)**2 + 5*(2*X-3*Y)*Y
    mat=[]
    for j in range(-2,3):
        x=F(3-245*j*j,2)
        z=1+35*j
        assert F0(x,1,z)==0
        assert gcd(x.numerator*x.denominator*z,35)==1
        assert (2*x.numerator-3*x.denominator)%35==0
        assert z%5==1
        if j==0:
            assert 10//x.denominator==5
        a,b=x.numerator,x.denominator
        mat.append([b*z**3,b*z*z,b*z,a*z*z,a*z,a])
    cof=[(-1)**i*det([r[:i]+r[i+1:] for r in mat]) for i in range(6)]
    D=gcd(*cof)
    assert D==2**6*3**2*5**7*7**11
    assert cof == [D*x for x in (1,-2,-14,0,10,0)]
    print("Signed complementary minors:",cof)
    print("Gcd of all five-row minors:",D)
    # Quadratic added to Example 9.2.
    q2=lambda X,Y,Z:(Y-Z)*(X-Y)+25*Y*Y
    u0,t0=(6,1,6),(26,1,2)
    assert q2(*u0)==q2(*t0)==0
    assert gcd(5,prod(u0)*prod(t0))==1 and (u0[2]-t0[2])%5
    grad=lambda x,y,z:(y-z,x+z+48*y,y-x)
    assert all(v%5==0 for v in grad(*u0))
    assert grad(*t0)[0]==-1
    print("Quadratic with separate projective classes, gradients:",grad(*u0),grad(*t0))
    # A primitive irreducible cubic with two different projective classes.
    H=lambda X,Y,Z:(Y-Z)**2*(Y-2*Z)+25*X*Z*Z
    U=(-4,6,1)
    t=(-676,27,1)
    assert H(*U)==H(*t)==0 and gcd(5,prod(U)*prod(t))==1
    # Noncongruent classes, Y-derivative, and quadratic Taylor coefficient.
    dy=lambda X,Y,Z:2*(Y-Z)*(Y-2*Z)+(Y-Z)**2
    dz=lambda X,Y,Z:-2*(Y-Z)*(Y-2*Z)-2*(Y-Z)**2+50*X*Z
    assert (U[1]-t[1])%5 and dy(*U)%5==dz(*U)%5==0
    assert (3*U[1]-4*U[2])%5==4
    assert dy(*t)==1976 and dy(*t)%5==1
    print("Separate projective classes, Taylor orders 2 and 1, Y derivative at the other root:",dy(*t))

def convolution(widths):
    # Incrementally count bounded exponents at every total degree.
    coeff=[1]
    for w in widths:
        current=0
        result=[]
        for i in range(len(coeff)+w):
            if i<len(coeff): current+=coeff[i]
            if i>w: current-=coeff[i-w-1]
            result.append(current)
        coeff=result
    return coeff

def section(widths,s):
    rows=convolution(widths)
    v=min(s,sum(widths)-s)
    R=rows[s]
    T=sum(R-rows[j] for j in range(v))
    B=0
    tail=convolution(widths[2:])
    for n,count in enumerate(tail):
        length=min(widths[0],s-n)-max(0,s-n-widths[1])+1
        if length>1:B+=count*comb(length,2)
    return (R,T,B)

def comparison(caps,epsilon,jfactor):
    r=len(caps)
    s=sum(caps)//2
    R,T,B=section(caps,s)
    assert F(4*R+1,jfactor*R)<epsilon/2
    values=(F('2.856')*T+(1-epsilon)*B-2*s*R,
            2*s*R-r*B,s*R-T-F(B,2),s*R-F(B,2),T)
    return (R,T,B),values

def check_arithmetic():
    assert section((1,2,3),3)==(6,9,2)
    assert section((0,0,1),1)==(1,0,0)
    C4,v4=comparison((1000,1000,600,600),F('.0005'),20000)
    C5,v5=comparison((16,16,8,8,8),F('.01'),1000)
    assert C4==(289201801,281905600900,119256670400)
    assert C5==(9753,172620,62874)
    assert v4==(F(-5631624824,5),448419081600,121188945500,403094546400,281905600900)
    assert v5==(F(453999,50),231798,69027,241647,172620)
    assert v4[0]+v4[1]*F('.003')==218932280
    assert F('2.856')*C5[1]-56*C5[0]==F('-53165.28')
    assert 6*F('.468')**2-F(859,750)**2==F(53,22500)
    print("Four and five rows (R,T,B):",C4,C5)
    print("Four-row constant, lower bound for lambda >= 0.003:",v4[0],v4[0]+v4[1]*F('.003'))
    print("Five-row constant with and without extra modulus:",v5[0],v5[0]-F('.99')*C5[2])

def check_derivatives():
    # Sum central-section contributions by subset independently of convolution identities.
    x,y=F(1),F(1,2)
    s0=x+3*y/2
    V=dV=int_dy=0
    for bits in product([0,1],repeat=5):
        a=1-sum(bits[:2])
        b=F(3,2)-sum(bits[2:])
        weight=(-1)**sum(bits)
        z=max(0,a*x+b*y)
        V+=weight*F(z**4,24)
        dV+=weight*(a+b)*F(z**3,6)
        if a==0:
            integ=x*z**3
        else:
            integ=F(z**4-max(0,b*y)**4,4*a)
        int_dy+=weight*b*integ/6
    dT=F(5,2)*V+s0*dV-(2*x*y**3+3*x*x*y*y)/2
    dB=V+int_dy
    assert (V,dV,dT,dB)==(F(51,512),F(43,64),F(947,1024),F(159,512))
    a,b,c=[510*t/(5*V) for t in (dT,dB,s0*dV)]
    assert (a,b,c)==(947,318,1204)
    combination=(F('2.856')*a+b-2*c,2*c-5*b,c-a-b/2,c-b/2,a)
    assert combination==(F('614.632'),818,98,1045,947)
    assert (combination[0]-612)*5/510==F(329,12750)
    print("V and the three derivatives:",*map(str,(V,dV,dT,dB)))
    print("Final affine coefficients:",*map(str,combination))
    print("Minimum certified strict excess:",(combination[0]-612)*5/510)

if __name__=="__main__":
    check_digits()
    check_examples()
    check_arithmetic()
    check_derivatives()
