"""Exact endpoints for the one-sided 3/4 bound in single.md."""
from fractions import Fraction as F
from math import ceil

if not __debug__:
    raise RuntimeError("restore assertions")
lo, left, right=F('1.2'), F('1.9'), F('2.1')
def envelope(z,a,b,near=False):
    def at(j):
        u=j/z
        if u>1:
            return max(0,2/(1+(1+a)*(u-1))-1)
        if a==b==1:
            return u
        line=(1+b)*u-F(1,2)
        if near and j==1:
            return max(0,line)
        return max(0,min(1-(1-u)*(1+a)/2,line))
    return sum(at(j) for j in range(1,ceil(2*z)))/z

def check():
    assert sum(F(2,3**(2*j+1)*(2*j+1)) for j in range(4))+F(1,4*3**9)<F('.694')
    assert F('.694')+F(1,20)<F('.75')
    high=max((envelope(z,F(1),F(1)),z) for z in [lo]+list(map(F,range(2,21))))
    assert high[0]<=F('.75')
    print("t>=1",high)
    values=[]
    for i in range(10):
        a,b=F(10+i,20),F(11+i,20)
        u=(2-a)/(1+2*b-a)
        v=F(1,2)/(1+b)
        assert 0<v<u<2/right
        integral=(u-v)**2*(1+b)/2+1-u-(1+a)*(1-u)**2/4+F('.388')/(1+a)
        assert integral<F('.75')
        end=ceil(1/(F('.75')-integral))
        assert end>3 and integral+F(1,end)<=F('.75')
        knots={lo,left,right,*map(F,range(3,end+1))}
        for j in range(1,end+1):
            z=j/u
            if lo<=z<=left or right<=z<=end:
                knots.add(z)
        for z in knots:
            values.append((envelope(z,a,b),a,z,False))
        for z in (left,right):
            values.append((envelope(z,a,b,True),a,z,True))
    assert max(values)[0]<F('.75')
    print("1/2<=t<=1",len(values),max(values))
    print('PASS')

if __name__=='__main__':
    check()
