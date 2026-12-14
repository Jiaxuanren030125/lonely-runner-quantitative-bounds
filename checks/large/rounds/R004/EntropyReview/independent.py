"""Standalone proof from shells.md. Run without -O, Python 3.10+.

No imports of project code. Witness search uses math, but validity depends
only on integers, fractions, and explicit Taylor inequalities below.
"""
from fractions import Fraction as F
from heapq import heappush, heappop
from math import log, isqrt, ceil
from functools import cache

if not __debug__:
    raise RuntimeError("run without -O")

DIG = 10**16


@cache
def anchor(k):
    """Bounds on log(k/128) at integer k=128,...,256, in units 1/DIG."""
    assert 128 <= k <= 256
    # -log(1-x), x=(k-128)/k in [0,1/2]. Tail <= 2^-56 / 57.
    a = sum(DIG*(k-128)**i // (i*k**i) for i in range(1,57))
    assert DIG < 57*2**56
    return a, a+57


def logs(x):
    """Lower and upper rational enclosures. Residual 0<=u<1/128."""
    n, d = x.numerator, x.denominator
    assert n > 0
    e = n.bit_length() - d.bit_length()
    n <<= max(0, -e)
    d <<= max(0, e)
    if n < d:
        n *= 2
        e -= 1
    k, r = divmod(128*n,d)
    assert 128 <= k < 256 and 0 <= r < d
    a, b = anchor(k)
    c, f = anchor(256)
    a += min(e*c, e*f)
    b += max(e*c, e*f)
    # Alternating log(1+u) with u=r/(d*k), degree 4 below, 3 above.
    v = d*k
    mul = 12*v**4
    top = DIG*r*v*(12*v*v-6*r*v+4*r*r)
    return F(a+(top-3*DIG*r**4)//mul,DIG), F(b+top//mul+1,DIG)


def lo(x):
    return logs(x)[0]


def hi(x):
    return logs(x)[1]


def show(x, count=10):
    # Downward truncation for display. All tests use exact fractions.
    k = x * 10**count // 1
    assert k >= 0
    return f"{k//10**count}.{k%10**count:0{count}d}"


def row(s):
    return tuple(map(F, s.split()))


cases = [
    row("0   .35 .529 .718 1.40 .026 .0086 .00048 .81 .656"),
    row(".35 .70 .642 .795 1.36 .016 .0051 .00079 .92 .733"),
    row(".70 1   .778 .878 1.32 .008 .0026 .00093 1.02 .649"),
]


def preliminaries():
    c,g,h,eta,D,K,th,x0,x1,d0 = row(".0002 1e-10 .4 .6 .000667 3.502 .405 .955 1.0294 .009")
    s = 1+c
    # pi < 4 suffices. For n>=2, min(s,n-s)>=2-s.
    assert 2*(2-s)/4 > F(1,4) > 1200*(c+2*g)
    assert s*(1-(4*s/1200)**2/6) > 4800*(c+2*g)
    cost = 2/eta*(c+2*g+3*(2*s+h)*g*hi(1/g)/h)
    assert cost<D and 2*s+h < 4 and s-eta >= h
    assert max(s/2+s*s/h,2*s,s+s*s/h)<K
    fs = D/th
    B = 1-c-2*(K-s/2)*fs
    mu = (B-2*th)/s
    K0, K1 = (K-s)/th, (K-s/2)/th
    assert mu>F(".179") and 1/mu<K0<K1 and s/(B-2*d0)<x1 and x1/x0<F("1.078")
    A = F(".52")
    assert x1/(s*(x0+x1))<A and h*A==F(".208")
    assert (1+h*A)*F("1.5") < 2 and (1-eta*A)*F("1.5") > 1
    assert 4*(1+h*A)<5 and 3*(1-eta*A)>2 and 3*(1+h*A)<4
    assert F(1,4)+(eta+h/2)*A <= F(2,3)
    assert 2+1/(h*A)-4>0   # derivative at R=3 of R*(2-(3-R)/(.208R)-2R/3)
    assert 3*hi(F(3,2)) < F("1.25")
    ds = 3/x0*(s/2-(B/2-d0)*x0)
    r0 = 2*(c+K1*D)/((1-x0)*B)
    assert r0<F(".232") and F(".768")*K1>1/mu>x1
    print("All displays truncated down, tests before truncation")
    print("cost, Kneeded, mu0, xMaxU, r0, d*:", *map(show,[cost,s+s*s/h,mu,s/(B-2*d0),r0,ds]))
    W = 1/F(".078")
    print("    E, r*, m*, rho, kappa, C, e, deltaIntercept, deltaSlope, (13) floor")
    for title, (a,u,rho,kap,C,e,d0p,d1p,J,_) in zip("ABC",cases):
        E = c+D*((1-a)*K0+a*x1)
        E1 = c+D*((1-a)*K1+a*x1)
        r = 2*E1/((1-x0)*B+2*(E1-a*x1*D))
        m = 1-fs-r-(1-a)*D/d0
        b = 3*E/x0
        R = m*m-b
        vals = R, R/m, (m/(m-ds))**2, b/R, E/(x0*R), x1*u*D/(x0*R)
        assert m>ds>0 and R>=rho and vals[1]>=kap
        assert all(x<=y for x,y in zip(vals[2:],(C,e,d0p,d1p)))
        lb = lo(kap)+F(3,4)*(lo(W)-1-F(".004"))-F(5,4)*E/(x0*rho)
        assert lb>J
        print(title, *map(show,(E,r,m,*vals,lb)))

    Q = 4800*F(".718")
    assert Q>8 and hi(W)-1 < lo(Q)/5 and W>12
    for j in range(2,9):
        assert lo(12*(j-1))>F("1.2")*(hi(j)+1)
    assert lo(8*W)>2 and hi(8*W)/8 < min(lo(Q/8)/5,lo(W)-1)
    assert hi(Q*W)/Q < F(".004")
    print("Q lower, W0 lower, Q endpoint upper:",*map(show,[Q,lo(W),hi(Q*W)/Q]))

    cmax = max(r[4] for r in cases)
    gap = max(r[5] for r in cases)/2
    z,y,big = row(".02 .5 1.15")
    assert 1+F(2,7)<lo(4) and cmax*gap<z
    assert 2*gap+gap**2/z<=F(".035")
    margins = [(1-t-F(".035"))*lo(1000)-big*hi(4/t) for t in [z,y]]
    margins += [(1-cmax*z)*lo(1000)-big*(50*hi(F(101,99))+hi(100))]
    margins += [(1-4*cmax*z)*lo(1000)-1-z-hi(2/z**2)/2,
                lo(F(25,2))/2-1-F(5,1000)*(4*cmax*hi(1000)+1)]
    assert all(x>0 for x in margins) and lo(1000)>1 and 25*cmax==35
    tail = 70*hi(4)/1000
    assert tail<F(".1")
    print("large-prime margins, tail upper:", *map(show,margins+[tail]))
    assert F("1.21")*(1-cmax*F(".121"))>1 and y-cmax*y*y>F(".1")
    assert 2*F(".121")<y
    assert 2*F(1,3)**33*F(9,8)/33 < F("1e-12")


def propose(U,a,h,T,p):
    """Nonrigorous minimization only to propose a dual certificate b,z."""
    U,a,h,T = map(float,(U,a,h,T))
    def trial(b):
        psi = b+0.2*max(0,b-.25)
        z = p**((U-b)/psi)
        t = max(a,min(h,z/(1+z)))
        value = t*log(z/t)-(1-t)*log(1-t)-log(1-z)
        if T:
            tau = min(T,2*z/(1-z))
            value = min(value,tau*(1+log(2*z/((1-z)*tau))))
        return value*psi,b,z
    # Minimize over b directly, not over a mesh of z.
    options = [trial(1)]
    if U<.25:
        options.append(trial(.25))
    left,right = U,1
    for _ in range(14):
        l = (left*2+right)/3
        r = (left+right*2)/3
        A,B = trial(l),trial(r)
        options.extend([A,B])
        if A[0] < B[0]:
            right = r
        else:
            left = l
    _,b,z = min(options)
    return F(ceil(10**10*b),10**10),F(ceil(10**10*z)+5,10**10)


def certify_prime(p,case,steps):
    _,_,_,_,C,e,d,f,_,_ = case
    delta = d+f*p
    T = F("1.21")*delta if delta<=F(".1") else 0
    L = lo(p)
    heap = []
    def push(a,h):
        U = C*h
        if h>=F(".02"):
            U = min(U,(h+e/2)**2/h)
        # Empty only by the two stated necessary conditions.
        if a*(1-U)>delta or (T and a>T):
            heappush(heap,(0,a,h))
            return
        b,z = propose(U,a,h,T,p)
        psi = b+max(0,b-F(1,4))/5
        assert 0<U<b<=1 and 0<z<1
        assert (b-U)*L >= -psi*lo(z)
        t = max(a,min(h,z/(1+z)))
        assert 0<t<1
        bracket = t*hi(z/t)-(1-t)*lo(1-t)-lo(1-z)
        if T:
            R = 2*z/(1-z)
            tau = min(R,T)
            bracket = min(bracket,tau*(1+hi(R/tau)))
        # Keep a certified upper bound in integer units; no reliance on
        # floating-point search, accuracy, or optimality of the proposal.
        heappush(heap,(-max(0,ceil(10**10*psi*bracket)),a,h))
    push(F(0),F(1,2))
    for _ in range(steps):
        _,a,h = heappop(heap)
        m = (a+h)/2
        push(a,m)
        push(m,h)
    assert sum(h-a for _,a,h in heap)==F(1,2)
    return -heap[0][0]


def small(steps=72):
    primes = [p for p in range(2,1001) if all(p%k for k in range(2,isqrt(p)+1))]
    assert len(primes)==168
    print(len(primes),"primes by trial division,",steps+1,"dyadic leaves per prime per case")
    print("    sum<=, worst p, its bound, bounds at 2, 101, 997, total with .1")
    for title,case in zip("ABC",cases):
        upper = {p:F(certify_prime(p,case,steps),10**10) for p in primes}
        score = sum(upper.values())
        p = max(upper,key=upper.get)
        print(title,show(score),p,show(upper[p]),*map(show,[upper[2],upper[101],upper[997],score+F(".1")]),flush=True)
        assert score<=case[-1] and case[-1]+F(".1")<case[-2]


if __name__=="__main__":
    preliminaries()
    small()
    print("PASS")
