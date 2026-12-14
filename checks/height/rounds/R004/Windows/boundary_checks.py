"""Finite boundary checks. Independent of both clause generators."""
from collections import Counter
from math import gcd
counts=Counter()

def bad(N,U,a,b):
    return {v for v in range(1,U+1) if N*min(a*v%b,(-a*v)%b)<b}

def shift(N,D):
    c=D-2*N
    for y in range(1,D):
        if gcd(y,D)!=1:continue
        a=2*pow(y,-1,D)%D
        x=pow(a,-1,D)
        fail=bad(N,D-1,a*y*N+c,y*N*D)
        assert y not in fail
        rest=fail-{x,D-x,D-y}
        if rest:
            assert (y%2 and y<c) or (not y%2 and y<2*c)
        possible={(l*D-j*y)//2 for l in (1,2) for j in range(3,2*c+2)
                  if (l*D-j*y)%2==0 and abs(j*y-l*c)<2*y}
        assert rest<=possible
        counts['shift times']+=1
        counts['shift blockers']+=len(rest)

def grids(N,U):
    for x in range(1,N+1):
        if 3*x<=3*N-U:
            assert bad(N,U,3*N+1,3*N*x)<={x,2*x}
            counts['small pairs']+=1
        if 4*x>U:
            assert bad(N,U,1,x)<={x,2*x,3*x}
            counts['divisor triples']+=1
        for r in range(2*N-2*x+1,2*N-x+1):
            if gcd(r,x)!=1:continue
            a=-pow(r,-1,x)
            f=bad(N,U,2*N*a+1,2*N*x)
            extra={2*r+i*x for i in range(-4,5) if 2*r+i*x>4*N-2*x}
            assert f<=({x,r,r+x,r+2*x,r+3*x}|extra)
            if U==2*N:assert f<={x,r,r+x}
            counts['top pairs']+=1
        for r in range(1,2*N+1):
            Q=2*r+x
            if Q<=U or Q>4*N or gcd(r,x)!=1:continue
            if Q>3*N and r<=N:continue
            f=bad(N,U,pow(r,-1,Q),Q)
            b={x,r,r+x,2*r}
            if Q>3*N:b.update((r-x,r+2*x))
            if 2*r>U:b.discard(2*r)
            assert f<=b
            counts['high grids']+=1

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    for N in range(4,81):
        for c in range(1,N//4+1,2):
            shift(N,2*N+c)
        for U in (2*N,2*N+N//4):
            grids(N,U)
    print(dict(counts))
    print('PASS')
