"""Prime offsets 7,9,11,13. Run python -B larger_offsets.py.

The only proof obligations in the code are gen(), the shared line/pos
helpers, check(), and the list of inputs in run(). cdcl() finds hints
for reverse unit propagation. check() validates every one of them.
"""
from collections import defaultdict
from math import gcd, isqrt
from prime_window import BASE, FLAG, EXC, line, pos, isprime


def gen(start,step,c,width=26,den=4,limit=31,cap=False):
    # step = 0 tests one finite value of N.
    assert c in (7,9,11,13,15,17,19,21,23,25,27,29,31,33) and start>=4*c
    assert 0 <= step <= 1024 and 0 < start <= 10**6
    assert step % den == 0 and den in (1,2,4,8,16)
    assert 2<=limit<min(1000,2*start) and width<=512
    n=start+step*BASE
    p=2*n+c
    U=2*n if cap else p-1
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
    evens=set(range(2,c,2))
    ne=0
    while evens:
        x=min(evens)
        group=[x,2*x] if 2*x in evens else [x]
        evens.difference_update(group)
        pairs.append(group)
        ne+=1
    # One charge per group lacking a special index.
    bypass=[]
    for group in pairs:
        f=3*FLAG+group[0]
        bypass.append(f)
        add(f,*(exc(x) for x in group))
        for x in group:
            special[x]=exc(x)
            y=2*x if x<c else p-2*x
            for t in (-x,-(p-x),y,-(p-y)):add(-exc(x),t)
            blockers=[]
            for m in (1,2):
                for j in range(3,2*c+2):
                    if (m*p-j*y)%2==0 and abs(j*y-m*c)<2*y:
                        blockers.append((m*p-j*y)//2)
            add(-exc(x),*blockers)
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
    # Only keep indices guaranteed distinct in every specialization.
    last=0
    for x in sorted(probes):
        if not pos(x-last):continue
        last=x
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
        # Charge a double successor with occupied predecessor.
        f=4*FLAG+x
        bypass.append(f)
        add(-z,-w,-x,f)
        add(-z,-w,-y,f)
    for x in centers:
        if not pos(n+1-x):continue
        if pos(3*n-U-3*x+1) or pos(3*x-U):add(x,2*x)
        if pos(4*x-U):add(x,2*x,3*x)
        for t in centers:
            g=guard(x,t)
            if g is None:continue
            for r in (t,t-x):
                if pos(2*r+x-U) and pos(3*n+1-(2*r+x)):
                    add(x,r,r+x,2*r,*g)
                if pos(r-(2*n-2*x)) and pos(2*n+1-(r+x)):
                    if pos(4*n-2*x-U+1):
                        add(x,r,r+x,r+2*x,r+3*x,*g)
                    elif pos(8*x-7*n):
                        extra=[]
                        for i in range(-4,5):
                            v=2*r+i*x
                            if not pos(4*n-2*x-v+1):
                                if not pos(v):break
                                extra.append(v)
                        else:add(x,r,r+x,r+2*x,r+3*x,*extra,*g)
                if pos(r-n) and pos(2*r+x-3*n) and pos(4*n+1-2*r-x):
                    add(x,r,r+x,r-x,r+2*x,2*r,*g)
    # Threshold rows. Count all charge literals together, at most ne-1.
    prev=[]
    for i,t in enumerate(bypass):
        row=[5*FLAG+1000*i+j for j in range(ne)]
        add(-t,row[0])
        if prev:
            for j in range(ne):
                add(-prev[j],row[j])
                if j+1<ne:add(-t,-prev[j],row[j+1])
        prev=row
    add(-prev[-1])
    return list(cs)


import heapq
def cdcl(cs,limit=10000,diagnose=False):
    # reduce labels, set initial values
    labels=sorted({abs(v) for c in cs for v in c})
    ids={x:i for i,x in enumerate(labels,1)}
    m=len(labels)
    lit=lambda a: ids[a] if a>0 else -ids[-a]
    raw=lambda q: labels[q-1] if q>0 else -labels[-q-1]
    clauses=[[lit(x) for x in cc] for cc in cs]
    watch=[[] for _ in range(2*m+1)]
    trail=[];todo=0
    state=[0]*(2*m+1);levels=[0]*(m+1);reasons=[-1]*(m+1)
    phase=[-1 if x>=FLAG and x<EXC or x>=3*FLAG else 1 for x in [0]+labels]
    score=[0.0]*(m+1); bound=[]
    def assign(x,k):
        v=abs(x)
        state[x]=1;state[-x]=-1
        levels[v]=len(bound)
        reasons[v]=k
        trail.append(x)
    def init(k):
        c=clauses[k]
        if not c:return False
        if len(c)==1:
            if state[c[0]]<0:return False
            if not state[c[0]]:assign(c[0],k)
            return True
        watch[-c[0]].append(k)
        watch[-c[1]].append(k)
        return True
    for k,c in enumerate(clauses):
        if not init(k):raise AssertionError('initial contradiction')
        for lit0 in c:score[abs(lit0)]+=2**(-len(c))
    order=[(-score[i],i) for i in range(1,m+1)]
    heapq.heapify(order);inc=1.
    def propagate():
        nonlocal todo
        while todo<len(trail):
            u=trail[todo];todo+=1
            W=watch[u]
            i=0
            while i<len(W):
                k=W[i];C=clauses[k]
                if C[0]==-u:C[0],C[1]=C[1],C[0]
                z=C[0]
                if state[z]==1:
                    i+=1;continue
                for j in range(2,len(C)):
                    v=C[j]
                    if state[v]>=0:
                        C[1],C[j]=v,-u
                        W[i]=W[-1];W.pop()
                        watch[-v].append(k)
                        break
                else:
                    if state[z]<0:return k
                    assign(z,k)
                    i+=1
        return -1
    def pop(l):
        nonlocal todo
        if l==len(bound):return
        r=bound[l]
        for x in trail[r:]:
            v=abs(x)
            state[x]=state[-x]=0
            phase[v]=1 if x>0 else -1
            heapq.heappush(order,(-score[v],v))
        del trail[r:]
        del bound[l:]
        todo=r
    def resolve(k):
        left=0;seen=set()
        cursor=len(trail)
        new=[0];level=0
        v=0
        while True:
            assert k>=0
            for z in clauses[k]:
                w=abs(z)
                if w==v or w in seen or not levels[w]:continue
                seen.add(w)
                score[w]+=inc
                if levels[w]==len(bound):left+=1
                else:
                    new.append(z)
                    if levels[w]>level:
                        new[1],new[-1]=new[-1],new[1]
                        level=levels[w]
            assert left
            while True:
                cursor-=1
                u=trail[cursor];v=abs(u)
                if v in seen:break
            left-=1
            if left==0:
                new[0]=-u
                return new,level
            k=reasons[v]
    def hints(k, new):
        # Trace the resolution backwards to a sequence of unit steps.
        need=set()
        given=set(new)
        todo0=[(k,0)]
        done=set()
        while todo0:
            t,w=todo0.pop()
            if t in done:continue
            done.add(t)
            for z in clauses[t]:
                if z==w or z in given:continue
                v=abs(z)
                assert state[z]==-1 and reasons[v]>=0
                need.add(v)
                todo0.append((reasons[v],-z))
        return [reasons[abs(x)] for x in trail if abs(x) in need]+[k]
    proof=[];restart=250
    while len(proof)<limit:
        bad=propagate()
        if bad>=0:
            if not bound:
                proof.append(((),hints(bad,())))
                return proof
            new,l=resolve(bad)
            proof.append((tuple(raw(x) for x in new),hints(bad,new)))
            pop(l)
            k=len(clauses)
            clauses.append(new)
            if len(new)>1:init(k)
            assert not state[new[0]]
            assign(new[0],k)
            inc*=1.05
            if inc>1.e60:
                score=[s*1.e-60 for s in score]
                inc*=1.e-60
                order=[(-score[i],i) for i in range(1,m+1) if not state[i]]
                heapq.heapify(order)
        elif len(proof)>=restart:
            pop(0);restart+=max(250,restart//4)
        else:
            while order:
                _,v=heapq.heappop(order)
                if not state[v]:break
            else:
                if diagnose:print('satisfiable relaxation')
                return []
            bound.append(len(trail));assign(phase[v]*v,-1)
    if diagnose:print('timeout')
    return []

def check(cs,proof):
    # No assumptions on the search. Every listed step must follow
    # by unit propagation from earlier clauses under its negation.
    base=list(cs)
    for clause,indices in proof:
        false=set(clause)
        for k in indices:
            assert 0<=k<len(base)
            left=set(base[k])-false
            if not left:break
            assert len(left)==1
            false.add(-left.pop())
        else:raise AssertionError('missing conflict')
        base.append(clause)
    assert proof and not proof[-1][0]
    return len(proof)


def verify(n,step,c,w,limit,budget):
    cs=gen(n,step,c,w,4,limit)
    proof=cdcl(cs,budget)
    if not proof:return 0
    return check(cs,proof)

def run():
    if not __debug__:
        raise SystemExit('Run without -O')
    for c in (7,9,11,13):
        totals=[]
        cutoff=256 if c==11 else 192
        for n in range(4*c,cutoff):
            if not isprime(2*n+c):continue
            for w in (18,28,42):
                steps=verify(n,0,c,w,7,6000)
                if steps:break
            assert steps,(n,c)
            totals.append(steps)
        print('c, finite count, checked clauses, max',c,len(totals),sum(totals),max(totals),flush=True)
        for n in range(cutoff,cutoff+8):
            for w in ((42,48,56) if c<=9 else (48,56,64)):
                steps=verify(n,8,c,w,13,10000)
                if steps:break
            assert steps,(n,c)
            print(f'c={c} N={n}+8k width={w} checked={steps}',flush=True)
    print('PASS')
if __name__=='__main__':run()
