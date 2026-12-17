from fractions import Fraction as F
from math import lcm
def p(x,k,l,w):
    m=F(8,5)-x
    K,H=(k+2)**2//4,(l+1)**2//4
    a,b=w
    z=x*(a-b*x)
    dz=a-2*b*x
    t=K-(K-H)*z
    g=K*(F(23,25)-z)-(k-l)*x*m*m-m**3-t*t/(4*k)
    dg=-K*dz-(k-l)*(m*m-2*x*m)+3*m*m+t*(K-H)*dz/(2*k)
    return g,dg

def coeff(left,right,k,l,w):
    A,dA=p(left,k,l,w)
    B,dB=p(right,k,l,w)
    M,_=p((left+right)/2,k,l,w)
    A1=A+(right-left)*dA/4
    B1=B-(right-left)*dB/4
    M2=(16*M-A-B-4*(A1+B1))/6
    return A,A1,M2,B1,B

zero=(F(0),F(0))
mid=(F(9,10),F(2,5))
upp=(F(1),F(1,4))
for k,l,w,a,b in [(7,4,zero,0,1),(7,4,mid,0,1),(7,2,mid,0,F(1,2)),(7,2,upp,0,F(1,2)),(9,2,mid,F(1,2),1),(9,2,upp,F(1,2),1)]:
    a,b=F(a),F(b)
    def check(x,y):
        c=coeff(x,y,k,l,w)
        den=lcm(*(z.denominator for z in c))
        print(k,l,w,x,y,den,[int(z*den) for z in c])
        if min(c)<=0:
            check(x,(x+y)/2)
            check((x+y)/2,y)
    check(a,b)
