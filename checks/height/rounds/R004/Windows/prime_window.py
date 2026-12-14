"""Small, self-contained proof checker for the 2N+c prime cases.

Coordinates encode A+B*k, k any nonnegative integer.  A frozen residue
of N modulo step gives B=step for N itself.  Clauses are conditions on a
hypothetical counterexample.  All arithmetic and all tests are integral.
"""
from collections import defaultdict
from math import gcd, isqrt


BASE = 2**32
FLAG = BASE**2
EXC = 2*FLAG

def line(x):
    b, a = divmod(x+BASE//2, BASE)
    return a-BASE//2, b

def pos(x):
    a,b = line(x)
    return a>0 and b>=0

def gen(start,step,c,width=26,den=4,limit=31):
    # step = 0 tests one finite value of N.
    assert c in [3,5] and start>=4*c
    assert 0 <= step <= 1024 and 0 < start <= 10**6
    assert step % den == 0 and den in (1,2,4,8,16)
    assert 2<=limit<min(1000,2*start) and width<=512
    n=start+step*BASE
    p=2*n+c
    U=2*n
    cs={}
    flags=defaultdict(dict)
    def add(*terms):
        cc=[]
        for t in terms:
            if abs(t)<FLAG:
                assert pos(abs(t)),t
                if pos(abs(t)-U):
                    if t<0:return
                    continue
            if t not in cc:cc.append(t)
        cs[tuple(sorted(cc))]=None

    primes=[q for q in range(2,limit+1)
            if all(q%d for d in range(2,isqrt(q)+1))]
    def guard(x,y):
        # Return extra literals for gcd(x,y)>1. None means skip.
        a,b=line(x)
        u,v=line(y)
        if not (b or v):return () if gcd(a,u)==1 else None
        det=abs(a*v-u*b)
        if det==0:return None
        out=[]
        for q in primes:
            if det%q:continue
            while det%q==0:det//=q
            if b%q:r=(-a*pow(b,-1,q))%q
            elif v%q:r=(-u*pow(v,-1,q))%q
            elif a%q==u%q==0:return None
            else:continue
            assert (a+b*r)%q==(u+v*r)%q==0
            if (2*(start+step*r)+c)%q:
                if r not in flags[q]:
                    f=FLAG+q*1000+r
                    for g in flags[q].values():add(-f,-g)
                    flags[q][r]=f
                out.append(flags[q][r])
            if det==1:break
        if det!=1:return None
        return tuple(out)

    def exc(i):return EXC+i
    special={}
    pairs=[(j,(p-j)//2) for j in range(1,c,2)]
    pairs.append(tuple(range(2,c,2)))
    for group in pairs:
        add(*(exc(x) for x in group))
        for x in group:
            special[x]=exc(x)
            y=2*x if x<c else p-2*x
            for t in (-x,-(p-x),y,-(p-y)):add(-exc(x),t)
    centers=sorted(set(i*n//den+j
               for i in range(2*den+1)
               for j in range(-(width*gcd(i,den)//den),width*gcd(i,den)//den+1)
               if pos(i*n//den+j) and pos(U+1-(i*n//den+j))))
    probes=set()
    for x in centers:
        for v in (x,p-x):
            if pos(v) and pos(p-2*v):probes.add(v)
            a,b=line(v)
            if b%2==a%2==0 and pos(v) and pos(p-v):
                probes.add(v//2)
    for x in sorted(probes):
        # Outside the exceptional list we may drop the exception literal
        # only if the whole affine line avoids each special index.
        if x not in special and any(not (pos(x-u) or pos(u-x)) for u in special):
            continue
        y=p-x
        z=2*x
        w=p-z
        e=[special[x]] if x in special else []
        add(x,y,z,*e)
        add(x,y,w,*e)
        add(-z,-w,-x)
        add(-z,-w,-y)
    for x in centers:
        if not pos(n+1-x):continue
        if pos(n+1-3*x) or pos(3*x-U):add(x,2*x)
        for t in centers:
            g=guard(x,t)
            if g is None:continue
            for r in (t,t-x):
                if pos(r-n) and pos(3*n+1-(2*r+x)):
                    add(x,r,r+x,*g)
                if pos(r-(U-2*x)) and pos(U+1-(r+x)):
                    add(x,r,r+x,*g)
                if pos(r-n) and pos(2*r+x-3*n) and pos(4*n+1-2*r-x):
                    add(x,r,r+x,r-x,r+2*x,*g)
    return list(cs)


def refute(cs,budget=1000):
    watch=defaultdict(list)
    starts=[]
    for cc in cs:
        if not cc:return 1
        for t in cc:
            watch[-t].append(cc)
        if len(cc)==1:starts.append(cc[0])
    groups=defaultdict(list)
    for t in watch:
        if FLAG<=t<EXC:groups[(t-FLAG)//1000].append(t)
    nodes=0
    def go(ss,todo):
        nonlocal nodes
        nodes+=1
        if nodes>budget:return False
        while todo:
            a=todo.pop()
            if -a in ss:return True
            if a in ss:continue
            ss.add(a)
            for cc in watch[a]:
                left=None
                for z in cc:
                    if z in ss:break
                    if -z in ss:continue
                    if left is not None:break
                    left=z
                else:
                    if left is None:return True
                    todo.append(left)
        # Both branches have to refute.
        options=[i for i in range(1,13) if i not in ss and -i not in ss and i in watch]
        qs=[q for q in sorted(groups) if any(t not in ss and -t not in ss for t in groups[q])]
        if qs and (not options or options[0]>5):
            g=[t for t in groups[qs[0]] if t not in ss and -t not in ss]
            return all(go(ss.copy(),[t]) for t in g) and go(ss,[-t for t in g])
        if options:
            y=options[0]
        else:
            weights=defaultdict(int)
            for cc in cs:
                if any(x in ss for x in cc):continue
                cur=[x for x in cc if -x not in ss]
                for x in cur:weights[x]+=32**max(0,5-len(cur))
            if not weights:return False
            y=max(weights,key=lambda x:(1+weights.get(-x,0))*(1+weights[x]))
        return go(ss.copy(),[y]) and go(ss,[-y])
    return nodes if go(set(),starts) else 0


def tiny(n,c):
    U=2*n+c-1
    bad=set()
    for d in range(2,2*U+1):
        for a in range(1,d//2+1):
            if gcd(a,d)>1:continue
            mask=sum(1<<(v-1) for v in range(1,U+1)
                     if n*min(a*v%d,-a*v%d)<d)
            bad.add(mask)
    minimal=[]
    for w in sorted(bad,key=lambda x:(x.bit_count(),x)):
        if all((w&e)!=e for e in minimal):minimal.append(w)
    nodes=0
    def go(C,budget):
        nonlocal nodes
        nodes+=1
        if not C:return False
        if budget<=0:return True
        packed=0
        lower=0
        for e in C:
            if e&packed:continue
            packed|=e
            lower+=1
            if not e or lower>budget:return True
        w=C[0]
        while w:
            t=w&-w;w-=t
            if not go([e for e in C if not e&t],budget-1):return False
        return True
    return len(minimal),nodes if go(minimal,n-1) else 0


def isprime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    for c in (3,5):
        small=[]
        for n in range(2,4*c):
            if not isprime(2*n+c):continue
            edges,nodes=tiny(n,c)
            assert nodes,(n,c)
            small.append((n,edges,nodes))
        print('c =',c,'small (N, edges, nodes)',small,flush=True)
        medium=[]
        for n in range(4*c,256):
            if not isprime(2*n+c):continue
            nodes=refute(gen(n,0,c,32,4,7))
            assert nodes,(n,c)
            medium.append(nodes)
        print('finite N below 256 (apart from small) count, nodes, max',len(medium),sum(medium),max(medium),flush=True)
        for start in range(256,264):
            width=36 if c==5 else (31 if start==259 else 30)
            cs=gen(start,8,c,width,4,7)
            nodes=refute(cs,4000)
            assert nodes,(start,c)
            print(f'N={start}+8k width={width} clauses={len(cs)} nodes={nodes}',flush=True)
    print('PASS')

if __name__=='__main__':run()
