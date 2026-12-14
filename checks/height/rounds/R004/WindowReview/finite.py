"""Finite extension tests. Generate compact CNF, obtain text LRAT, check every addition by RUP."""
from math import gcd,isqrt
from pathlib import Path
from collections import Counter
if not __debug__:raise RuntimeError("assertions required")
import sys,subprocess,os
from uuid import uuid4

ROOT=Path(__file__).resolve().parent
DEFAULT=Path.home()/'.elan/toolchains/leanprover--lean4---v4.32.0/bin/cadical.exe'
def isp(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def model(N,width,local,npr=2):
    assert N>=664 and 1<=width<=N//4 and npr>=1
    U=2*N
    P=[2*N+c for c in range(1,N//4+1,2)if isp(2*N+c)][:npr]
    assert len(P)==npr
    def use(x):
        return not local or min(abs(x-i*N) for i in range(3))<=width*2
    nextid=U
    def fresh():
        nonlocal nextid
        nextid+=1
        return nextid
    clauses={}
    def add(values,tags=()):
        if any(t < -U for t in values):return
        assert all(t!=0 for t in values) and all(U<abs(t)<=nextid for t in tags)
        key=tuple(sorted({v for v in values if v<=U}|set(tags)))
        clauses[key]=None
    def charge(row,g):
        # Threshold j means at least j true among the prefix.
        prev=[]
        for w in row:
            now=[fresh()for j in range(g)]
            add([],[-w,now[0]])
            for j,z in enumerate(prev):
                add([],[-z,now[j]])
                if j+1<g:add([],[-z,-w,now[j+1]])
            prev=now
        add([],[-prev[-1]])
    for p in P:
        c=p-U
        assert 15<=c<=N//4
        paid=[]
        groups=[[x,(p-x)//2]for x in range(1,c,2)]
        odd=len(groups)
        remaining=set(range(2,c,2))
        while remaining:
            i=min(remaining)
            group=[j for j in (i,2*i)if j in remaining]
            groups.append(group);remaining.difference_update(group)
        special={}
        for group in groups:
            absent=fresh()
            paid.append(absent)
            for x in group:
                v=fresh()
                special[x]=v
                y=min(2*x,p-2*x)
                assert (x<c and y==2*x) or (p-2*x==y<c and y%2)
                for w in (-x,x-p,y,y-p):add([w],[-v])
                hits=[(a*p-j*y)//2 for a in (1,2)for j in range(3,2*c+2)
                      if (a*p-j*y)%2==0 and abs(j*y-a*c)<2*y]
                add(hits,[-v])
            add([],[absent,*[special[x]for x in group]])
        for x in sorted(range(1,p//2+1),key=lambda t:min(t,p//2-t)):
            y=p-x
            z=2*x
            u=p-z
            if not any(use(v) for v in [x,y,z,u]):continue
            flag=[special[x]] if x in special else []
            add([x,y,z],flag);add([x,y,u],flag)
            if z<=U and u<=U:
                fee=fresh();paid.append(fee)
                add([-z,-u,-x],[fee]);add([-z,-u,-y],[fee])
        charge(paid,len(groups)-odd)
    for x in range(1,N+1):
        if not (use(x) or use(2*x)):continue
        if 3*x<=N or 3*x>U:add([x,2*x])
        if 4*x>U:add([x,2*x,3*x])
    for d in range(1,min(width,N)+1):
        for r in range(U-2*d+1,U-d+1):
            if gcd(r,d)==1:add([d,r,r+d])
        for r in range(U-width*3,U-2*d+1):
            if r>d and gcd(r,d)==1 and 2*r>U and 2*r+d>3*N:add([d,r-d,r,r+d,r+2*d])
    for j in range(0,width+1):
        q=U-j
        for x in range(j+1,q//2+1):
            if not (use(x) or use(q-x)):continue
            if gcd(x,q)==1:add([q,x,q-x])
    for q in range(U+1,U+width+1):
        for x in range(1,q//2+1):
            if not (use(x) or use(q-x)):continue
            if gcd(q,x)!=1:continue
            c=q-U
            add([x,q-x,2*x,q-2*x])
            for y in (2*x,q-2*x):
                if y>U:continue
                hits=[x,q-x,q-y]
                for a in (1,2):
                    for j in range(max(3,a*c//y-1),a*c//y+3):
                        if abs(a*c-j*y)<2*y and (a*q-j*y)%2==0:
                            hits.append((a*q-j*y)//2)
                add(hits)
    for x in range(N//3+1,N//2+1):
        if (use(x) or use(2*x)) and any(gcd(x,d)==1 for d in range(U-x+1,3*N-3*x+1)):add([x,2*x])
    return P,nextid,list(clauses)

def verify(cs,path):
    # Ignore deletions, reject RAT or any forward reference.
    data=[None]+cs
    count=0
    with path.open() as lines:
        for ln in lines:
            fields=ln.split()
            if fields[1]=='d':continue
            k,*seq=map(int,fields)
            assert k>=len(data) and seq[-1]==0
            j=seq.index(0)
            new=tuple(seq[:j]);hints=seq[j+1:-1]
            wrong=set(new)
            for t in hints:
                assert 0<t<len(data) and data[t] is not None
                lit=0
                for x in data[t]:
                    if x not in wrong:
                        assert lit==0 or x==lit
                        lit=x
                if not lit:break
                wrong.add(-lit)
            else:raise AssertionError('conflict missing')
            count+=1
            if not new:return count
            data.extend([None]*(k-len(data)))
            data.append(new)
    raise AssertionError('empty clause missing')

def solve(N,w,local,conflicts=450000,npr=2):
    P,n,cs=model(N,w,local,npr)
    src=f'p cnf {n} {len(cs)}\n'+''.join(' '.join(map(str,row))+' 0\n'for row in cs)
    tmp=(ROOT/(uuid4().hex+'.lrat')).resolve()
    assert tmp.parent==ROOT and not tmp.exists()
    try:
        exe=os.environ.get('CADICAL',str(DEFAULT)if DEFAULT.is_file()else 'cadical')
        args=[exe,'--lrat','--no-binary','-q','-c',str(conflicts),'-',str(tmp)]
        check=subprocess.run(args,cwd=ROOT,input=src.encode('ascii'),capture_output=True)
        if check.returncode not in (0,10,20):
            raise RuntimeError((check.returncode,check.stderr.decode()[:400]))
        if check.returncode==20:
            size=verify(cs,tmp)
            print('OK',N,P,w,int(local),n,len(cs),size,flush=True)
            return len(cs),size
        print('retry',N,P,w,int(local),check.returncode,flush=True)
        return None
    finally:
        if tmp.exists():tmp.unlink()

def run(lo=664,hi=2000):
    assert 664<=lo<=hi
    stats=Counter()
    for N in range(lo,hi+1):
        c=next(k for k in range(1,N//4+1,2) if isp(2*N+k))
        if c<=13:
            stats[c]+=1
            continue
        w=c+8
        result=None
        # A restricted, faster search if N lies above the first large gap.
        if N>=674:result=solve(N,w,True,90000)
        if not result:result=solve(N,w,False)
        assert result,N
        stats['extra']+=1
        stats['clauses']+=result[0]
        stats['RUP']+=result[1]
    assert sum(stats[i] for i in range(1,14,2))+stats['extra']==hi-lo+1
    print('PASS',lo,hi,dict(stats),flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
