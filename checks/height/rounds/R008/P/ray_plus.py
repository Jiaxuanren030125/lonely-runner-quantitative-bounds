"""The weighted overlap calculation in the height article. No third-party packages."""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from ray import J
if not __debug__:
    raise RuntimeError("assertions required")

def score(t):
    eta=F(102,1000)
    def f(v):
        return t if t<=(1+eta)*v else eta*v*t/(t-v)
    return (8*f(F(1))+2*f(F(5,4))+4*f(F(3,2))+f(F(15,8)))/15

def main():
    blocks=[[k for k in J if 2*j<3*k<=3*j] for j in J]
    assert max(map(len,blocks))==10
    sets=[(*w,I[-1]) for I in blocks for w in combinations(I[:-1],4)]
    assert len(sets)==1152
    C=sum((I[0]-F(2,3)*I[-1])/lcm(*I) for I in sets)
    assert C==F(2219671999,184423439200)
    print("five-element sets",len(sets),"coefficient",C)
    g=F(511,10**6)
    x=(1-g)/120
    width=F(361,10**6)
    L=F(8,3)*x-2*g-width
    slack=F(1,10000)
    for t in [F(1),F(551,500),F(551,400),F(1653,1000),F(2)]:
        d=L-32*F(1001,1000)*g*score(t)-24*t*C*x
        print("T",t,"normalized margin",d)
        assert d>slack
    assert F(2,3)*F(1001,1000)*max(score(F(2)),score(F(1653,800)))<F(31,100)
    assert L-120*g*F(31,100)>slack
    N0=5*10**11
    assert 4*g*40**2/N0<F(3,10**6)**2 and N0<2**39
    assert F(12*4*1152,N0)<F(1,10**6)
    t=F(1);e=F(1)
    for j in range(1,13):
        t/=j
        e+=t
    assert e**27>N0 and (e+t/12)**27<6*10**11
    assert e**9>2*10**3
    for a,b in [(27,150),(31,200),(45,300),(85,400),(850,500)]:
        delta=F(b,10**6)
        assert 0<g-delta<=width
        assert F(584,10**6)*(4+g+delta)/a < (g-delta)/4
        print("log N >=",a,"excess",delta)
    assert (1-F(1,8000))/60 > F(4+84*3//2,8000)
    print("PASS")

if __name__=='__main__':
    main()
