# A translated progression as a test of the pair theorem

**Addendum to the whole-table stress review.** The [separate internal audit](../independent-audits/15-translation/audit.md) covers this calculation. The whole-table proof does not use it.

Let $V$ be a set of distinct positive integer speeds starting together,
$`1\le |V|\le N`$. Write $`G_N(V)`$ for the normalized measure of times
at which every $`\|vt\|\gt 1/N`$, and $P$ for the number of ordered distinct
pairs with $`\max(x,y)/\gcd(x,y)\lt N^{357/125}`$.

Two different tests are possible within translated progressions.

* For $`N\ge1024`$, if $V$ is contained in a positive integer progression
  of length at most $N$ and $`G_N(V)\lt 1/100`$, every pair in $V$ is counted.
* At integer $`n=N\to\infty`$, the family
  $`V_N=N^5+\{0,\ldots,N-1\}`$ has $P=0$. Its avoidance measure tends
  to the number $C$ below, with $`0.118647\lt C\lt 0.118650`$. Consequently
  any constant $c$ in the whole-table implication
  $`G_N(V)\lt c\Longrightarrow P\ge cN^2`$ for all sufficiently large $N$
  must satisfy $`c\le C`$.

The second test puts an upper bound on the possible constant. It gives
no positive lower bound on a universal constant.

## Comparison with independent phase and rotation

Take the whole progression $`W=\{A+iD:0\le i\lt m\}`$ with $`A,D`$ positive
integers, $`m\le N`$. Divide both by their gcd to get $a,d$ and set
$H=a+(m-1)d$. The common division preserves $`G_N`$ and all pair heights.
Write $`F_{m,N}`$ for the probability that
$`\|\theta+iu\|\gt 1/N`$ for $`0\le i\lt m`$ with independent uniform
$`\theta,u`$ modulo one.

For the actual phases $(at,dt)$, conditional on $at$, the second
coordinate is uniform on a translate of an $`a`$-point grid. This follows
from coprimality. For fixed $`\theta`$ the forbidden set of rotations is
either the full circle or a union of at most $`\sum_{i=1}^{m-1}i`$ arcs.
Each connected component contributes discrepancy at most $1/a$.
Conditioning on $dt$ instead leaves a $`d`$-point grid with at most $m$
forbidden arcs in the first coordinate. Hence

```math
|G_N(W)-F_{m,N}|
\le\min\left(\frac{m(m-1)}{2a},\frac{m}{d}\right)
\le \frac{3m(m-1)}{2H}.
\qquad\mathrm{(1)}
```

The second inequality follows by weighting the first two bounds by
$a$ and $(m-1)d$.

## A lower bound for the independent measure

For each reduced fraction $b/q$ modulo one with $`q\lt N/2`$, put
$u=b/q+s$. The forbidden phases lie in at most $q$ clusters. In one
index class modulo $q$, all centres lie in the projection of an
interval of length at most $`(m-1)|s|`$. The excluded length in that
class is at most $`2/N+(m-1)|s|`$. The available length is therefore
at least

```math
\left(1-\frac{2q}{N}-Nq|s|\right)_+ .
```

The positive regions of these triangular bounds are disjoint on the
circle. For two distinct reduced fractions, the distance is at least
$1/(qq')$, whereas the sum of the two radii is at most
$`(q+q')/(Nqq')\lt 1/(qq')`$. Integrating gives

```math
F_{m,N}\ge\frac1N\sum_{q\ge1}\frac{\varphi(q)}q
                 \left(1-\frac{2q}N\right)_+^2
\ge \frac1{48}-\frac1{8N}.
\qquad\mathrm{(2)}
```

Here $`\varphi(1)=1`$. To see the last bound, at least $`Q^2/4`$ of
the ordered pairs from $`1,\ldots,Q`$ are coprime. The fraction excluded
by any common divisor greater than one is bounded by
$`\sum_{j\ge2}j^{-2}\le1/4+\int_2^\infty x^{-2}\,dx=3/4`$.
The number of coprime pairs is $`2\sum_{q\le Q}\varphi(q)-1`$.
Thus $`\sum_{q\le Q}\varphi(q)/q\ge Q/8`$. Partial summation against
the decreasing weight in (2) bounds the weighted sum below by one
eighth of the sum of the weights. The latter sum is at least the
integral over $`[0,\infty)`$ minus the value at zero, namely $N/6-1$.

If $`H\ge N^{357/125}`$, then (1) costs at most
$`3N^{-107/125}/2`$. For $`N\ge1024`$ this is less than $`3/(2\cdot256)`$,
so (2) gives $`G_N(V)\ge G_N(W)\gt 1/100`$ for every $`V\subseteq W`$.
Consequently $`G_N(V)\lt 1/100`$ forces $`H\lt N^{357/125}`$. Every pair
of reduced rows then has height at most $H$, which proves the first
test.

## An exact family with no low pairs

For $`V_N=N^5+\{0,\ldots,N-1\}`$ and integer $`N\ge3`$, each pair gcd
divides a nonzero difference of indices of absolute value at most
$N-1$. Every height exceeds $`N^4`$, so $P=0$. By (1),

```math
\left|G_N(V_N)-F_{N,N}\right|\le \frac{N(N-1)}{2N^5}.
```

For this calculation write $`n=N`$ and fix a rotation $u$. If $`g_j`$
are the cyclic gaps of $`0,u,\ldots,(n-1)u`$, the available phase
length is $`\sum_j(g_j-2/n)_+`$.
We first show

```math
F_{n,n}=
\sum_{\substack{1\le q\lt n/2,\ n-q\le r\lt n\\ \gcd(q,r)=1}}
\frac{(1-2q/n)^2(2r-n)}{q r(r-q)}.
\qquad\mathrm{(3)}
```

### The gap calculation

Order the reduced fractions in $`[0,1]`$ of denominator at most $n-1$.
Adjacent fractions $`a/q\lt b/r`$ satisfy $bq-ar=1$ and $`q+r\ge n`$.
For a proof start with $0/1,1/1$. When the determinant equals one,
every interior fraction $c/s$ satisfies

```math
s=q(bs-cr)+r(cq-as)\ge q+r,
```

with equality only for the mediant. On increasing the denominator
bound by one, insert exactly the mediants whose denominator is the
new bound. Each new adjacent pair still has determinant one.
Conversely every ordered coprime pair $`1\le q,r\lt n`$ with $`q+r\ge n`$
occurs once. Solve $`ar\equiv-1\bmod q`$ with $`0\le a\lt q`$ and set
$b=(1+ar)/q$. The interior denominator bound proves adjacency.

For $`a/q\lt u\lt b/r`$ put $`\alpha=qu-a`$ and $`\beta=b-ru`$.
The $n$ rotation points are distinct. From index $i$ propose the
following successive points in the positive direction.

| Index range | Proposed successor | Forward distance |
| --- | --- | --- |
| $`0\le i\lt n-q`$ | $i+q$ | $`\alpha`$ |
| $`r\le i\lt n`$ | $i-r$ | $`\beta`$ |
| $`n-q\le i\lt r`$ | $i+q-r$ | $`\alpha+\beta`$ |

All indices are in range. The proposed distances are positive and
sum to $`r\alpha+q\beta=1`$. Each true successor distance is at most
its proposed distance, and the true distances also sum to one. Thus
all proposed distances are exact.

Set $u=a/q+z/(qr)$, $`0\lt z\lt 1`$. Then $`\alpha=z/r`$ and
$`\beta=(1-z)/q`$. If both denominators are at least $n/2$, even
$`\alpha+\beta\le2/n`$. Otherwise reflection permits $`q\lt n/2\lt r`$,
with a factor two for the reverse order. The gap $`\alpha`$ contributes
zero. The integrals over $`0\lt z\lt 1`$ of the excesses of $`\beta`$ and
$`\alpha+\beta`$ over $2/n$, truncated below at zero, are respectively

```math
\frac{(1-2q/n)^2}{2q},\qquad
\frac{(1-2q/n)^2 r}{2q(r-q)}.
```

Multiply by their multiplicities $n-r$ and $q+r-n$, then by
$2/(qr)$ for reflection and the interval length. This yields (3).

### Passage to the limit

Write $x=q/n$, $y=r/n$. The summand in (3) is $`n^{-2}f(x,y)`$, where

```math
f(x,y)=\frac{(1-2x)^2(2y-1)}{xy(y-x)},\qquad
0\lt x\lt 1/2,\quad 1-x\le y\lt 1.
```

On this region $`0\le f\le4/x`$ since $`2y-1\le2(y-x)`$ and $`y\ge1/2`$.
The part with $`x\lt \epsilon`$ contributes at most $`4\epsilon`$ to
either the sum or the integral. For the sum use the $q$ possible
values of $r$ before imposing coprimality. On the remaining region
the bounded function is Riemann integrable. Expand the coprimality
indicator as $`\sum_{d\mid q,\ d\mid r}\mu(d)`$, where $`\mu`$ is the
Möbius function. For fixed $d$ the restricted Riemann sum tends
to $`d^{-2}`$ times the integral. The absolute contribution at
each $d$ is bounded by $`(4/\epsilon)d^{-2}`$. Summing first at
fixed $`\epsilon`$ and then sending $`\epsilon`$ to zero gives

```math
\lim_{n\to\infty} F_{n,n}
=\frac{\displaystyle\int_0^{1/2}\int_{1-x}^1 f(x,y)\,dy\,dx}
       {\displaystyle\sum_{d\ge1}d^{-2}} .
```

Indeed the absolutely convergent series $`\sum_d\mu(d)/d^2`$ is the
reciprocal of $`\sum_d d^{-2}`$, by multiplying the two series and
using $`\sum_{d\mid k}\mu(d)=\mathbf1_{k=1}`$.

After integration in $y$, the numerator becomes

```math
\int_0^{1/2}\frac{(1-2x)^2}{x^2}
\big[(1-2x)\log(1-2x)-2(1-x)\log(1-x)\big]\,dx .
```

The bracket has the nonnegative series
$`\sum_{k\ge2}(2^k-2)x^k/(k(k-1))`$. Integrating term by term and
using $`\int_0^{1/2}x^{k-2}(1-2x)^2\,dx=2^{2-k}/((k-1)k(k+1))`$
gives

```math
C=\lim_{N\to\infty}G_N(V_N)=
\frac{\displaystyle\sum_{k\ge2}
\frac{4(1-2^{1-k})}{(k-1)^2 k^2(k+1)}}
{\displaystyle\sum_{d\ge1} d^{-2}} .
```

Truncate both sums at index $J=200$. The numerator tail is bounded by $`(J-1)^{-4}`$
by comparison with $`\sum_{k\gt J}4/(k-1)^5`$. The denominator tail is
between $1/(J+1)$ and $`1/J`$. Rational evaluation yields
$`0.118647\lt C\lt 0.118650`$. If $`c\gt C`$, the family eventually has
$`G_N(V_N)\lt c`$ and $P=0$, excluding that choice of $c$.

## Finite arithmetic

~~~text
python -B rotation_addendum.py
~~~

The program compares (3) for $`n=3,\ldots,18`$ to the 16 independent
midpoint integrals recorded by the whole-table stress test and checks
the rational tail bounds. Those checks cover the arithmetic. They
do not establish convergence or the uniform discrepancy estimate.
