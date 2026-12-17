# Finite checks for endpoint discrepancy and sparse sampling

These eleven programs test the finite identities used in `open-problems/residual-discrepancy.pdf` and `papers/sparse-sampling.pdf`, together with examples that limit stronger claims. A useful starting point is [sparse.py](sparse.py). It enumerates all eight query sets in a four-speed example where subsampling reverses the sign of the mean.

Run the following commands from this directory with CPython 3.11 or later. The recorded counts were reproduced with CPython 3.12.5. Each program is independent and uses only the standard library. It reads no external data, writes no files and stops on a failed check. The programs require assertions to be enabled.

```sh
python -I -B endpoints.py
python -I -B odd_kernel.py
python -I -B fibres.py
python -I -B blockers.py
python -I -B matching.py
python -I -B sparse.py
python -I -B interpolation.py
python -I -B probe_moments.py
python -I -B elimination.py
python -I -B grids.py
python -I -B translation.py
```

All comparisons use integers or rational numbers except one additional sine comparison in [endpoints.py](endpoints.py). That program first compares the signed multiplicities at the rational phases exactly. The seeds below specify reproducible samples. The remaining ranges are exhaustive unless a list of examples is given.

## Conventions and limits

A speed is a positive integer. At the common time $t$ a hit means $`\|vt\|\le 1/N`$, and avoidance requires strict inequality in the other direction. The threshold denominator $N$ is fixed during row deletion. The exact lonely runner question uses $N=n+1$ for $n$ speeds and accepts equality. Several tests below isolate arithmetic or combinatorial identities with a different $N$. Speeds retain their original gcd. Write $`L(x,y)=\max(x,y)/\gcd(x,y)`$.

An exit at $t=(m+1/N)/x$ belongs to row $x$ if a gap in the union of closed arcs starts there and $x$ is the smallest speed among the tied outgoing rows. A simultaneous incoming arc blocks that exit. At a rational centre of reduced denominator $d$, the representative in a specified table is its smallest multiple of $d$. These two choices serve different purposes.

The checks establish the listed finite equalities, inequalities and examples. They do not verify an asymptotic sampling rate, a uniform power saving, a near-cover hypothesis, the half-table conjecture or the general lonely runner conjecture.

## Endpoints and residue classes

### [endpoints.py](endpoints.py)

* For each $`4\le N\le12`$, take every subset $X$ of $`\{1,\ldots,9\}`$ with size from 1 to $`\min(4,\lfloor N/2\rfloor)`$. Compare both endpoint signs with an independent partition into open cells. With $`T=\max X`$, check shifts $h/(NT)$ for $h=-3/5,1/7,9/4$. The 1,623 tables give 50,130 endpoints, 1,008 tied locations and 150,390 shift comparisons.
* For $y=T+1,2T,3T+1$ check the multiplicities of $`my\bmod x`$ for every $`x\in X`$. At frequencies $ky$ with $k=1,N,3N+1$, compare the two signed phase counts from gaps and from jumps. There are 15,039 residue grids and 14,607 frequency comparisons. The additional real sine sums omit the common factor $`1/(2\pi ky)`$ and use absolute tolerance $`2\cdot10^{-10}`$.
* For the same nine $N$, take every pair $X$ in $`\{2,\ldots,9\}`$, $T=10$, $Y=(1,10,11,12)$ and either no shifts or $h=1/5,2/3$ together. Test $`N\langle my/x\rangle`$ with $`\langle\cdot\rangle\in[-1/2,1/2)`$ in each of $`[-1/4,2/3)`$, $`[-N/2,N/2)`$ and $`[-1,0)`$. Exclude $`x\mid my`$. Compare the full list of $m$ against the reconstructed lifts in all 1,512 cases. This residue identity also runs at $N=4,5$, where the two lists together contain six rows.
* In the signed examples, centre the mark by its average over **all** $m$ for each $x$, then sum over the selected lifts with weight $1/x$. Every mark still uses the full $X$. The two results below include the numbers of pairs and lifts.

| $`N,T`$ | $X$ | Read rows | $Y$ | Window | Shifts $h$ | Height filter | Signed sum | Pairs | Lifts |
|---|---|---|---|---|---|---|---|---:|---:|
| $10,100$ | $2,101$ | $101$ | $1$ | $`[-1/8,1/8)`$ | None | None | $-162/10201$ | 1 | 2 |
| $8,17$ | $5,7,13$ | $7,13$ | $9,11,17$ | $`[-3/2,3/2)`$ | $1/5,3/4$ | $`L\gt N`$ | $1269/8281$ | 6 | 18 |

### [odd_kernel.py](odd_kernel.py)

Let $M=5/2$ and $`P(u)=\mathrm{sgn}(u)(\min(|u|,r)-r\min(|u|,M)/M)`$. For each probe $y$, take $r=3/4$ for odd $y$ and $r=1$ for even $y$. Integrate the difference of the narrow and rescaled wide indicators over actual gaps. Compare this with the sum of $-2P(N(yt-n'))/(Ny)$ at owned exits, where $n'$ is the nearest integer to $yt$. Test both all probe centres and the mask keeping only the slowest representative in $Y$.

For $N=6,7,8,10,12$, take all triples $C$ in $`\{1,\ldots,8\}`$ and the first three entries of $(3,6,9,12,15,18)$ outside $C$ as $Y$. At $N=10$ add $(C,Y)$ equal to $((2,101),(1,7,14))$, $((31,202),(50,100))$ and $((1,4),(9,17))$. This gives 566 integrals, 564 nonzero, and 4,121 endpoint checks. A separate example at $(N,x,y,v)=(10,202,100,31)$ shows opposite probe phases at $m=14,6$ with matching gcd and parity labels but different ownership. The final polynomial identity uses $`K=1,\ldots,10`$, $p=a/(K+1)$ for $`0\le a\le K+1`$ and both binary values, giving 150 evaluations.

### [fibres.py](fibres.py)

Write $`g=\gcd(x,y)`$, $p=y/g$, $q=x/g$. The label is $`(\gcd(x,m),\gcd(y,n'),m\bmod A,n'\bmod B)`$. All multiplicities of the map $`j=pm-qn'\pmod{\mathrm{lcm}(x,y)}`$ are retained.

* Use $`1\le x,y\le18`$, every $`A\mid x`$ and $`B\mid y`$, and all residues of $m,n'$ modulo $x,y$. Check fibre size $g$ and equality of label counts at matching local data. At each prime use the capped valuation of $j$ and the required unit digits after division by the prime power. The 3,364 modulus choices give 394,384 labels, 232,268 fibres and 133,375 comparisons. At $(x,y,A,B)=(45,48,3,3)$, $j=3$ and $j=-3$ distinguish the conditional counts despite identical valuations and residues modulo 3.
* Use $N=10$, $`1\le x\le49`$, $`1\le y\le53`$, $`x\ne y`$, plus $(202,100),(101,2),(12,225),(32,316),(12,119)$. With $`A=\gcd(x,6)`$ and $`B=\gcd(y,10)`$ compare direct lifts and the residue construction for $`-5/2\le N(yt-n')\lt 5/2`$, excluding all $`q\mid j`$. This gives 2,553 grids and 27,345 lifts. For $`x,y\lt 22`$ also test units $`1\lt k\lt \min(60,\mathrm{lcm}(x,y))`$ congruent to 1 modulo $`\mathrm{lcm}(A,B)`$, giving 676,550 comparisons.

## Blocking and sampling

Here $`C=B\sqcup V`$ is the exit table and $Y$ is the disjoint probe table. The dynamic query set $E$ is a subset of $C$. The choices of representatives and the probe and exit rows are frozen before $E$ is read.

### [blockers.py](blockers.py)

At $N=8$ use every partition of five distinct speeds from $`\{1,\ldots,8\}`$ into two background rows $B$, one other row $V$ and two probe rows $Y$. The three extra cases appear below.

| $N$ | $B$ | $V$ | $Y$ |
|---|---|---|---|
| 10 | 202 | 31 | 100 |
| 10 | 1, 4 | 8 | 9, 17 |
| 11 | 7, 11, 13 | 3, 5, 9 | 2, 4, 8, 12 |

Use $M=5/2$, radius 1 for odd probes and $3/4$ for even probes, with a linear ramp of width $1/3$. Compare the sum over the union of blockers with the loss of owned exits and integrate the derivative exactly on 66,824 pieces. Among 12,996 readings in 1,683 tables, 2,229 are blocked. Thirteen have multiple blockers, each charged once. The three-centre check applies after the exit representative test, on 1,989 records. Test monotonicity at thresholds $1/2,1,3/2,5/2$ under multiplication by $2,3,5,6$ in 244,352 instances.

A separate matching test compares augmenting paths with the deficit over upward closed sets for all 4,096 pairs of subsets of the divisors of 12. Each divisor occurs at most once on each side.

### [matching.py](matching.py)

For $N=7,10$ use all triples in $`\{1,\ldots,13\}`$, with $T$ the largest row. In each gap starting at $t$, take the point halfway from $t$ to the earlier of the gap end and $t+h/(NT)$, for $h=1/6,1/3$. Check which rows hit after shifting back by $h/(NT)$, with colours given by the row and its numerator modulo $`\gcd(6,v)`$. This gives 13,792 gap readings. At $N=5$ the separate example $(8,28,35)$ shows a change of colour after replacing a row by the slowest representative.

The matching calculation uses all 512 signs on a $`3\times3`$ array and 400 sampled $`16\times9`$ arrays with seed 18074 and divisibility labels in $`\{1,2,3,6\}`$. It checks the charge inequality for 4,929 matched triples over 912 trials. A matrix test checks orthogonality of the binary Hadamard matrices of orders $2,4,8,16,32$ and the rectangle sum bound on all 65,808 pairs of row and column subsets at orders up to 8. Neither array experiment assumes a realization by integer speeds.

### [sparse.py](sparse.py)

For a record $a$, the set $`R_a`$ lists background blockers that exclude it. The disjoint set $`Q_a`$ lists admissible interior blockers. For a query $E$, each record contributes its signed weight at most once, giving

```math
\Xi(E)=\sum_a w_a\,\mathbf 1_{\{E\cap R_a=\varnothing\}}
                      \mathbf 1_{\{E\cap Q_a\ne\varnothing\}}.
```

Use $D=1$, $M=5/2$, $`\delta=1/32`$, $`r_y=1`$, and the strict height cut $`L\gt DN`$ on the three relevant pairs. Probe offsets obey $`\theta_d+\delta\le |u|\le M-\delta`$, where $`\theta_d`$ is $y$ divided by the smallest multiple of $d$ in $C$, or zero if none exists. Here $d$ is the reduced denominator of the probe centre. Interior blockers satisfy $`N\|vt\|\le1-\delta`$.

* With seed 18075, take 30 ordered samples without replacement from $`\{1,\ldots,114\}`$ at each $N=8,11$. Assign the first three rows to $B$, the next two to $V$ and the last three to $Y$. Add $(N,B,V,Y)=(10,(202),(31),(100))$ and $(8,(11,25),(13),(41))$. These 62 tables give 21,309 records. Of these, 8,933 have nonempty $`Q_a`$, and 1,730 have at least two such blockers.
* Enumerate all query sets for these tables and one abstract system on six labels. Check 10,016 one-row changes and 252 exact means and variance bounds under independent inclusion at $p=1/2,1/3,2/5,1/7$.
* On the four speeds $11,25,13,41$, enumeration gives $`\Xi(C)=1/732875`$ and $`\mathbb E\Xi(E)=-5249/117260000`$ at $p=1/10$. All four speeds are odd, so $t=1/2$ gives distance $1/2$ for every row. This example concerns sign preservation under sampling.
* On the abstract six-label system, take $r=2,4,6$ and $`s\in\{-r^4,-1,0,1,r^4\}`$. Alternate probabilities $`1/r\pm s/r^6`$, starting with the plus sign, and round down the cumulative sizes. Enumerate all $6!$ permutations for each of the 15 parameter pairs. The 10,800 trials check the 60 block marginals, allowing empty blocks. No independence between blocks is assumed.

### [interpolation.py](interpolation.py)

Three separate tests distinguish the perturbed nodes for $`\Xi`$ from the equally spaced nodes for simultaneous probe statistics.

1. With seed 468, at each integer $`2\le r\le8`$ take 40 samples of $`m=2+(i\bmod7)`$ distinct nodes, $`0\le i\lt 40`$, from $`1-1/r-s/r^6`$ with $`|s|\le r^4`$. Each polynomial has 12 coefficients sampled from $`\{-20,\ldots,20\}/21`$. Check the rational interpolant and its error bound at zero in all 280 trials.
2. For $r=2,4,6$ put eight equally spaced $p$ in $`[1/(8r),1/(4r)]`$, including both ends. Test the coefficient bound $`(8\ell)^{m-1}/(m-1)!`$ with $`\ell=8`$ on all 741 subsets of at least two nodes $1-p$ across these grids.
3. Supply a lower bound $u$ at a **common** interior point. With $r=1,2,4$, $u=1,1/2,1/16,1/1024$ and $`\delta=1/2,1/7`$, certify $`m=\lceil8r\log(80/u)\rceil`$ by rational exponential enclosures and check $`20(1-1/(8r))^m\le u/4`$ and $`m/\lceil8m/\delta\rceil\le\delta/8`$. These 24 tests assume $u$. Establishing such a common point requires a separate argument.

### [probe_moments.py](probe_moments.py)

At each $N=5,9,14$ use the five speed sets $(1,2,3,4)$, $(2,4,7,9,13)$, $(3,5,8,10,17)$, $(11,13,17,19,23)$ and $(6,10,15,21,35)$. Integrate exactly by partitioning time at every hit endpoint. The 348 ordered covariance entries include 72 diagonal terms, leaving 276 entries for distinct pairs.

For each cutoff $D=1,2,4$, remove $`H_i=\{v:L(i,v)\le D\}`$ separately for each probe $i$. Check the neighbour correction inequality over every nonempty set of remaining rows and $z=0,2/5,1$, giving 3,753 comparisons. Sample outside $`H_i`$ with independent inclusion probabilities $`(1+(v\bmod4))/7`$. The time statistics use $`N(B_i-2/N)`$ times either the avoidance indicator or the positive part of the number of hits minus one. Count all rows even at coincident centres. The 216 probe laws enumerate 2,802 subsets. The program verifies both means, the linear correction for each subset, the exact variance of the correction and variance bounds for both statistics.

## Elimination and translated offsets

### [elimination.py](elimination.py)

For $`1\le v,x,y,z\le10`$ and $H=1,2$, pair relations $av+by+cx=0$ and $Av+Bz+Cx=0$. Coefficients have magnitude at most $2H$, with $`bcBC\ne0`$. Require $`\gcd(v,y)=\gcd(v,z)`$ and $`|c|,|C|`$ in the same dyadic interval $`[K,2K)`$. Retain repeated rows and every admissible label. The vector $(aC-Ac,bC,-Bc)$ eliminates $x$. The program checks divisibility and the multiplicity bound $`1+\lfloor4H\gcd(c,C)/K\rfloor`$ after fixing the signed decomposition.

Among 243,812 paths, 62,476 have $y=z$, and 41,972 have zero first coordinate. For 4,836 groups with fixed $`v,H,y,z,K`$ and vector, more than one value of $`\gcd(c,C)`$ occurs. This local test omits the real band restriction and the choice of one label per edge used in asymptotic counting.

### [grids.py](grids.py)

At $t=(m+1/N)/x$, write $`1/N+dt=s+u/N`$ and $`1/N+ht=l+w/N`$ with nearest integers $s,l$. Both window endpoints count.

* For $N=8,14,22,30$, $`7\le x\le102`$ and $`-\min(x-1,22)\le d\le22`$ with $`d\ne0`$, compare multiplicities at $(q,xu)$ for $`|u|\le3`$, where $q$ is the reduced denominator of $s/d$. There are 16,352 cases and 379,951 points.
* For $N=8,22$, $`13\le x\le76`$ and all ordered distinct nonzero $`d,h\in[-12,12]`$, require $dl=hs$, $`|u|\le3`$, $`|w|\le7/8`$ and $`\Delta=qm-x(qs/d)\ne0`$. Check the full counts at $`(q,\Delta,xu,xw)`$ against the unit-group multiplicities. The 70,656 cases give 94,747 lifts and 3,402 repeated keys. These tests precede the representative and height filters.

### [translation.py](translation.py)

Take $N=64$, $M=5/2$, $`\delta=1/16`$, $p=1/7$ and offsets $(1,14,26,38,53,74,85,97)$. Use exit offsets $(1,14,53,97)$, $(1,14,26,38)$ and $(1,26,53,85)$ in turn, with the remaining offsets as probes. The radius is $3/4$ for odd probe offsets and 1 for even ones. Integrate the continuous model directly in time and over residue branches. Check the zero-residue linear term separately. Across 48 pairs, 701 pieces include a nonzero residue and 226 have multiple hits. These classes may overlap. The three exact totals have signs $+,-,+$ in the order shown.

For the untrimmed directional identity, use each distinct $`\beta=d/h`$ from nonzero unequal integers of magnitude at most 12, each $M=5/2,3,9/2$ and each radius $3/4,1$. Pair $`\beta`$ with $`1-\beta`$. The 1,086 sums are positive. This calculation does not bound the error in passing from discrete endpoints to the integral model.
