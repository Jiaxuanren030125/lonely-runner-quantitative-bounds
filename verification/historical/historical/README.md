# Finite arithmetic behind the four- and five-row arguments

This collection reconstructs selected calculations from the historical R017 analysis. Each file runs independently and uses integers or exact rational numbers. Random choices in the cubic test use a fixed seed. The historical unequal-width estimates, cubic and quartic models are retained for comparison. The current paper derives its surface bounds separately.

From this directory, run the group with `python -I -B ../run.py historical --verbose` or run a single file, for example `python -I -B cells.py`. Each script contains its own assertions. All stated ranges include both endpoints unless a strict inequality is shown.

## Actual times and local arithmetic

For distinct positive integer speeds starting together, a hit at threshold denominator $N$ means $`\|vt\|\le 1/N`$. Time lies on $`\mathbb R/\mathbb Z`$. An isolated contact has measure zero but matters for a closed test. For the usual conjecture $N=n+1$, where $n$ counts the speeds, equality at the target distance is allowed. These experiments retain the speeds and their gcds unless a normalization is explicitly indicated.

### [Triple intervals and a fourth probe](cells.py)

Put $h=(x,y,-z)$ and $v=g(za,zb,xa+yb)$. Retain the nearest-integer vector $m$ if $`h\cdot m=0`$ and the three centres $`m_i/v_i`$ are distinct modulo one. The scan at the fastest row's centres is compared with an independent sweep over all endpoints and intervening open cells.

* The triple tests use $`1\le a\le10`$, $`a\lt b\le15`$, $(x,y,z)$ in $`\{(1,1,1),(2,1,1),(2,3,2),(3,5,4)\}`$, $`g\in\{1,3\}`$ and $`N\in\{5,7,9\}`$. The 2,280 partitions contain 10,760 positive-length cells and 1,720 isolated points. The script checks reflection in time and $`(v/\gcd v)\times m=Jh`$ with the projected divisibilities.
* For each distinct $`(h,q,v/\gcd v\bmod q)`$ with $q=2,4,6,9,12$, the script enumerates all $r$ with $`h\cdot r=0\bmod q`$. Each value of $J$ in $`(v/\gcd v)\times r=Jh\bmod q`$ occurs $q$ times. There are 545 such tests and 49,350 residues.
* For the fourth row use $g=6$, $(a,b)=(47,71),(89,157),(139,151)$, the triples above except $(2,1,1)$, and $N=37,71$. The script takes six listed vectors $`a_0`$, adds $317h$, and forms $`u=(a_0+317h)\cdot v/q`$ for $q=1,2,3$. It excludes nonpositive and repeated speeds. Every retained representative satisfies $`\max(q,\|a_0\|_2)\lt N/10`$. The phases are $0,1/q,1/(qN),1/(2q),1/7$ in that order, including equivalent phases. For a nearest offset $r$ to $`-q\theta`$, the predicted fourth label is $`((a_0+317h)\cdot m+r)/q`$ when integral and when the interval test holds. Both offsets are tested at ties.
* Restricting the fourth test to positive-length triple cells gives 61,920 trials, 19,311 positive overlaps, six endpoint-only contacts, 24,984 incompatible lifts and 12,384 phase ties. These are local lift comparisons. They do not evaluate an asymptotic area error or prove concentration.

### [Integer lattice projection](lattice.py)

For each decreasing triple $v$ from $`1,\ldots,33`$ and $N=5,7,11,17$, scan the interior fastest-row labels and retain positive-length, distinct-centre cells. Set $h$ equal to the primitive vector parallel to $`v\times m`$. A Bézout basis of its integral kernel is Gauss reduced in a rescaled inner product. The script checks the squared minima against the squared covolume and tests projections of the short vector $M$. With $`g=\gcd v`$, the integer multipliers $`J,K`$ satisfy $`(v/g)\times M=Jh`$ and $`M\times m=Kh`$. Of 42,806 cells, 21,162 have $J=0$. The remaining 64,932 pair tests include 546 cases with a nontrivial common divisor of $J$ and the reduced projected determinant $D$.

### [A Chinese remainder construction and time sweeps](crt.py)

For $N=32,64,128,256$ the construction takes the first $3s$ primes in $`(N/2,N]`$, with $s=1,2,3,4$ respectively. Three congruence classes force $`p\mid A`$, $`q\mid A+1`$ and $`r\mid 2A+1`$ in the three groups. The speed table has $N-1$ rows, gcd one, and minimum distance exactly $`1/N`$ at $`t=1/N`$. For each of 100 triples the script finds a separate integer $k$ and verifies the hits at both ends of $`[(k+0)/A,(k+1/100)/A]`$. The coefficient-weighted nearest integers reduce from $(k,k,-2k)$ to $(1,1,-2)$. Thus these examples test a limitation on arguments that ignore the original speed height. The group sizes here are finite choices.

A separate sweep uses $N=32$ with rows $`1,\ldots,31`$, $60j$ for $`1\le j\le15`$, or $`110,\ldots,134`$, and $N=64$ with $`j^2+17`$ for $`1\le j\le24`$. It checks 32,040 intervals, 150,272 inverse identities for $`2\le k\le N/4`$, and 19,318 exterior-product tests on subsets of two to four rows from the first six distinct centres. The all-multiples table has zero inverse and exterior tests after the stated filters. Its intervals still enter the moment checks.

### [First digits and common prime windows](digits.py)

The digit is $`(u-u^p)/p\bmod p`$. The first test starts with $N=7,13,19$, initial $u=701,1301$, $`v_0=211,307`$, and $(a,b,c)=(1,1,1),(1,2,3),(2,3,5),(2,4,5)$. Increase $u$ to the first value with $`c\mid au+bv_0`$ and use speeds $`(u,v_0,(au+bv_0)/c)`$. For $p=3,5,7,11,13$ omit divisors of $abc$. The 48 configurations give 17,088 local points and 4,716 actual labels. The first-digit relation is checked at 21,066 actual label-prime pairs.

For primes in $`(L,2L]`$ with $L=17,29,47$, take their product $P$ and choose $E$ divisible by $P$ and congruent to one modulo the lcm of the $p-1$. The script compares $`u^E`$ and $`u^p`$ modulo $`p^2`$ for $`-2p\le u\le2p`$. It then uses $N=7,13$ and $(a,b,a+b)$ with $a=307,1009$ and $b=149,211$. Of 27,892 label-prime pairs, 26,932 survive the unit filter and 20,970 pass all five simplicity tests. The latter give 104,850 determinant checks. These algebraic identities impose no distribution law on hit labels.

## Section dimensions and margins

For capacities $`k=(k_1,\ldots,k_r)`$ let $`R_j`$ count integer vectors $`0\le e_i\le k_i`$ with $`\sum e_i=j`$. At total degree $s$, set $`v=\min(s,\sum k_i-s)`$, $`R=R_s`$ and $`T=vR-\sum_{j\lt v}R_j`$. For a tail $`(e_3,\ldots,e_r)`$ let $r'$ count compatible first two coordinates. The auxiliary order $B$ is the sum of $`\binom{r'}2`$ over tails. The four- and five-row comparisons concern selected column labels. Their extraction does not put those selected rows at a common time.

| Check | Domain and result |
|---|---|
| [Integer basis](basis.py) | One to four coordinates of capacities $`0,\ldots,3`$, or five coordinates of capacities $`0,\ldots,2`$. Keep boxes whose maximum level size is at most 35. Every level is tested, giving 3,652 sections of combined rank 18,387. Fraction-free inversion checks unimodularity and 100,174 vanishing high-degree coefficients. For $`m\in\{0,1,2,3\}^4`$ and $`\max m_i\le f\le M=\sum m_i`$, the script tests 1,122 shifts at $`k=M+2,\ldots,M+9`$. |
| [Four-row capacity ceiling](ceiling.py) | All ordered capacities $`0,\ldots,12`$ and all totals. With $`K=\sum k_i`$ and $`Q=(103+\sqrt{129})/40`$, all 714,025 sections satisfy $`QT+B\le KR`$ with equality only for $K=0$. A separate check of balanced pairs with $`2\le 2b\le 2a\le60`$ covers 465 integer-integer and 435 each of the other three parity patterns. This comparison uses a single ratio and the full section. |
| [Four-row witnesses](capacities.py) | For $(K,K,L,L)$ compare direct counts with closed formulas at $`1\le L\le K\le35`$. Test seven fixed choices analytically by integer sums, without generating the large determinants. See the table below. |
| [Unequal-width surfaces](surfaces.py) | Reconstruct the four historical profiles by truncated powers and finite differences at even $`k=64,\ldots,78`$ for $`1\le f\lt \sum m_i`$. Add the coordinate-degree-at-least-three case. Check the resulting bounds on the four vertices of $`2\lambda+\ell+2c\le.144`$ in the nonnegative orthant, then on the six vertices after also imposing $`\lambda\le.003`$. Both modulus endpoints are tested for the quadratic comparison. |
| [Five-row quotients](slices.py) | Enumerate all 210,681 tuples of $(16,16,8,8,8)$, comparing degree 28 with convolution. Then use widths $(x,x,y,y,z)$ for $(x,y,z)=(4,2,2),(7,3,4),(8,4,2),(10,6,6)$, nine listed degree profiles, $`\max m_i\le f\lt \sum m_i`$ and $`24\le k\le30`$. The 1,624 shifted sections include 980 below centre, 84 central and 560 above centre. The cyclic averages cover $`\{1,2,3\}^5`$ and $(1,2,17,3,3)$. |

### Fixed four-row witnesses

Each row below has positive $`Q'T+(1-\varepsilon)B-2(K+L)R`$ at the origin in parameter space. The number of auxiliary layers is $J$. Different finite witnesses for the same exponent are kept separate.

| $Q'$ | $K$ | $L$ | $`\varepsilon`$ | $`J/R`$ |
|---|---:|---:|---:|---:|
| 2.896 | 40 | 20 | .02 | 500 |
| 2.86 | 1,000 | 600 | .0005 | 20,000 |
| 2.859 | 25,000 | 14,750 | .00004 | 250,000 |
| 2.859 | 50,000 | 30,000 | .00001 | $`10^6`$ |
| 2.85895 | 850,000 | 500,000 | .000001 | $`10^7`$ |
| 2.85894542 | $`10^9`$ | 589,454,000 | $`10^{-9}`$ | $`10^{10}`$ |
| 2.85894542 | $`10^9`$ | 589,450,000 | $`10^{-10}`$ | $`10^{11}`$ |

At $Q'=2.856$ and $(K,L)=(1000,600)$ the same constant is $-5631624824/5$. Including the $`\lambda`$ term at $`\lambda=.003`$ raises the comparison to $218932280$. The historical surface buffers $.016$ and $.013$ and the unrelaxed matrix margins $.102$ and $.093$ concern two different extractions. They are exponents in counting arguments.

The five-row test gives $(R,T,B)=(9753,172620,62874)$. The five-row constant at $2.813$ is $41433/25$ and at $2.856$ is $453999/50$. Their difference is exactly $`.043T`$. A positive isolated determinant calculation at the lower value gives no conclusion about all four-coordinate projections at that threshold.

## Local polynomial models

* [Quadratic forms](kernel.py) first enumerates all six edge residues modulo $`G=2,\ldots,7`$. Requiring both the gradient and the value at $(1,1,1,1)$ to vanish leaves 119 primitive patterns. At even moduli another 48 patterns pass the gradient test alone. Then for $`G=2,\ldots,36`$ use every $`(r,s)\bmod G`$ with $`\gcd(G,r,s)=1`$ and third residue $-r-s$. Three integral lifts give 13,540 zero and 26,489 nonzero determinants. All 65,219 normalized unit kernel vectors satisfy the matching congruences with modulus $`G/\gcd(G,2d_jd_k)`$ for the two other matching gcds. Removing the factor two fails on 3,408 vectors for the first matching.
* [Cubic forms](cubics.py) uses seed 115225, 25 listed moduli between 2 and 125, three construction rules and 20 samples per rule. The 1,500 nonzero cubics include 900 at even moduli, 518 nonunit scales and 504 cases where both mixed coefficients $M$ vanish. In 436 cases the remaining constant term is not divisible by $`G^3`$ without the derivative terms $`P,Q`$.
* [Quartic forms](quartics.py) uses every nonzero triple in $`\{-2,\ldots,2\}^3`$ as weights on the three squared matching products. Three diagonal scalings give 372 models including 54 with zero central coefficient. The 216 perturbations use $q=4,9,13,29,36,377$, three listed weights, three scalings and four perturbation orders. The identities tested concern those models and their shifts.
