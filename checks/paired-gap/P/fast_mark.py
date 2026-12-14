"""Exact envelope for simultaneous marked divisors, w/v >= 2. Python 3.10+."""
from pair_kernel import ONE,X,ZERO,add,sub,mul,scale,val,F
if not __debug__:raise RuntimeError("enable assertions")
I=add(ONE,X)
J=sub(scale(ONE,2),X)
half=F(1,2)
D=scale(I,F(5,6))
B=(F(1,8),F(0))
breaks=[sub(ONE,X),I,J,add(scale(ONE,2),X)]

def line(x,l,r):
    return (val(x,l),val(x,r))
def bound(q,l,r,reps=0):
    t=(l+r)/2
    assert val(B,t)<=val(q,t)<=val(I,t)
    T=line(X,l,r);U=line(ONE,l,r);Q=line(q,l,r)
    # Fractional-linear components of q F(i q-1 +/- t), over t=(l+r*y)/(1+y).
    # Bound once multiplied by (1+y) to the second power.
    N=scale(mul(T,line(J,l,r)),2)
    den=ONE
    if val(q,t)<=val(D,t):
        N=scale(N,F(3,4))
    else:
        N=mul(N,sub(scale(Q,F(3,2)),scale(line(I,l,r),half)))
        den=line(I,l,r)
    for i in range(1,21):
        if val(q,t)*i < 1+t:
            Z=add(scale(Q,i),T)
            if sum(Z)<=2:continue
            assert min(Z)>=1 and max(Z)<=2
            # q' [F(iq'-1+t)-(1+t-iq')/2]_+ .
            g=scale(mul(mul(Q,U),sub(Z,U)),2)
            g=sub(g,scale(mul(mul(Q,Z),sub(add(U,T),scale(Q,i))),half))
            num=tuple(max(a,F(0)) for a in g)
            N=sub(mul(N,Z),mul(den,num))
            den=mul(den,Z)
            continue
        for sg in [1,-1]:
            x=add(scale(q,i),scale(X,sg))
            a,b=line(x,l,r)
            assert not min(a,b)<1<max(a,b) and not min(a,b)<2<max(a,b)
            if a+b<=2:continue
            if a+b>=4:
                N=sub(N,scale(mul(mul(den,Q),U),sg))
            else:
                num=scale(mul(mul(Q,U),sub((a,b),U)),2*sg)
                N=sub(mul(N,(a,b)),mul(den,num))
                den=mul(den,(a,b))
    if min(N)<0:
        assert min(N[0],N[-1])>=0 and reps<8,(q,l,r,N[0],N[-1])
        return bound(q,l,t,reps+1)+bound(q,t,r,reps+1)
    return 1
def main():
    pieces=0
    for q in [B,D,I]+[scale(A,F(1,j)) for A in [I,J] for j in range(1,17)]:
        points={F(0),half}
        for i in range(1,21):
            for v in breaks+[B,D]:
                w=sub(scale(q,i),v)
                if w[1] and 0<-w[0]/w[1]<half:points.add(-w[0]/w[1])
        points=sorted(points)
        for l,r in zip(points,points[1:]):
            t=(l+r)/2
            if val(B,t)<=val(q,t)<=val(I,t):
                pieces+=bound(q,l,r)
    print("Exact fast marks PASS",pieces)
if __name__=="__main__": main()
