"""Replay all extra targets with the A/rays.py CNF and RUP checker."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("assertions required")
ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'A'))
import rays


def table():
    for line in (ROOT/'roots.txt').read_text('ascii').splitlines():
        T,a,s,r,*J = map(int,line.split())
        assert 1<=s<=a<T and a%4==0 and r==-1
        assert J==sorted(set(J)) and 1<=min(J)<=max(J)<=T//2
        yield T,a,s,r,tuple(J)


if __name__=='__main__':
    jobs = tuple(table())
    assert len(jobs)==22
    rays.ROOT = ROOT  # temporary LRAT files go here
    rows = [rays.prove(*job) for job in jobs]
    print('PASS',len(rows),sum(x for x,y in rows),sum(y for x,y in rows))
