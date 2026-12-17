# Independent mathematical audit of the endpoint discrepancy

This is an internal mathematical review of the December 2026 research edition 2.0 of
*Residual Discrepancy at Exposed Endpoints*, including its section on blocked endpoints.
The checks below use the manuscript's theorem labels so that they also
identify the arguments after renumbering.

**Verdict.** The reviewed arguments support the stated necessary
conditions, conditional on the companion inputs listed below.
I found no remaining error in the endpoint-to-sampling argument.
The unproved step is to suppress the signed discrepancy on a single
admissible cut of each putative failure sequence. The findings do not
settle H or the Lonely Runner Conjecture.

| Manuscript labels | Finding |
| --- | --- |
| 1.1 `foldres:graph`, 1.2 `foldres:count`, 1.5 `foldres:endpoint`, 1.6 `foldres:pair`, 1.8 `foldres:inverse` | The arithmetic estimates allow arbitrary heights. The endpoint estimate must precede any restriction to an arbitrary subset of owners. |
| 4.3 `residual:input`, 2.3 `residual:main`, 8.1 `residual:cut` | The two majorities, oriented test, binary test and special cut are compatible. After ignoring $o(N)$ probes, the unscaled minimum crossing height on that special cut tends to infinity. |
| 5.2 `residual:tail`, 8.2 `residual:fixedexample` | The raw wide-arc estimate needs control of repeated centres. A restricted pool of probes can force a bounded ratio across every cut. |
| 6.3 `residual:band`, 7.1 `residual:kernel`, 7.3 `residual:bits` | The linear band is a band of multipliers of a probe speed. A fixed finite set of binary tests suffices after the filters and real cutoffs have been fixed. |
| 9.1 `residual:expclaim`, 10.1 `residual:extra`, 10.3 `residual:witness`, 10.5 `residual:witnessalternative` | The orders of the averaging scales and the unit digits in the joint residue law are essential. The stronger lower bound on one pair height retains a separate alternative. |
| 4.1 `residual:jointext`, 12.4 `supp:Bzero`, 12.2 `supp:full`, 14.1 `supp:capacity` | The extended first moment justifies the structured cancellation. The signed sum counts obstructed records once. |
| 13.1 `supp:moment`, 14.2 `supp:influence`, 15.1 `supp:polynomial`, 15.3 `supp:random` | The moment concerns distinct centres. Random blocks use the same frozen records and a common perturbation of their sizes. |

The following SHA-256 digests identify the reviewed TeX sources before assembly.
Numbers refer to the combined manuscript with the arithmetic estimates first.

| Source section | SHA-256 |
| --- | --- |
| Reduced heights and rational centres | `95dafbcdbec6aebd6ede6b2ef677d6002c6f2d73eeb6983914493c11435e00ab` |
| Endpoint tests and implications | `16234af23a9c73caa9fdeda72df70912fe15526fa5565c972eb1b77f33064530` |
| Blocking and sampling | `c4439f4fd6c13cd4ffa874536ea708d4b2c65702fb3e322615874d8dc134a189` |

## Scope and conventions

Let $W$ consist of $`n\le N`$ distinct positive integer speeds starting
together. A hit includes both endpoints of $`\|vt\|\le 1/N`$ on the
unit circle. The quantity $`G_N`$ is the measure of strict avoidance.
In the exact Lonely Runner Conjecture $N=n+1$ and equality is allowed
for a lonely time. A sequence with $`G_N\to0`$ need not disprove the
conjecture. The half-table assertion H asks for absolute constants
$`K,\rho_0,c_0\gt 0`$ such that for every sufficiently large $N$ and
every table with $`G_N\lt c_0`$, **every** $`\lceil N/2\rceil`$-row subset
contains at least $`\rho_0 N^2`$ ordered distinct pairs of reduced
height $`L(x,y)=\max(x,y)/\gcd(x,y)\le KN`$.

The paper tests consequences of failure of H. I checked the passage
from that hypothesis to the admissible cuts, the arithmetic of the
signed observations, and the connection to the sparse sampling test.
Existence of an input satisfying the failure hypothesis remains open.

## What has to be supplied by the companion proof

| Input | Content used here | Boundary of this review |
| --- | --- | --- |
| § *An actual subfamily of polynomial height*, minimality corollary | Actual near-cover subsets at the same $N$, with polynomial height after common division and uniformly positive avoidance following each fixed proportional deletion | I use the height theorem as an input. I checked the minimality extraction and the effect of division. |
| § *Separating additive structure from a near cover*, successive removal, joint estimate and direction comparison | Small residual energy, structured prefixes with vanishing tail, joint retained first moment and a lower bound by a constant times the least directional avoidance | I checked the hypotheses at the application. This review does not establish the comparison of homogeneous spaces. |
| § *Arbitrary colours at a common time*, common-time comparison | Weighted estimate uniform up to any fixed retained phase width | Needed for the extension in the lemma *Range of the first moment*. |

These uses occur before any hypothesis on the number of pairs below a
superlinear power. Invoking a whole-table result at exponent $2.856$
would not justify a sparse-pair hypothesis on the complement here.
The arithmetic estimates on rational centres in *Residual Discrepancy*
itself allow arbitrary heights and common divisors.

### Arithmetic estimates

For the graph estimate take the induced subgraph maximizing the
number of oriented edges divided by the $3/2$ power of its size $m$.
For a subset of relative size $x$, let $t$ be its edge-marginal mass
and $w$ the probability of both endpoints belonging to it. Extremality
applied to the subset and its complement gives
$`w^{2/3}+(1-2t+w)^{2/3}\le1`$. For $`t\le1/2`$, concavity at
$`w=t/\sqrt 2`$ gives $`w\le t/\sqrt 2`$. Also $`x\le2t`$ and hence
$`w\le4t^{3/2}`$. Adjoining a random subset of the complement of equal
size for $`x\le1/2`$ gives $`xt\le(2x)^{3/2}`$, so $`t\le4\sqrt x`$
for all $x$.

Write $`L_0`$ for the mean log product of numerator and denominator
after dividing by $`\prod_p p^{k_p}`$ for valuation medians $`k_p`$, and $`S_0`$ for the sum of
the positive excesses of each prime's contribution over its entropy.
Fixing the valuations with positive excess and dividing them out
leaves at most $4z$ possible rationals per group with product at
most $z$, by spacing in the two rescaled intervals. Apply the marginal
bound to the union of these events with $`z=mr e^{-u}`$ in each group
of mass $r$. The tail is bounded by $`8e^{-u/2}`$. Integration and
entropy subadditivity give $`L_0\ge\log m+S_0-O(1)`$. In the reverse
bound, the valuation cuts above and the entropy comparison split at
$`p^{-3/4}`$ and $`10^{-3}`$ give $`L_0-\log D\le0.9S_0+O(1)`$, where
$D$ bounds the geometric height on edges. The small terms are
summable since $`\sum_p p^{-9/8}\log p\lt \infty`$. Thus $`m\ll D`$.
For dyadic rows $r$ bins apart the estimate gains $`2^{-r/4}`$ after
passing to ordinary height and taking square roots. This justifies
the unrestricted pair count used in widening and in the inverse
estimate.

### Extraction and the two majorities

Negate H using successive $K=j$, mass threshold $1/j$ and avoidance
threshold $1/j$. The violating half $`A_0`$ then meets every progression
$`d[KN]`$ in $`o_K(N)`$ elements for each fixed $K$, uniformly in $d$.
Indeed, an intersection of size $q$ already gives $q(q-1)$ qualifying
ordered pairs. If an actual subtable is divided by $g$, a progression
in it lifts to $`gd[KN]`$ in the original table. The original complement
of $`A_0`$ has at most $`\lfloor N/2\rfloor`$ rows. This proves the bound
$`N/2+o_K(N)`$ on each such window after extraction even when much of
$`A_0`$ was deleted. Haar measure and the reduced heights of surviving
pairs are invariant under the common division.

The minimality argument minimizes the limiting row density among
near-cover subtables on **all subsequences**. A diagonal sequence
attains the infimum. A fixed proportional deletion yielding arbitrarily
small avoidance on a further subsequence would lower this infimum.
Thus every such deletion has an eventual uniform lower bound. This is
the source of actual uncovered mass in the proof.

I checked the following steps behind the two strict majorities.

1. On the scale $T$ of the $`\lceil N/4\rceil`$-th largest speed, a
   positive mass at infinity could be separated from the rest by a
   ratio tending to infinity, at a cost of $o(N)$ intermediate rows.
   The separated upper part has at most $N/4$ rows. On the intermediate
   averaging scale, its retained count has mean at most $1/2$ while
   avoidance of the slower rows changes by $o(1)$ in $`L^2`$. Near
   coverage and minimality contradict the resulting product estimate.
2. After removing the mass at zero on this same scale, the fast rows
   $`W_f`$ have mean retained count at least $1-o(1)$, by averaging
   against the avoidance of the slow set $Z$. Equality of the limiting
   row density to $1/2$ would force total lost representative fractions
   $o(N)$. The weighted inverse estimate then makes every fixed linear
   height range sparse. The prime-mark argument here works because
   indices $pj,qj$ with primes $`p\lt q\le P`$ would make the second lose
   at least $1/q$ of its centres. Once those losses are excluded the map
   $`(i,p)\mapsto i/p`$ is injective, contradicting the elementary second
   moment of the number of small prime divisors on a dense window.
   Minimality extends the resulting sparsity to pairs with the full
   table by excluding rows with vanishing retained fractions.
3. The residual set $`R_*`$ has energy $`o(N^3)`$. It meets any set with
   sumset of size $O(N)$ in $o(N)$ elements, by raising the intersection
   size to the fourth power and applying Cauchy–Schwarz. The weighted
   inverse estimate and minimality again give cross-pair sparsity.
   If $`|R_*|/N\to0`$, each direction class of a fixed large structured
   prefix omits a fixed positive fraction of $W$, by the preceding
   window bound and $`|W_f|/N\gt 1/2`$ in the limit. Direction comparison
   gives positive avoidance uniformly in the prefix, contradicting the
   vanishing tail. A positive residual proportion gives positive
   avoidance of the structured part by minimality. The joint first
   moment then gives residual density at least $1/2$.
4. To exclude equality for either group, shorten a fixed central band
   of its representatives by a relative amount $s$. For the residual
   group this band has positive density because the fast group is
   already strictly larger than half. Its retained mass is positive by
   deletion. The saving in mean is linear in $s$, whereas newly
   uncovered measure is $o(s)$ in the iterated limit. The second
   comparison uses the retained first moment against the structured
   part. Neither comparison requires a numerical lower bound on the
   excess over half.

The shortening estimate uses both tips of the arcs. A newly uncovered
time at which both translates by $2s/(aNT)$ are covered requires two
opposing tips or a new arc entering before the relevant translate.
In both cases a positive centre separation is within $3s/(aNT)$ of
$1/(Ny)+1/(Nv)$. The grid of spacing $`\gcd(y,v)/(yv)`$ has multiplicity
$`\gcd(y,v)`$ per period. The available time per pair of centres is at
most $`\min(s/(aNT),2/(Nv))`$. I checked the order of limits by first
restricting $`v\le BT`$. The longer tail costs at most four times its
row density at each fixed $s$. Feasibility on the restricted part gives
$`\gcd(y,v)=O_{a,b,B}(T/N)`$, so the sparse pairs below $KN$ pay $o(1)$
at fixed $B,K,s$. Above $KN$ the total rounding error is $`O_{a,B}(s/K)`$.
Pass first to $`N\to\infty`$, then $`K,B\to\infty`$ in that order, then
$`s\downarrow0`$. The non-rounding contribution divided by $s$ is
bounded by a constant times $`N^{-1}\sum_v\min(sv/T,1)`$, which vanishes
by upper tightness. Reversing the order of the tail and $s$ limits
would require a rate of tightness.

### The actual choice of probes

The two majorities are different sets. With $`m_N=\lceil N/2\rceil-|Z|`$
and $`S_*=R_*\cap W_f`$, their separate margins give

```math
m_N\ge |W_f|-\lfloor N/2\rfloor,\qquad
|S_*|-m_N\ge |R_*|-\lceil N/2\rceil .
```

Choose $`Y\subseteq S_*`$ of size $`m_N`$ and put $`X=W_f\setminus Y`$.
Then $`|X|\le N/2`$ and both $`X,Y`$ have positive limiting lower density.
The resulting half $`Y\cup Z`$ need not be the original $`A_0`$.
The probes $Y'$ are obtained by truncation and possible omission of
$o(N)$ rows. Every original centre representative in $Y$ must be
chosen **before** this omission. Ignored probes stay in $Y$.

For the special cut eliminating fixed ratios, a given rational
multiple of a row of $`S_*`$ can land in $Z$ only on the vanishing
lower tail. A landing in a fixed structured prefix costs $o(N)$
possibilities by the energy bound after rescaling the prefix. Pass to
the full structured part by the tail estimate. Inside $`S_*`$ group by
the prime factors above $B$ with their multiplicities. Independently
translate the integer valuation grids for primes at most $B$, using
blocks of length $M$. There are at most $`B^2N`$ directed edges of
height at most $B$ and each is cut with probability at most
$`2\log_2 B/M`$. Splitting the last block to obtain the prescribed
cardinality adds at most $`2B^2M^{\pi(B)}`$ edges. A slow diagonal in
$B$ and $M$ gives a single sequence of cuts with $o(N)$ crossing edges
for every fixed bound. Deleting their probe endpoints from the test
can force the minimum crossing height to diverge. This argument
alone gives no divergence after division by $N$.

## The signed observation

### Mass, sign and the integer lift

For the compact kernel of the main theorem, let $C=X'$ when
$`|Z|/N\to0`$ and $`C=X'\cup Z`$ otherwise. The same definition is
required in the blocking test. Write $U$ for the retained short-arc
count on $Y'$ and $`V_M`$ for the count at width $M$ with weights
$`r_y/M`$ on those same centres. They have a common mean $`\lambda`$.
The wide count converges to its mean in the iterated $`L^2`$ limit.
For clarity, on a diagonal with $`M\to\infty`$, $M=o(N)$ take
$`Q=\lfloor N/M\rfloor`$. The low-pair count at height $KQ$ is
$`O_K(N^{3/2}\sqrt Q)=o(N^2)`$. The distinct-centre error is then
$`o((N/Q)^2)`$ before scaling by $`(Q/N)^2`$. The common-centre
contribution after scaling is at most $`\lambda Q/N`$ by allocation.
The relative change of width from $M$ to $`N/Q`$ tends to zero.
This calculation uses the bound of one unit per centre.

Minimality gives $`G_N(C)\ge b_0\gt 0`$. With $`z=\lim |Z|/N\gt 0`$ the bound
$`\lambda\le1-2z+o(1)`$ gives a margin. With $z=0$, shortening the
representatives of $`P_0=Y\cap[aT,bT]`$ saves at least $`su_0`$ because

```math
\frac2N\sum_{y\in P_0}x_y^Y\ \ge\
G_N(W\setminus P_0)-G_N(W)\ \ge\ u_0\gt 0 .
```

Here $`x_y^Y`$ is the fraction of the $y$ labels retained in $Y$.
The union lost upon deletion has measure at least $`u_0`$ and is
covered by the retained arcs in the sum. Choose $s$ first, then the
outer bands so that their discarded measure fits the margin, then
the fixed $M$. These estimates give $`\int F_C(U-V_M)\gt c_1\gt 0`$.

For $`P_{r,M}(u)=\mathrm{sgn}(u)(\min(|u|,r)-(r/M)\min(|u|,M))`$
the primitive on row $y$ is

```math
Q_y(t)=\frac1{Ny}\sum_{l\in\mathbb Z} b_y(l) P_{r_y,M}(N(yt-l)).
```

On an open avoidance interval $(a,b)$ its derivative integrates to
$`Q_y(b)-Q_y(a)`$. Reflection pairs right and left boundaries and
negates $`Q_y`$, since $`b_y(l)=b_y(-l)`$. Thus

```math
\int F_C(U-V_M)=
-\frac2N\sum_{x\in C,\ y\in Y'}\frac1y
\sum_{0\le m\lt x}j^C_{x,m}b_y(n')P_{r_y,M}(u).
```

The minus sign and factor two both matter. A right endpoint of a hit
starts the open interval. A contact gives no opening. Among right
ties the smallest speed owns the opening. The three exclusions in the
manuscript's signed-residue test follow by examining an interior hit, a
left endpoint, and a winning right tie in this order.

With $`g=\gcd(x,y)`$ the integer $my-xn'$ runs through multiples of $g$
and each admissible value has $g$ lifts before the masks. There are at
most $2Mx/N+g$ labels on the support. A nonzero difference forces
$`g\le(y+Mx)/N`$. For comparable rows the zero residue $`x\mid my`$
gives $`u=y/x\gt 0`$ eventually and can be dropped from a lower bound.
For a slow row it can wrap. If the resulting term is positive, then
$`y/x\ge N-M`$, so at most $`g\le y/(N-M)`$ such labels cost at most
$2/(N(N-M))$ in the integral per pair. On slow pairs of height
$`\gt D_NN`$ the entire support costs $`O((Mx/y+1/D_N)/N^2)`$ per pair.
The two estimates justify removing the slow rows after accounting
for all signs.

The arithmetic corollary *Reading a second row at an endpoint* may
be used before the owner test, with a fixed displacement $1$ and
intervals depending on both gcd labels. The odd kernel integrates
to zero against its independent main term. The total absolute error
over the pairs is $o(N)$ after the bounded factor $x/y$.
This justifies subtracting the mean of the owner over **all** $x$
labels. It does not justify cancellation with the arbitrary individual
owner still present.

For the alternative of omitting the representative mask in this
particular test, let $`T_D^{\rm raw}`$ be the sum of $1/(Ny)$ over
labels on centres with more than $D$ probe rows in $Y'$. On the
other centres, division by $D$ allows the preceding widening argument.
After restoring $D$, the omitted count and its mean cost at most
$`4T_D^{\rm raw}`$ in $`L^1`$. Conversely, at most $`b'TN/D`$ heavy
centres support mean at least $`3T_D^{\rm raw}/2`$ on a union of
measure at most $2Mb'/(a'D)$. The full mean is at most two. Thus the
raw $`L^1`$ error is at least $`3T_D^{\rm raw}/2-4Mb'/(a'D)`$.
For this direction pass to the upper limit in $N$, then let
$`D\to\infty`$ at fixed $M$, then $`M\to\infty`$. This establishes the
equivalence for wide-arc approximation. Failure of the tail condition
would leave the signed lower bound itself undecided.

### The alternative with all probe labels

The statement about binary labels takes a separate route. For
$`F=F_{X'}`$, put $`A_0=F K_H(1/\max(\epsilon,K_H F))`$, using the
paper's symmetric average at time scale $1/(NT)$. Replace $`A_0`$ by
the infimum of the continuous second factor on each gap, and by zero
off the gaps, to obtain $A$. The key inequalities I get are

```math
F\le A\le A_0\le F/\epsilon,\qquad K_L A\le 1+H/L,\qquad
\int F_Z A\ge \int F_Z-\delta-o_N(1).
```

The middle estimate follows by exchanging the interval of integration
with the averaging centre and extending it by $H$ on each side in
scaled time. For the last estimate, slow-row avoidance changes in
$`L^1`$ by at most $`2H\sum_{v\in Z}v/(NT)=o(1)`$ at fixed $H$.
The local avoidance lemma only needs to exclude a positive-measure
set of windows where $`K_H F`$ approaches zero. If such windows existed,
the averaged retained count of this at-most-half complement would
force a mean tending to one. The loss argument and shortening would
then force an increase of at least $s/2$ in their local mean
avoidance, contradicting the tip estimate. The infimum replacement
costs at most $`1/(\epsilon\sqrt H)`$ on gaps of scaled length at most
$`\sqrt H`$. The middle halves of longer gaps have zero averaged
retained count on windows of half-length $`\sqrt H/4`$. Their measure
vanishes by the positive retained mean of $X'$ and the averaging lemma.

For the unmasked raw counts write $f$ for original hits and $g$ for
the tips removed on $`P_0`$. Directly checking $`f-g\ge1`$, $`f=g\gt 0`$ and
$f=0$ gives

```math
Af-Fg\ge AF_Z-FF_Z\mathbf 1_{\{f-g=0\}}
                 -AF_Z\mathbf 1_{\{f=0\}}.
```

Only the last error pays $`1/\epsilon`$. Estimating an $`L^1`$ replacement
error times an unbounded raw count would not give this conclusion.
The tip mass against the long average of $F$ is bounded below by
$`b_0su_0-o(1)`$ in the iterated limit, using the retained tips as a
minorant. The raw argument shortens the central band also when $`z\gt 0`$.
These observations verify the margin in the signed time integral.

For *Linear multipliers* I checked the following normalizations.

* Smoothing with the normalized square of a Fejér kernel costs
  $`O(1/(\epsilon C_{\rm f}))`$ in total. Moving the long-average
  difference to the probe side before removing low frequencies
  costs $`O(b'L_0d/\epsilon)`$. One first fixes $`L_0`$, then increases
  $`C_{\rm f}`$, then decreases $`d\gt 0`$.
* Adding negative to positive frequencies gives $`2/N`$ times the
  displayed signed sum. The coefficients on $`A-F`$ and $F$ become
  $`a_1`$ and $`a_{\sigma_y}`$ respectively. The endpoint formula uses
  $`-2/(2\pi h)`$ times the weighted sine sum at frequency $h$ by
  reflection. With the filters removed the sine kernel at $`z_1/N`$
  equals $`\tfrac12\min(r,z_1)-rz_1/N`$, by the Fourier series of the
  periodic quadratic. On the fixed positive range of $`z_1=y/x`$ the
  low and high tails can both be made small uniformly. The middle
  range converges to the required positive comparison in the same
  order of filter choices. The sign applies after summing over $k$.
* The coefficients have second-difference $`\ell^1`$ norm $`O(N^{-2})`$.
  Splitting the two differences across the convolution of the two
  triangular sequences gives this bound after normalization. Hence
  kernel decay is $`O((1+N\|t\|)^{-2})`$. Summation over the nonzero
  residues with multiplicity $x/q$ for $`q=x/\gcd(x,y)`$ costs
  $O(1/N)$ per pair. Once $`q\gt C_{\rm f}N`$, every retained frequency
  sums to zero over the complete grid. Restoring and removing the
  zero residue to centre the label costs only $`O(N/D_N)`$ in total.
* The fixed finite rectangular mesh suffices after truncating the
  scaled residue, since the remaining coefficient functions have
  uniformly bounded first derivatives on compact ranges. A rational
  time mesh finer than $`1/R`$ cannot skip a whole closed hit component
  of $X'$ of scaled length at least $`2/R`$. The gap infimum needs
  only the first $4H$ units. On a longer gap the second average
  equals one at distance $2H$ from its start. The two averaging
  operations enlarge the required observation range by at most
  $2H$. Multilinear expansion of the resulting function of finitely
  many bits preserves the common endpoint and complement. Taking
  the row mean at most doubles the uniform approximation error.

For a bounded-height representative $`\max W\le N^{C_0}`$, the frequency
multiplicity is at most $`\tau(ky)=N^{o(1)}`$. Parseval discards
coefficients exceeding $`N^{-1+\nu}`$ at total cost $`N^{1-\nu+o(1)}`$.
Those smaller than $`N^{-1-\nu}`$ cost $`O(N^{1-\nu})`$ by counting terms.
Letting $`\nu`$ decrease slowly gives the stated $`N^{2-o(1)}`$ distinct
frequencies. A Fourier multiplier $`k\asymp N`$ for a function of the
whole complement need not arise from a single row of height $O(N)$.

### Stress test for a prescribed pool

I checked the integer construction with $`T=N^6`$, a Sidon pool of
$`0.26N`$ speeds in $`[T,T+N^4]`$, their doubles, $`0.05N`$ speeds near
$`10T+20N^4`$, and $`0.35N`$ slow rows. Here $`100\mid N`$.
The greedy Sidon exclusions take only $`O(N^3)`$ candidates per step.
The nonpartner gcd bound follows from differences within each
interval, from $2(y'-y)$ for doubles, and from $x-10y$ for $x$
in the top interval. The latter also bounds $`\gcd(x,2y)`$ since
$x-10y=x-5(2y)$.

Every allowed selection from this pool puts each partner $2y$ in
the complement. For a top-row endpoint and
$`N\langle my/x\rangle\in[-1/8,1/8)`$, the partner has scaled phase
distance at most $`1/4+2y/x\le3/4`$, killing the owner label.
Yet the row mean is at least $`1-0.84-O(N^5/T)\gt 0.15`$ eventually.
The signed total is negative of order $N$. On the slow avoidance
intervals, which have total measure at least $0.30$, the pair
$y,2y$ has union mean $`3/N`$ and each top row has mean $`2/N`$,
with total period-cut error $`O(N^3/T)`$. Thus

```math
\liminf G_N(W)\ge 0.30(1-3\cdot0.26-2\cdot0.05)=0.036.
```

This diagnoses a genuine obstruction to the weaker prescribed-pool
claim. The example has positive avoidance and omits every double
from the pool. It does not satisfy the hypotheses used to suppress
all fixed rational ratios on an extracted sequence.

### Derivative and one-sided shift variants

The two exponential-average arguments need opposite orders of
parameters. In normalized time the equations are

```math
h p_\pm'=\pm(p_\pm-F),\qquad
F b_K(p_\pm)=1-(1-p_\pm)^{K+1}\mp h(B_K(p_\pm))'.
```

The antiderivative $`B_K`$ has range $`[0,H_{K+1}]`$ with $`H_j`$ the
$`j`$-th harmonic number. Integrating on any interval of scaled length
$L$ costs at most $`L+hH_{K+1}`$. On a gap, $`p_+`$ decreases while
$`p_-`$ increases. The decreasing polynomial $`b_K`$ therefore permits
the two opposite inside traces to be used as a constant lower weight
on that gap.

When $`z\gt 0`$, the required strict margin
$`\liminf(\int F_Z-2|Y|/N)\gt 0`$ follows by contradiction. A zero
margin forces the slow union length and the retained mean both to
tend to $2z$. The common-centre loss lemma gives sparse slow pairs.
Distinct-centre factorization then forces the factorial second moment
to tend to $`4z^2`$, whereas vanishing excess over the union and uniform
integrability force it to zero. The later distinct-centre moment
theorem used here has no near-cover input, so this use is acyclic.

For retained probes the integral inside the gaps has a derivative
error at most $MK(K+1)/(a'h)$. One fixes $M$ before increasing $h$.
The polynomials expand into products of shifted hit indicators
with nonnegative coefficients, preserving the directed inequality.
For all probe labels one uses the constant weight on each gap and
the interval bound above. The wide-arc excess is then of order
$`hH_{K+1}/M`$ and $h$ must be fixed before $M$. At $z=0$ the two
nonnegative gap weights are the lower weight minus $F$, and $F$
itself, using the shortened radii only in the latter term. At least
one directed test succeeds. Expanding a function of the bits with
signed coefficients only guarantees an absolute value bound.
Different bits can reflect hits at different times. The single-time
obstruction argument cannot be applied to a change of shifted bits
without an additional argument.

### Two additional residue labels

Write $`x=gq,\ y=gp,\ (p,q)=1`$, $`H_1=q/N`$, $Q=gpq$ and
$`K=\mathrm{lcm}(A,B)`$, with $`A\mid x`$, $`B\mid y`$. The
extra-label theorem requires

```math
K\le H_1\exp(-(\log\log H_1)^3).
```

For each difference $j=pm-ql$ the map on independent residues
modulo $x,y$ has fibre size $g$ above $`j\bmod Q`$. Actual lifts for
the same signed integer $j$ are obtained by taking
$`m\equiv p^{-1}j\bmod q`$, $`0\le m\lt x`$, and $l=(pm-j)/q$.
The bounded observation interval makes $l$ the unique nearest
integer. Both descriptions therefore give the same conditional
distribution of the labels. Only the distribution of $j$ remains
to be compared.

At a prime $`\ell`$, write $`e_\ell=\nu_\ell(Q)`$,
$`k_\ell=\nu_\ell(K)`$ and $`d_\ell=\min(\nu_\ell(j),e_\ell)`$.
When $`d_\ell\lt e_\ell`$, the unit part of $j$ must be retained modulo
$`\ell^{\min(k_\ell,e_\ell-d_\ell)}`$. Equality of these data allows a
common unit multiplier equal to one modulo $`\ell^{k_\ell}`$ on both
coordinates. Retaining only $`j\bmod K`$ and the valuations can lose
information. For $x=45,y=48,A=B=3$, the two fibres at $j=3,-3$
have respective lifts $(18,19)$ and $(27,29)$ on $`9\mid m`$. Their
second residues modulo three differ.

Here are the bounds I obtained on the sieve errors. Work on the
dyadic range $`W\le L/N\lt 2W`$ and on intervals of length at least a
fixed $`\delta\gt 0`$ in the scaled phase. Then $`H_1\asymp W`$.
The exceptional-ratio estimate costs $`O(N/D_N)`$ across all dyadic
ranges. For a remaining pair write $`P=(\log W)^4`$.

* Removing zero gives $`\Pr(d\mid j)=O_{M,\delta}(1/d)`$ on the
  actual integer interval. Large primes dividing $K$ then divide
  $j$ with total probability $`O_{M,\delta}(\log W/P)`$. Away from
  that event their required data lie in $`j\bmod K`$.
* For $`\ell\gt P`$ outside $K$ and dividing $pq$, one numerator is
  locally uniform and the other can be divisible by $`\ell`$ only
  when $`\ell\mid j`$. The expected cost is $`O_{M,\delta}(1/\log P)`$
  summed over these primes. At primes dividing only $g$ both
  marginals are uniform. The mass where both valuations are positive
  is $`\mathbf 1_{\{\ell\mid j\}}/\ell`$ in the fibre and $`1/\ell^2`$
  under independence. The remaining matrix entries are determined
  by the marginals, giving total expected error $`O_{M,\delta}(1/P)`$.
  This comparison uses conditional products, without assuming
  independence of divisibility events in an interval.
* Put $`U=\log\log W`$, $`D=\prod_{\ell\le P}\ell^{\nu_\ell(j)}`$,
  $`D_0=\exp(U^3/4)`$ and $`r=\lceil U^{3/2}\rceil`$.
  In both laws $`\mathbb E\log D=O_{M,\delta}(1+(\log P)^2)`$, so
  $`D\gt D_0`$ has probability $o(1)$. At $`D=d\le D_0`$, specifying
  $`j/d\bmod K`$ and imposing a product $L'$ of sieving primes
  divides $j/d$ leaves at most one residue class modulo
  $`d\mathrm{lcm}(K,L')`$. The two consecutive truncations of
  inclusion and exclusion cost
  $`O_{M,\delta}(D_0K(1+P)^{r+1}/W)=o(1)`$ in grid error. Summing
  first over the quotient residues, the reference gap is at most
  $`(1+\log D_0)(1+\log P)^r/r!=o(1)`$. The quotient residues retain
  the extra unit digits, including when $`d,K`$ share primes.

Restore the mass $`|I|/N+O(1/q)`$ and handle intervals shorter than
$`\delta`$ by their total mass before letting $`\delta\downarrow0`$.
This gives the required $o(N)$ sum of absolute label errors. The
moduli can depend on the pair. They are chosen before matching
individual lifts.

### What matched readings guarantee

For fixed mesh, match the two signs within each pair, mirror bin
and label before reading the owner. The unmatched weight is $o(N)$
in units $1/x$. The signed excess therefore yields a positive
mass of matches where the negative-side endpoint is owned and the
positive-side endpoint is blocked. The equality of the $x$ gcds
preserves representative status. A blocking row $v$ with
$`x/\gcd(x,v)\mid A`$ would have the same phase at the two readings
and could not account for this change. The distinct $x,v$ centres
give

```math
\gcd(x,v)\le |vm_+-xl_v|\le (x+v)/N,
\qquad L(x,v)\ge N/2 .
```

For a possible common $y,v$ centre, one threshold $`y/a_C(d)`$ per
label suffices, since all arcs at that centre are nested.
The two absolute phases would straddle that threshold, so deleting
the bins touching it costs only $`O(\epsilon N)+o_\epsilon(N)`$ in
units $1/x$ for mesh size $`\epsilon`$. The interval estimate applies
to each fixed bin, summing the absolute errors over labels before
letting the mesh shrink. Thickening the positive endpoints, using
the distinct-centre moments and taking a multiplicity cutoff as
below, gives $`L(y,v)\gt D_NN`$ on the surviving matches and the three
completion bounds. These statements use two actual times.

The optional extra restriction $`L(x,v)\gt D'_NN`$ has a separate
alternative. If few cross pairs meet the threshold
$`N^2\exp(3(\log\log N)^3)`$, discard them before matching. Cover
all but $`\gamma N^2`$ of the $x,v$ pairs of height at most $`J_1N`$
by finitely many windows $`d_i[K_0N]`$, using the weighted inverse
estimate repeatedly on uncovered edges after removing very small
retained fractions. For fixed $`J_1,\gamma`$ this takes a bounded number
of windows. Intersections where $`L(d_i,d_j)\gt \log N`$ have size
$`O(N/\log N)`$ each. After ignoring them, the least common multiple
of the $`x/d_i`$ from windows containing $x$ is at most
$`K_0N(\log N)^{O(1)}`$. Each additional factor raises it by at most
$`d_0/\gcd(d_0,d_i)`$ relative to a base window. This modulus is
admissible on the retained pairs since $`H_1/\mathcal E(H_1)`$
is eventually increasing and dominates this bound. The congruence
excludes all covered pairs. The $`O(N^{-2})`$ completion bound absorbs
the uncovered pairs for small fixed $`\gamma`$, before a slow diagonal
in $`J_1`$. The other alternative still permits many cross pairs below
the displayed nearly quadratic threshold.

## From owned endpoints to a union of obstructions

### Which first moment is needed

The denominator argument needs two qualifications. The small-sumset
description in the definition of admissible data does not name the
particular partition produced by the companion construction. Also the
time windows can be wider than one original phase unit. The lemma
*Range of the first moment* addresses both points. I checked its
extension as follows.

* Suppose $`R^0,S^0`$ come from the companion construction. Each of
  $`R_*\cap S^0`$ and $`R^0\cap S`$ has size $o(N)$, by the energy
  estimate on every fixed structured prefix followed by its tail
  estimate. Thus the two partitions agree except on $o(N)$ rows.
* On the companion partition the upstream weighted comparison takes
  a supremum over every fixed width bound $`B_1`$. The small-probability
  truncations can be carried out with a retained second moment at most
  $`2B_1+4B_1^2`$. The change of representative on deleting a row $v$
  affects only its original centres. Each affected old or new arc
  lies within $`B_1/(Nv)`$ of that centre. The total $`L^1`$ error is at
  most $`2B_1/N`$ per deleted row. The change in the structured event
  costs $o(1)$ by Cauchy–Schwarz. This proves the required extension.
* For $`A\subseteq R_*, B\subseteq S`$, count each common active centre
  of the two groups once. At common width $`\lambda/N`$, $`0\lt \lambda\le1`$,
  its overlap length scales exactly by $`\lambda`$. The joint first
  moment of the retained $A$ count and the $B$ union bounds the sum
  of these scaled lengths by $`4\lambda^2+o(1)`$. Divide by $`\lambda`$
  and pass to the limits in $N$, then $`\lambda`$. If the relevant
  rows have speeds $O(T)$, each common centre contributes at least
  a constant times $1/(NT)$ at full width. Hence there are $o(NT)$
  such centres.

Put $`V=C\cap R_*`$ and $`B=C\cap S`$. For an endpoint on $V$ the
preliminary mark $h$ is the centre representative in $C$. For one
on $B$ it is the owner mark $`j^B`$. The full owner $`j^C`$ is bounded
by $h$ in either case. For a retained probe label $n'$ set
$`d=y/\gcd(y,n')`$ and $`\theta_d=a_Y(d)/a_C(d)`$, with zero when
$C$ has no representative. If $`|u|\lt \theta_d`$, the endpoint is in the
interior of that representative's arc. Equality may matter individually.
Its total weight vanishes by the label-dependent interval estimate
on the high comparable pairs, before any owner restriction.

The cancellation of $h$ on $V$ follows from oddness at each pair of
gcd labels. On $B$ cancellation requires summing the boundary terms
over the **whole structured part**. Smoothing the cutoff at
$`|u|=\theta_d`$ on a fixed width $`\xi`$ costs $`O(\xi)+o_\xi(1)`$.
For the integral of the derivative of the smoothed primitive, one
can replace $`a_C`$ by $`a_V`$, as the affected common centres of $B$
and $Y'$ number $o(NT)$. Similarly one can restore the $o(N)$
omitted probes inside the fixed band. Each derivative costs
$`O_\xi(1/(NT))`$ per centre in $`L^1`$. Restore the original threshold
and omissions before returning to endpoint values.

The derivatives are even. On compact parameter cells, differences
of symmetric interval indicators suffice for fixed-accuracy $`L^1`$
approximation. The cell predicates are Boolean combinations of
presence of a multiple of $d$ in a speed prefix. Inclusion and
exclusion gives a signed sum of presence in unions. For one union
of rows $`v\le R_1T`$, a common time half-width $h/(NT)$ corresponds
to retained phase parameter $`hv/T\le hR_1`$. This explains the
bounded-width extension above. It also shows why assigning arbitrary
weights to denominators would require a different proof. Against the
mean of $`F_B`$ the periodic derivative integrates to zero. Reflection
recovers cancellation of the structured boundary sum. It gives no
termwise cancellation for a fixed structured row.

### Sign after subtraction and the three actual centres

Use positive kernel $P$ on $`u\gt 0`$ in the weight $`w_a=P(u)/(Ny)`$,
opposite to the sign in the unblocked test. The sum with preliminary
mark $h$ is $o(1)$ after the preceding cancellations. The sum with
$`j^C`$ is at most a negative constant by the unblocked test divided
by $N$. Their difference has a positive lower bound. The indicator
$`h-j^C`$ counts a **union**, even when several rows would block the
same endpoint.

I checked the exceptional-set estimates in the passage to
the records of the blocking test.

1. The symmetric margins around $`0,\pm M`$ and $`|u|=\theta_d`$ cost
   $`O(\delta)+o_\delta(1)`$ by the gcd-label estimate. For $`x\in B`$,
   first exclude the $o(NT)$ common centres of $`B,V`$ so that $x$ is
   a representative in $C$ too. At a marked endpoint, replacing a
   blocker by the slowest row at the same centre preserves its
   obstruction. If $`x\in B`$, such an obstruction must come from $V$.
   A faster same-centre row cannot cover the right tip of $x$.
   The condition $`|u|\gt \theta_d`$ excludes a blocker at the probe
   centre, and $`x\nmid my`$ excludes coincidence of the probe and
   endpoint centres.
2. Give each record an interval of radius $e=1/(NT)$ around the
   endpoint. With a fixed enlarged phase parameter $`J\gt M+R+b'+3`$,
   all relevant centres persist throughout the interval. At any time
   the multiplicity is at most $`Z_{U,J}Z_{Y,J}`$, where $Z$ counts
   distinct centres and $`U=B`$ before removing the common-centre
   exceptions or $`U=C`$ afterwards. The two centres recover $x,y,m$.
   Hölder with the two $5/2$ moments bounds the integrated
   multiplicity over a set of measure $`\tau`$ by $`O(\tau^{1/5})`$.
   This justifies the preceding common-centre deletion on the
   $o(1)$ union of their intervals, even with many probes.
3. Every one of the three pairs has at least one member of $`R_*`$.
   Thus all pairs with height at most $`D_NN`$ that can occur here
   number $`o(N^2)`$ for a sufficiently slow $`D_N\to\infty`$. A fixed
   pair of distinct centres at the enlarged width has probability
   at most $`4J^2/N^2`$ even after summing over all its possible
   integer lifts. The union of their records' time intervals has
   measure $o(1)$. For a remaining pair $x,v$ the two boundary strips
   of relative width $`\delta`$ capture at most
   $`4\delta x/N+2\gcd(x,v)`$ labels. Here
   $`\gcd(x,v)\le RT/(D_NN)`$. The resulting union of time intervals
   has measure $`O(\delta+1/D_N)`$. No extra factor $`|Y'|`$ belongs
   in either estimate, as the multiplicity bound already includes it.

The retained records give $`\Xi(C)\ge c`$ for fixed $`c\gt 0`$ and
$`\sum_a|w_a|\le B_0`$. The total variation bound follows independently
from $O(x/N)$ labels per high pair at weight $O(1/(Nx))$ each.
The actual interior blocker and the endpoint hit at the original
radius. The probe is guaranteed only at $`M/N`$. Restricting the
positive witnesses to intervals that spend at least half their time
below a fixed multiplicity cutoff gives total mass bounded below
and completion mass $`O(N^{-2})`$ for **each** choice of two fixed
slots. This selection is used for the capacity conclusion alone.
The sparse sampling polynomial uses the original signed records.

The two arguments do not establish a single family satisfying both
sets of conclusions. In particular the signed blocking sum can have
all three heights above $`D_NN`$ without preserving each matched
negative-side label of the preceding two-time argument.

## Distinct-centre moments

The outside input checked directly was Koukoulopoulos, Maynard and Yang,
[*An almost sharp quantitative version of the Duffin–Schaeffer
conjecture*, Theorem 2 and its remark, printed and PDF page 3](https://dms.umontreal.ca/~koukoulo/documents/publications/DS-quantitative.pdf#page=3).
The author manuscript is dated 21 August 2024. The file reviewed had
SHA-256
`863e4911aabeffffce7ed1e7429b1a258109a720b248e3bfe6c35e6b80306cb4`.
I checked the theorem statement and its application here. The proof
of the external theorem is outside this review.

Use the cutoff $`Q=\max(2,\max U)`$ for nonempty $U$ and assign
$`\psi(d)=Jd/(Na_U(d))`$ for present denominators, zero otherwise.
The chosen function is bounded by $`J/N\lt 1/2`$. A primitive fraction
of denominator $d$ then has time radius $`J/(Na_U(d))`$. The count
agrees almost everywhere with $`Z_{U,J}`$, including the zero centre
of denominator one. The two pieces at the endpoints of a period
together give this one centre. Extending $`\psi`$ by $1/2$ after
$Q$ meets the divergence convention without changing the truncated
count. The uniform variance estimate and $`\mathbb E Z_{U,J}\le2J`$
give $`O_\epsilon(J^{1+\epsilon})`$ variance for $`J\ge1`$.

The variance estimate alone does not give the higher moment in
the manuscript. I checked the following additional argument.

* For a large tail level $`H\le N`$, put $D=H/100$. The binomial
  coefficient estimate gives $`\gg D/\log D`$ primes in $`(D,2D]`$.
  Indeed the estimate for small primes in the upper bound uses
  $`\vartheta(2l/3)\le(4l/3)\log2+O(\log^2 l)`$, strictly below
  the leading term $`2l\log 2`$ for the central binomial coefficient.
  On $`\{Z_{U,2D}\ge H/4\}`$, its mean is at most $4D$ against a
  threshold $25D$, so the integral of the squared count there is
  $`O_\epsilon(D^{1+\epsilon})`$.
* For $a$ the first centre's denominator valuation at $p$,
  transport time and both centres by $`s\mapsto ps+b/p^a`$.
  Give each translation weight $`p^{-a}`$. The signed offsets are
  multiplied by $p$ and remain strictly within a half-period, so
  distinct active centres remain distinct. For equal valuations
  and admissible $b$, the two original denominators are unchanged.
  Consequently the reduced integer difference is multiplied by $p$.
  For a strictly higher second valuation the desired output
  denominator is the old one divided by $p$. At valuation $a+1$
  and $`a\gt 0`$ at most one residue of $`b\bmod p`$ fails this rule.
  For valuation at least $a+2$ the rule is automatic. The second
  image is counted at the original phase width in the table of
  speeds $j/p$ for $`p\mid j`$, with $N$ unchanged.
* At fixed output time and ordered image pair, treat the two cases
  separately. If $a=0$, invert $p$ at the first denominator and
  divide the signed offset by $p$ to determine the source time.
  If $`a\gt 0`$ and the first image is $`A/(p^a d)`$ in lowest terms, the
  congruence $`bd\equiv A\bmod p`$ leaves at most $`p^{a-1}`$ choices
  and each gives at most $p$ inverse times. Both original centres
  are then recovered from signed offsets. The total inverse weight
  is at most one. The slope in time supplies the factor $D$ on the
  input side after integration.
* For the equal-valuation contribution, expand the $`k`$-th power
  of the count of primes dividing the nonzero integer difference.
  The divisibility test for distinct centres uses the product of
  **distinct** primes in a term. It gives an integrated bound
  $`O_k(D^2)`$, since the reciprocal sum over the interval is bounded.
  Hölder on time and pair-counting measure, followed by
  Cauchy–Schwarz for the reduced-denominator term, yields for the
  supremal squared tail $F(H)$

```math
F(H)\ll_{k,\epsilon}(\log H)H^{-1+\epsilon+1/k}
        +H^{-1/2+\epsilon/2}F(H/4)^{1/2}.
```

The initial bound $`F\le6`$ comes from the diagonal and the two
right-endpoint sums for distinct centres. Taking $`\epsilon,1/k\lt \eta/4`$
closes the fourfold induction with $`F(H)\ll_\eta H^{-1+\eta}`$.
Dyadic summation gives every fixed moment below three. For fixed
wider $J$, splitting into boundedly many tables at denominator
$`\lfloor N/\lceil J\rceil\rfloor`$ preserves the domination, since
each original centre belongs to at least one of the smaller tables.
This uses a distinct-centre count throughout. Raw repeated
labels do not inherit this bound.

## Sampling check

Let $`R_a`$ consist of individual obstructions inside the structured
part when the endpoint row is structured, and be empty otherwise.
Let $`Q_a`$ be the qualifying interior obstructions, restricted to
residual rows when the endpoint row is structured. These sets are
disjoint. Write $`T_a=R_a\cup Q_a`$. The original complement and
probe representatives are frozen when $`E\subseteq C`$ is varied.
Only membership of a blocking row in $E$ changes. In particular,
the endpoint row need not be selected.

If $`T_a`$ meets $`D\subseteq C`$, the entire interval of radius $e$
at the record lies in the union of width-$`(1+R)/N`$ hits from $D$.
The hit probability is at most $`2(1+R)|D|/N`$. The two fixed
representative tests apply even to records contributing zero in the
full complement. The product moment estimate thus gives

```math
\sum_{a:T_a\cap D\ne\varnothing}|w_a|
\ll_q (|D|/N)^{1-2/q},\qquad 2\lt q\lt 3 .
```

Taking $D$ to be a symmetric difference and $q=5/2$ gives the
$1/5$ exponent for the change in the signed sum. The union bound
on time is applied once to the set of rows. Summing singleton
influences instead would be too costly.

### Mean, variance and exceptional nodes

For independent inclusion at probability $p$, put $z=1-p$ and let
$`U_H`$ be the indicator that $E$ misses $H$. The record indicator
is exactly $`U_{R_a}-U_{T_a}`$. Its weighted sum has mean

```math
f(z)=\sum_a w_a(z^{|R_a|}-z^{|R_a|+|Q_a|}).
```

Thus $`f(0)=\Xi(C)\ge c`$ with $`0^0=1`$, and $`|f|\le2B_0`$ throughout
the closed unit disk. For either family $`H_a=R_a`$ or $`H_a=T_a`$,

```math
\mathrm{Cov}(U_{H_a},U_{H_b})=
z^{|H_a\cup H_b|}(1-z^{|H_a\cap H_b|})
\le p z^{|H_a|}|H_a\cap H_b|.
```

Taking absolute weights and summing first over the common rows costs
at most the largest single-row influence times
$`\sum_a|w_a|\,|H_a|p z^{|H_a|}\le B_0`$. Hence the variance of the
difference is $`O_q(N^{-1+2/q})`$. Only the selections are independent.

For distinct positive nodes $`z_i\lt 1`$ put $`\beta=\prod_i z_i`$ and

```math
\Lambda=\sum_i\prod_{k\ne i}\frac{1-z_i z_k}{|z_i-z_k|}.
```

The rational interpolation formula in the manuscript gives a
polynomial after dividing the interpolation remainder by
$`\prod_i(z-z_i)/(1-z_i z)`$. Indeed clearing denominators first
leaves a polynomial with all the prescribed zeros. The unit-circle
mean bound at zero gives

```math
c\le 2B_0\beta+(1+\beta)\Lambda\max_i|f(z_i)|.
```

When $`\beta\le c/(4B_0)`$ at least one value has modulus
$`\ge c/(4\Lambda)`$. This is an interpolation estimate at the
**same nodes** for all the data in the polynomial.

Take even $`r=2\lfloor\log N/(2(\log\log N)^2)\rfloor`$,
uniform integer $`s\in[-r^4,r^4]`$, and $`p_\pm=1/r\pm s/r^6`$.
The nodes $`1-p_+`$ have spacing $`r^{-6}`$ and distance at least
$1/(2r)$ from one. Any
$`m=\lceil2r\log(4B_0/c)\rceil`$ distinct nodes have small enough
product. Their interpolation constant is at most
$`\Lambda_*=m(2r^6)^{m-1}`$. Hence fewer than $m$ nodes can have
$`|f|\lt b=c/(4\Lambda_*)`$. Symmetry excludes both bad signs with
probability cost at most $`2(m-1)/(2r^4+1)=O(r^{-3})`$. This cost
is paid once for the common perturbation.

### Exact size and simultaneous blocks

In a single uniform permutation of $C$, give the blocks alternating
probabilities $`p_+,p_-`$ and use floors of the cumulative expected
sizes as the cut points. Evenness of $r$ ensures that every row is
used once. For a good $s$ each block has a uniform marginal of
size $k$ within one of $`p|C|`$. Couple it to a random prefix of
binomial length $K$ in the same permutation. The latter selects
each row independently with probability $p$.

Chebyshev gives failure probability
$`O(N^{-1/5}b^{-2}+N^{-1/3})`$ for the two requirements
$`|\Xi(E)-f(1-p)|\le b/4`$ and $`|K-k|\le2N^{2/3}`$ on that independent
prefix. The symmetric-difference estimate transfers the discrepancy
to the prescribed block with error $`O(N^{-1/15})=o(b)`$.
The union bound over $r$ blocks costs $`o(r^{-3})`$, since
$`r^4 b^{-2}=N^{o(1)}`$. Thus, for a cut fixed before the sampling,
all blocks have

```math
|\Xi(E_\ell)|\ge\exp(-Ar\log r)=N^{-o(1)}
```

with probability $`1-O(r^{-3})`$. The implicit estimates are uniform
over individual permitted cuts. Simultaneous success over all cuts
of one table has not been established. The same argument works for
prescribed even $`r\to\infty`$ with $`r\log r=o(\log N)`$.

Each block then has $`\gg bN^2`$ pairs with $`\gg bx/N`$ labels of its
own sign, by discarding pairs with fewer than $`\epsilon b x/N`$ such
labels at total cost $`O(\epsilon b)`$. The bound per pair is
$`O(N^{-2})`$ in this normalized sum. No common sign or common set of
pairs across the permutation blocks is required.

The optional colouring corollary chooses the number of colours from
the data. Its range $`0\lt \kappa\lt 1/6`$ is supported by the full moment
estimate. For nodes $1-1/i$ from $`L_*`$ to $`J_*`$ the interpolation
constant is at most $`\exp(4J_*)`$. Take $`J_*=\lfloor\kappa\log N/4\rfloor`$
and $`L_*=\lfloor cJ_* /(4B_0)\rfloor+1`$. One may then choose
$`2/(1-2\kappa)\lt q\lt 3`$, giving a vanishing variance cost over the
$`O(\log N)`$ colours. Here each colour has the same expected sampled
value, so the common-sign conclusion is justified for this scheme.

### Two limits on inference

* At $N=8$ and speeds $11,13,25,41$ with the manuscript's partition,
  the seven qualifying records give
  $f(1-p)=p(1/732875-9(1-p)/18040)$.
  This is positive at $p=1$ and negative at $p=1/10$.
  The exact means for uniform samples of sizes one and two are
  $-2917/17589000$ and $-2909/17589000$. The example has an
  avoiding time at $1/2$ and only tests the sign inference.
* The abstract example with disjoint row triples gives
  $`f(z)=(1-z)(1-z/z_0)`$ and $`z_0=1-1/r`$. It obeys the bounded
  weight and influence conditions but vanishes at the unperturbed
  node. This is a limitation on what the polynomial argument alone
  implies. The example does not supply a realization by speeds.

## Finite evidence and reproducibility

Run the accompanying standalone checker with Python 3.10 or later
and assertions enabled.

```text
python -B -X utf8 check_residual_audit.py
```

The script uses the standard library and exact rational arithmetic.
SHA-256 of the version tested is
`e80063e71bda95619a08313b5899c57d894ee50f3d9cadd9a3c811f1743d70ba`.

| Check | Fixed domain | Result |
| --- | --- | --- |
| Owner versus event sweep | $N=7,8,12$ and every nonempty subset of $(1,2,3,4,6,8)$ or its triple | 9,216 labels agreed, including 32 openings with a right tie and 384 contacts without an opening. |
| Direct integration versus the signed primitive | Same domains, all nonempty disjoint $`C,Y`$, both full $Y$ and $Y$ with its first probe omitted when at least two are present, $M=3$, radii $1$ on even probes and $7/8$ on odd probes | 6,108 integral equalities, plus three specific boundary tests. |
| Conditional arithmetic labels | $`1\le x,y\le12`$, $`x\ne y`$, all $`A\mid x,B\mid y`$, positive and negative lifts | 1,102 configurations, 38,942 fibres and 317,718 unit comparisons agreed. The individual unit-digit and switched-owner examples were also checked. |
| Blocking records | $N=11$, $C=(13,17,19,23,24,31)$, $Y=(14,18,20,21,25)$, omitting probe $14$, $`D_N=1`$, $M=3$, $`r_y=1`$, $`\delta=1/8`$ | 171 records. All 4,096 choices of $`B\subseteq C`$ and $`E\subseteq C`$ passed. Of these choices, 500 had positive full sum and negative sample sum. |
| Bernoulli identity and single-row changes | Same table, all partitions, $p=0,3/16,5/16,1/2,1$ | 320 exact mean identities. All changes by one row obeyed their record-wise weight bound. The separate four-speed sign reversal agreed on all seven records. |
| Prime maps | $N=19$, speeds $(6,8,9,10,12,15,16,18,20,24,25,27,28,32,36,40,45,48,49)$, primes $2,3,5,7$ | 576 equal-valuation and 574 cross-valuation transports. The inverse weight never exceeded one in any of 1,134 image groups, 16 of which had overlapping inverse branches. |

The prime-map test sweeps all closed image intervals of the simultaneous
centre pairs, grouping by prime, case and ordered image centres.
It tests the algebraic inverse-weight bound, without imposing the
large-tail density assumption. The blocking tests use the finite
record definition, without any claim of minimal near coverage.

Two boundary checks illustrate why the conventions matter.
At $N=7$, $`C=\{1\}`$ and $`Y=\{6\}`$ the label $m=0$ has zero
residue and $u=-1$. The signed integral is $2/63$.
At $N=7$, $`C=\{3\}`$, $`Y=\{1,2\}`$ and $`Y'=\{2\}`$, the frozen
representative rule gives $4/63$. Reassigning representatives after
omitting the first probe gives zero.

## What remains open

For each putative failure sequence it would suffice to choose one
permitted cut at each index along a subsequence that makes **all**
members of the fixed finite binary family $o(N)$. Choosing a different
cut for each test would switch the order of the minimum and maximum.
For the sampled test it would suffice to find a single permitted cut
sequence and a fixed $`\alpha\gt 0`$ with positive upper limiting
probability that $`|\Xi(E_1)|\le N^{-\alpha}`$. An unspecified $o(1)$
bound already follows from the influence estimate, and is compatible
with the lower bound $`N^{-o(1)}`$. Neither sufficient target is proved
here. The finite checks do not address the asymptotic quantifiers.
