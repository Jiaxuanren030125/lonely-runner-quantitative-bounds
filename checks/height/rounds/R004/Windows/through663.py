"""Verify the residual N after offsets 1,3,...,13 for the 2N window."""
from prime_window import isprime, FLAG
from larger_offsets import gen, cdcl, check

def covered(n):
    return any(isprime(2*n+c) and (c in (3,5) or n>=4*c) for c in range(1,14,2))

def run():
    if not __debug__:
        raise SystemExit('Run without -O')
    missed=[n for n in range(2,664) if not covered(n)]
    print('N left after the 7 prime offsets:',missed,flush=True)
    for n in missed:
        ds=[k for k in range(15,34,2) if isprime(2*n+k)][:2]
        assert len(ds)==2
        out={}
        for i,c in enumerate(ds):
            for cc in gen(n,0,c,26,4,7,cap=True):
                renamed=tuple(x+i*10*FLAG if x>=FLAG else x-i*10*FLAG if x<=-FLAG else x for x in cc)
                out[renamed]=None
        cs=list(out)
        steps=check(cs,cdcl(cs,15000))
        print(n,ds,len(cs),steps,flush=True)
    print('PASS')
if __name__=='__main__':run()
