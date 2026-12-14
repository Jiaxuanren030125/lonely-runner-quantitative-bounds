"""Four larger affine prime offsets. Generate audited clauses, certify by RUP."""
from collections import Counter
import subprocess,sys,os
from uuid import uuid4
import clauses
from finite import ROOT,DEFAULT,verify
if not __debug__:raise RuntimeError("assertions required")

def prove(c,n,s,w,lim,budget):
    raw=clauses.component(n,s,c,w,lim)
    return prove_raw(raw,budget)

def prove_raw(raw,budget):
    labels=sorted({abs(t) for row in raw for t in row})
    assert all(labels)
    ids={x:i for i,x in enumerate(labels,1)}
    cs=[tuple(ids[t] if t>0 else -ids[-t] for t in row) for row in raw]
    assert all(tuple(labels[v-1] if v>0 else -labels[-v-1] for v in row)==old for row,old in zip(cs,raw))
    src=f'p cnf {len(ids)} {len(cs)}\n'+''.join(' '.join(map(str,row))+' 0\n'for row in cs)
    tmp=(ROOT/(uuid4().hex+'.lrat')).resolve()
    assert tmp.parent==ROOT and not tmp.exists()
    exe=os.environ.get('CADICAL',str(DEFAULT) if DEFAULT.is_file()else 'cadical')
    try:
        args=[exe,'--lrat','--no-binary','-q','-c',str(budget),'-',str(tmp)]
        cert=subprocess.run(args,cwd=ROOT,input=src.encode('ascii'),capture_output=True)
        if cert.returncode not in (0,10,20):raise RuntimeError(cert.stderr.decode()[:400])
        if cert.returncode!=20:return None
        return len(cs),verify(cs,tmp)
    finally:
        if tmp.exists():tmp.unlink()

def run(cs=(15,17,19,21)):
    for c in cs:
        stats=Counter()
        first={}
        for n in range(256,264):
            for a,w,lim in [(n,52,23),(n+64,64,31),(n+192,76,43)]:
                result=prove(c,a,8,w,lim,300000)
                if result:break
            assert result,(c,n)
            first[a%8]=a
            print('affine',c,a,w,lim,*result,flush=True)
            stats['affine']+=1
            stats['clauses']+=result[0]
            stats['RUP']+=result[1]
        expected=[n for n in range(4*c,max(first.values())) if n<first[n%8] and clauses.prime(2*n+c)]
        for n in expected:
            for w in (28,44,64,90):
                result=prove(c,n,0,w,7,250000)
                if result:break
            assert result,(c,n)
            print('fixed',c,n,w,*result,flush=True)
            stats['fixed']+=1
            stats['clauses']+=result[0]
            stats['RUP']+=result[1]
        assert stats['affine']==8 and stats['fixed']==len(expected)
        print('PASS',c,dict(stats),flush=True)
if __name__=='__main__':
    if sys.argv[1:]:run(list(map(int,sys.argv[1:])))
    else:run()
