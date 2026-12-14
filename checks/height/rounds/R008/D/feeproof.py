"""Tighter folded budgets after D/left-2.txt and A/left-3.txt.

All active constraints are checked by integer arithmetic and RUP.
Run from the project root, with assertions enabled.
"""
import sys,subprocess,math
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'A'))
if not __debug__:raise RuntimeError('assertions required')
import tempfile
from budget import EXE,check_rup,budget

def clauses(N,C,U,c,b):
    assert 35<=C[0]<=c and N>4*c
    H=2*N
    p=H+c
    assert all(p%q for q in range(2,math.isqrt(p)+1))
    rows=[]; n=H
    def new():
        nonlocal n
        n+=1
        return n
    def add(t,*tags):
        if any(x< -H for x in t):return
        assert all(x for x in t)
        rows.append(tuple(dict.fromkeys([x for x in t if x<=H]+list(tags))))
    for a in range(2,C[0],2):
        if a not in U:add([a])
    # low, center, top tests
    for d in range(1,c+1):
        add([d,2*d])
        for v in range(H-2*c,H+1):
            if math.gcd(d,v)==1:add([d,v-d,v,v+d])
        for v in range(N+1,N+c-d+1):
            if math.gcd(d,v)==1:add([d,v,v+d])
    # A special predecessor forces the four status bits and one microshift hit.
    # The fee flag is paid by a group without any special predecessor.
    paid=[]
    odd=[[i,(p-i)//2]for i in range(1,c,2)]
    groups=odd.copy()
    even=set(range(2,c,2))
    while even:
        i=min(even)
        w=[j for j in [i,2*i] if j in even]
        even.difference_update(w);groups.append(w)
    g=len(groups)-len(odd)
    special={}
    for group in groups:
        fee=new();paid.append(fee)
        for x in group:
            z=new();special[x]=z
            y=min(2*x,p-2*x)
            for t in (-x,x-p,y,y-p):add([t],-z)
            a=[]
            for m in (1,2):
                for j in range(max(3,m*c//y-1),m*c//y+3):
                    if abs(j*y-m*c)<2*y and not (m*p-j*y)%2:a.append((m*p-j*y)//2)
            add(a,-z)
        add([],fee,*[special[x]for x in group])
    for x in list(range(1,2*c))+list(range(N-2*c,p//2+1)):
        z=[special[x]] if x in special else []
        add([x,p-x,2*x],*z)
        add([x,p-x,p-2*x],*z)
    # W >= b+1 would force fewer than g-1-b fees in total.
    limit=g-1-b
    assert limit>0
    prev=[]
    for x in paid:
        now=[new() for _ in range(min(limit,len(prev)+1))]
        add([],-x,now[0])
        for j,y in enumerate(prev):
            add([],-y,now[j])
            if j+1<limit:add([],-x,-y,now[j+1])
        prev=now
    add([],-prev[-1])
    return n,rows

def prove(N,C,U,c,b):
    n,rows=clauses(N,C,U,c,b)
    src=('p cnf %d %d\n'%(n,len(rows))+''.join(' '.join(map(str,r))+' 0\n'for r in rows)).encode('ascii')
    with tempfile.TemporaryDirectory(dir=ROOT) as d:
        path=Path(d)/'proof.lrat'
        r=subprocess.run([EXE,'--lrat','--no-binary','-q','-c','12000','-',str(path)],input=src,capture_output=True)
        if r.returncode!=20:
            assert r.returncode in (0,10)
            return None
        steps=check_rup(rows,path)
    print('RUP',N,c,b,n,len(rows),steps,flush=True)
    return steps


def inputs():
    for l in (ROOT.parent/'A'/'left-3.txt').read_text('ascii').splitlines():
        N,*z=map(int,l.split())
        yield N,z[:4],z[4:]

def check():
    data=(ROOT/'fees.txt').read_text('ascii').splitlines()
    cases=list(inputs())
    assert len(data)==len(cases)==12
    count=total=0
    for row,(N,C,U) in zip(data,cases):
        n,*K=map(int,row.split())
        assert N==n and len(K)==4
        for c,b in zip(C,K):
            if c<=169 and budget(c)<=b:
                print('base',N,c,b)
                continue
            result=prove(N,C,U,c,b)
            assert result is not None
            count+=1
            total+=result
    print('PASS',count,total)

if __name__=='__main__':
    check()
