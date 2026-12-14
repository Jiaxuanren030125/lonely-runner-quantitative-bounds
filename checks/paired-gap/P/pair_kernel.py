"""Exact checks for the paired endpoint test. Requires Python 3.10+, assertions on."""
from fractions import Fraction as F
from math import comb, factorial

if not __debug__: raise RuntimeError("enable assertions")
ZERO=(F(0),)
ONE=(F(1),)
X=(F(0),F(1))

def add(a,b):
    v=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a):v[i]+=x
    for i,x in enumerate(b):v[i]+=x
    return tuple(v)
def scale(a,c):
    return tuple(x*c for x in a)
def sub(a,b):return add(a,scale(b,-1))
def mul(a,b):
    v=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):v[i+j]+=x*y
    return tuple(v)
def val(a,t):
    return sum(c*t**i for i,c in enumerate(a))
def prove(a,l,r):
    # Coefficients of (1+y)^m a((l+r*y)/(1+y)) must all be nonnegative.
    m=len(a)-1
    co=[F(0)]*(m+1)
    for i,c in enumerate(a):
        for j in range(i+1):
            for h in range(m-i+1):
                co[j+h]+=c*comb(i,j)*l**(i-j)*r**j*comb(m-i,h)
    assert min(co)>=0,(co,l,r)

def fast():
    total=0
    one=ONE
    two=scale(one,2)
    fro=[sub(one,X),add(one,X),sub(two,X),add(two,X)]
    for which in (1,2):
        for j in range(1, (2 if which==1 else 3)+1):
            q=scale(fro[which],F(1,j))
            pts={F(0),F(1,2)}
            for i in range(1,5):
                for u in fro:
                    w=sub(scale(q,i),u)
                    if w[1] and 0< -w[0]/w[1] < F(1,2):
                        pts.add(-w[0]/w[1])
            pts=sorted(pts)
            for l,r in zip(pts,pts[1:]):
                m=(l+r)/2
                assert val(q,l)>=F(1,2) and val(q,r)>=F(1,2)
                num=mul(scale(X,2),sub(two,X));den=one
                # Subtract q [F(iq-1+t)-F(iq-1-t)] for every possible i.
                # At iq=1 or 2 shifted by t the same rational expressions agree.
                for i in range(1,5):
                    for sg in (1,-1):
                        a=add(scale(q,i),scale(X,sg))
                        if val(a,m)<=1:continue
                        if val(a,m)>=2:num=sub(num,scale(mul(den,q),sg))
                        else:
                            assert min(val(a,l),val(a,r))>=1
                            num=sub(mul(num,a),scale(mul(mul(q,den),sub(a,one)),2*sg))
                            den=mul(den,a)
                prove(num,l,r)
                total+=1
    print('Fast branches and intervals PASS',total)

def H(R,t,alt=False):
    out=F(0)
    for j in range(1,2*int(R)+2):
        if j<=R:
            a=1-(1-j/R)*(1+t)/2
            if alt and j==1:
                a=(1+t)/R-F(1,2)
        else:
            a=2/(1+(j/R-1)*(1+t))-1
        out+=max(0,a)
    return out/R

def middle():
    assert max(H(x,F(1,2)) for x in map(F,range(1,11)))==1
    assert 1-F(3,8)+F('.388')/F(3,2)+F(1,10)<1
    # Outside 1.9 .. 2.1. Reciprocal R convex between successive integers.
    ordinary=[F('1.17'),F('1.9'),F('2.1')]+list(map(F,range(3,20)))
    # For the one-sided bound, extend the finite part to 60.
    one=[F('1.17')]+list(map(F,range(2,61)))
    worst=max((H(x,F(5,8)),x) for x in one)
    assert worst[0]<F('.85')
    assert (1-F(13,32))+F('.388')/F(13,8)+F(1,60)<F('.85')
    # Average of opposite orientations on t in [1/2,1].
    cases=ordinary+[F('1.9'),F('2.1')]
    vals=[]
    for i in range(50,100):
        a=F(i,100)
        b=F(100,i+1)
        for k,x in enumerate(cases):
            # For the special first term use t at upper, not lower, endpoint.
            a0=H(x,a)
            if k>=len(ordinary):
                a0-=(1-(1-1/x)*(1+a)/2)/x
                a0+=max(0,(1+F(i+1,100))/x-F(1,2))/x
            vals.append(((a0+H(x,b))/2,x,a,k))
    assert max(vals)[0]<F('.75'),max(vals)
    assert F('.694')+F(1,20)<F('.75')
    assert sum(F('.694')**j / factorial(j) for j in range(7))>2
    print('One side PASS',worst)
    print('Both sides, outside R=2 PASS',max(vals))

if __name__=='__main__':
    fast();middle()
