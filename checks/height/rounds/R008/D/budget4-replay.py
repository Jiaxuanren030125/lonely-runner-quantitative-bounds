"""Repeat A's plus-four checks through Q's independent RUP checker."""
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise RuntimeError('assertions required')
ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'A'))
import budget4

def main():
    check = run_path(str(ROOT.parent/'Q'/'budget-replay.py'))['one']
    check.__globals__.update({'A':budget4, 'ROOT':ROOT})
    total,nrows,nsteps = 0,0,0
    for c in range(31,170,2):
        rows,steps = check(c)
        print(c,rows,steps,flush=True)
        total += 1
        nrows += rows
        nsteps += steps
    assert total==70 and nrows==461881
    print('PASS',total,nrows,nsteps)

if __name__=='__main__':
    main()
