"""Verify the LP witnesses obtained after applying D's tightened fees."""
from certificate import ROOT,Counter,verify_file

def jobs():
    out={}
    for row in (ROOT/'left-3.txt').read_text('ascii').splitlines():
        n,a,b,c,d,*E=map(int,row.split())
        assert n not in out and E==sorted(set(E)) and E
        out[n]=[(a,b,c,d),set(E),None]
    for row in (ROOT.parent/'D/fees.txt').read_text('ascii').splitlines():
        if not row.strip():continue
        n,*K=map(int,row.split())
        assert len(K)==4 and n in out and out[n][2] is None
        assert all(k>=0 for k in K)
        out[n][2]=dict(zip(out[n][0],K))
    return out

def verify(require=True):
    data=jobs()
    counts=Counter()
    left=[]
    for n,(C,U,extra) in data.items():
        path=ROOT/'after'/('%d.json.gz'%n)
        assert extra is not None
        cnt=verify_file(n,C,U,path,extra)
        counts.update(cnt)
        if U:left.append((n,C,sorted(U)))
    print('N',len(data),'totals',dict(counts),'left',left)
    if require:assert not left
    if not left:print('PASS')
    return left

if __name__=='__main__':
    verify()

