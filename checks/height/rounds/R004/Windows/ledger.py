"""Network check of just the public K=18 ledger, not the sieve."""
from collections import Counter
from csv import DictReader
from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from decimal import Decimal, localcontext
from urllib.request import urlopen

url='https://raw.githubusercontent.com/silverdavi/lonely-runner/k18/data/k18_primes.tsv'
with urlopen(url, timeout=30) as stream:
    raw=stream.read()
rows=list(DictReader(raw.decode('utf-8').splitlines(), delimiter='\t'))
ps=[int(row['q']) for row in rows]
claimed={31,37,53,71,73}|{q for q in range(127,734)
             if q not in (139,229,233) and all(q%d for d in range(2,isqrt(q)+1))}
assert len(ps)==102 and set(ps)==claimed
states=Counter(row['status'] for row in rows)
assert states=={'CERTIFIED':84,'CERTIFIED-BYHAND':18}
D=lcm(*range(2,20))
assert D==232792560 and gcd(D,prod(ps))==1
with localcontext() as ctx:
    ctx.prec=36
    logsum=Decimal(D*prod(ps)).ln()
print('sha256',sha256(raw).hexdigest())
print('status',dict(states))
print('gates',len(ps),'routes',dict(Counter(r['route'] for r in rows)))
print('log of product',logsum)
print('No gate proof or artifact digest checked.')
