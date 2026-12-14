"""Check a scale-independent obstruction, using integer arithmetic and RUP only.
Run python -B rounds/R008/P/ray.py from any checkout. No solver or packages.
"""
from itertools import combinations
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
if not __debug__:
    raise RuntimeError("do not use -O")
ROOT = Path(__file__).resolve().parent
J = tuple(range(1, 29)) + (30,31,32,34,36,40,42,46,48,50,52,54,60)
def basis():
    # Variables 1..128 are the low row, 129..256 are the high row.
    A = lambda i: i
    B = lambda i: 128+i
    yield (B(8),)
    guards = {}
    primes = [l for l in range(2,65) if all(l%d for d in range(2,l))]
    for l in primes:
        for r in range(1,l):
            guards[l,r] = 257+len(guards)
        for r,s in combinations(range(1,l),2):
            yield (-guards[l,r],-guards[l,s])
    for j in range(1,65):
        if j<=60:
            yield (A(j),A(2*j))
        if j in J:
            yield (-A(2*j),-B(2*j),-A(j))
            yield (-A(2*j),-B(2*j),-B(j))
        for i in range(1,121-j):
            row = [A(j),B(i),B(i+j)]
            if i>j:
                row.append(B(i-j))
            row.extend(guards[l,i%l] for l in primes if j%l==0 and i%l)
            yield tuple(row)

def verify():
    initial = set(basis())
    data = [None]
    cnf = (ROOT/'ray.cnf').read_text('ascii').splitlines()
    assert cnf[0] == 'p cnf 739 412'
    for line in cnf[1:]:
        *row,end = map(int,line.split())
        assert end==0 and tuple(row) in initial
        data.append(tuple(row))
    assert len(data)==413
    rules = (ROOT/'ray.rup').read_text('ascii').splitlines()
    for line in rules:
        number,*fields = map(int,line.split())
        assert number==len(data) and fields.pop()==0
        k = fields.index(0)
        clause = tuple(fields[:k])
        assert all(0<abs(t)<=739 for t in clause)
        # Assume each literal of the new clause false, force until conflict.
        false = set(clause)
        for h in fields[k+1:]:
            assert 0<h<len(data)
            remaining = set(data[h])-false
            if not remaining:
                break
            assert len(remaining)==1
            false.add(-remaining.pop())
        else:
            raise AssertionError("no unit conflict at clause %d" % number)
        data.append(clause)
    assert data[-1]==()
    print("basis",len(initial),"used",len(cnf)-1,"RUP",len(rules),"empty",len(data)-1)
    for name in ['ray.cnf','ray.rup']:
        print(name,sha256(('\n'.join((ROOT/name).read_text('ascii').splitlines())+'\n').encode('ascii')).hexdigest())

def arithmetic():
    m = max(sum(3*j < 4*k <= 4*j for k in J) for j in J)
    assert m==7
    # Tail sum times 1.001 is covered by 0.1001. Use eta=0.102.
    s = sum(F(1,l*(l-1)) for l in (7,11,13,17,19))+F(1,22)
    assert s < F(1,10)-F(1,200) # <= log(1.1)
    base = [F(1), F(5,4), F(3,2), F(15,8)]
    weights = [8,2,4,1]
    eta = F(102,1000)
    def part(T,w):
        return T if T<=(1+eta)*w else T*eta*w/(T-w)
    z = [sum(c*part((1+eta)*v,w) for w,c in zip(base,weights))/15 for v in base]
    assert max(z)==1+eta
    C = F(74,100)
    assert F(2,3)*F(1001,1000)*max(z)<C
    g = F(1,4000)
    margin = (1-g)/60-4*g-3*4*m*C*g
    assert margin>0
    print("multiplicity",m,"max weighted threshold",max(z),"margin",margin)
    for logN,delta in ((38,0),(63,F(1,10000)),(187,F(2,10000))):
        assert F(584,10**6)*(4+g+delta)/logN < (g-delta)/4
        print("log N >=",logN,"excess",delta)
    print("PASS")
if __name__=='__main__':
    verify()
    arithmetic()
