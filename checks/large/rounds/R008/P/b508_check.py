"""Check the printed tree, exact arithmetical slack and independent empty boxes.
Does not recompute the C prime optimization. Input UTF-8 with optional BOM.
"""
from fractions import Fraction as R
from functools import cache
from math import prod
from pathlib import Path
from itertools import product
import sys
if not __debug__: raise RuntimeError('enable assertions')
s,k,T,L,r,gamma,sig,f0=map(R,('1.016','.104','2.70','2.21','1','.37','.254','.071'))
c=s-1;D=c/s+R(1,10**6);H=c+T*D
J=s*(2-r)/(4*r)
ell=s*(L-1)*(1-f0)/(2*L)-c-J*f0
x0=(s-2*k)/(2-s)

@cache
def upper_x(b):
    frac=min(f0,D*(1-b)/ell)
    debt=2*(D*(1-b)+c*frac+J*frac**2)/r/(1-frac)
    num=1+c-r*debt
    den=1-c-(2+r)*debt
    for z in range(1,100):
        v=R(z,1000)
        if (T*v-k)*(den-2*v)>num*v:
            return num/(den-2*v)
    raise AssertionError

def empty(box):
    a,b,t,w=[R(i,d) for i,d in zip(box[:4],box[4:])]
    left=1-H*(1-a)/k; right=left+H/(k*box[4])
    off=k-H+(T-upper_x(b))*D*b
    if k*right<=off:
        return 1
    choices=[right,left]
    if k*left<=2*off<=k*right:choices.append(2*off/k)
    z=max((k*y-off)/(sig*x0*y**2) for y in choices)
    assert 0<z<gamma
    ee=2*w/5
    if ee*(1-t*z/gamma)>(1+ee)*z*(1-t):
        return 2
    return 0

def check(path):
    lines=Path(path).read_text(encoding='utf-8-sig').splitlines()
    assert lines[-1]=='PASS'
    grids=[]
    for line in lines:
        if line.startswith('Grid'):
            L=line.split()
            grids.append((L[1],int(L[3]),int(L[5]),{}))
        if line.startswith('Summary'):
            grids[-1]+=tuple(map(int,line.split()[1:]))
        if line[0].isdigit():
            z=tuple(map(int,line.split()))
            assert len(z)==14 and z[:8] not in grids[-1][3]
            assert z[8]==z[11]-z[12]-z[13] and z[13]==19148401 and 0<=z[9]<=1000 and 5<=z[10]<=500
            grids[-1][3][z[:8]]=z[8:]
    ds=(6,8,4,4)
    todo=[x+ds for x in product(*(range(d) for d in ds))]
    vol=R(0);passed=[];omitted=[0,0,0]
    for rate,depth,roots,rows,total,absent,printed,pending in grids:
        assert roots==len(todo) and printed==len(rows)
        stack=todo;todo=[]
        visits=skip=0
        while stack:
            box=stack.pop()
            visits+=1
            v=R(1,prod(box[4:]))
            why=empty(box)
            if why:
                assert box not in rows
                vol+=v;omitted[why]+=1;skip+=1
                continue
            if box in rows:
                slack=rows.pop(box)[0]
                if slack<=10**6:
                    assert max(box[4:])>=depth
                    todo.append(box)
                else:
                    vol+=v;passed.append((slack,box))
                continue
            assert max(box[4:])<depth,box
            widths=[R(1,d*q) for d,q in zip(box[4:],(3,2,4,3))]
            j=widths.index(max(widths))
            z=list(box);z[j]*=2;z[j+4]*=2
            stack.append(tuple(z));z[j]+=1;stack.append(tuple(z))
        assert not rows and (visits,skip,len(todo))==(total,absent,pending)
        print('grid',rate,'visits',visits,'empty',skip,'carry',pending)
    print('passed',len(passed),'empty by reason',omitted[1:],'volume',vol)
    print('minimum',min(passed))
    assert not todo and vol==1 and min(passed)[0]>200000
    print('PASS')

if __name__=='__main__':
    check(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('b508-result.txt'))
