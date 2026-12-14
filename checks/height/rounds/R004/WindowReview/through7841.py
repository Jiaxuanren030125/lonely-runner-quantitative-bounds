"""Use the offset table up to c=33, then three fixed n with c=35."""
from collections import Counter
import finite,times
if not __debug__:raise RuntimeError('assertions required')

def run():
    P=set(range(2,16001))
    for p in range(2,127):P.difference_update(range(p*p,16001,p))
    offsets=Counter()
    left=[]
    for N in range(4776,7842):
        first=next(m-2*N for m in range(2*N+1,16001) if m in P)
        if first>33:left.append(N)
        offsets[first]+=1
    assert left==[4776,6427,7054] and max(offsets)==35
    assert P.isdisjoint(range(2*7842+1,15727)) and 15727 in P
    print('offsets',dict(sorted(offsets.items())),flush=True)
    stats=Counter()
    for N in left:
        npr=3 if N==6427 else 2
        primes=sorted(p for p in P if p>2*N)[:npr]
        assert len(primes)==npr and all(p-2*N<=N//4 for p in primes)
        assert primes==finite.model(N,43,True,npr)[0]
        result=finite.solve(N,43,True,500000,npr)
        assert result,N
        stats['clauses']+=result[0]
        stats['RUP']+=result[1]
        stats.update(times.test(N,43,True,npr))
    print('PASS 4776..7841',len(left),dict(stats))
if __name__=='__main__':run()
