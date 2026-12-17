# Stress tests for the whole-table pair theorem

**Scope.** This review concerns the whole-table assertion with exponent
$2.856$ in the R020 scholarly edition of 17 December 2026, identified by
the statements and labels below. It checks the quantifiers and the final
implication between those statements. It also reports an exact finite
search for counterexamples.
The intermediate proofs have separate review requirements.

**Finding.** The lower cutoff on $N$ matters. There are examples at
$N=n=3$ and $N=n=4$ with both strict avoidance measure and pair count
equal to zero. They force $`N_0\gt 4`$ in the stated implication. The finite
search supplies no unbounded sequence of counterexamples and gives no
sufficient value of $`N_0`$.

## The assertion under test

Let $V$ consist of $`1\le n\le N`$ distinct positive integer speeds starting
together. The integer denominator $N$ need not equal $n+1$. For normalized
Lebesgue measure on the circle, set

```math
G_N(V)=\mathrm{meas}\{t:\|vt\|\gt 1/N\text{ for every }v\in V\},
\qquad L(x,y)=\frac{\max(x,y)}{\gcd(x,y)}.
```

Write $P$ for the number of **ordered** pairs of distinct elements of
$V$ with $`L(x,y)\lt N^{357/125}`$. No restriction is placed on the common
factor or initial height. The claim is that some $`c\gt 0`$ and $`N_0`$ work
simultaneously for all such inputs with $`N\ge N_0`$, in the sense that

```math
G_N(V)\lt c\quad\Longrightarrow\quad P\ge cN^2.
```

Equivalently, $`\max(G_N(V),P/N^2)\ge c`$ throughout this range. A
counterexample to existence of the two constants would supply $`N_j\ge j`$
and tables with both entries of this maximum below $1/j$. Conversely,
any sequence with $`N\to\infty`$ and both entries tending to zero would
refute the claim. The union bound $`G_N\ge 1-2n/N`$ already requires
$`n\ge (1-o(1))N/2`$ on such a sequence.

The finite tests also use nonintegral denominators to probe rounding.
For a real $`N\ge2`$, put $`M=\lfloor N\rfloor`$. Then $`n\le M`$,
$`G_M(V)\le G_N(V)`$ and the count with cutoff $`M^{357/125}`$ is at most
the count with cutoff $`N^{357/125}`$. An integer statement with constant
$c$ therefore implies a real-denominator version with constant $c/4$
once $`M\ge N_0`$, since $`M^2\ge N^2/4`$. This comparison takes place
before extraction.

### Checking the last implication in the paper

The following checks refer to the labels in the source of
`papers/main-paper.pdf`.

1. **Actual rows.** The theorem `base:power` and corollary
   `base:minimal` give a near cover $W$ of fixed polynomial height
   after division by its common factor, minimal on subsequences under
   proportional deletions. The extraction keeps the same $N$.
   Deletion cannot add pairs. Multiplying all speeds by the same
   positive integer preserves each $L$ and preserves $`G_N`$ by the
   measure-preserving map $`t\mapsto gt\bmod 1`$. Division by the
   common factor follows by reversing that argument. Thus the
   putative counterexample still has $`P=o(N^2)`$ on this representative.
2. **Simultaneous hits.** Proposition `entry:triples` applies to this
   representative. On a subsequence it gives one primitive full-support
   relation per selected ordered triple. The coefficient height is
   between $`N^\kappa`$ and $`10^5N`$ for a fixed $`\kappa\gt 0`$. All three
   pair heights are at least $`N^{357/125}`$, including equality. The
   relation annihilates the speeds and the actual nearest integers
   at each positive-weight time, with three distinct centres. For
   each choice of two slots and their speeds, the sum of completion
   weights is at most $9$ at that time.
3. **Exclusion.** These data meet `graph:input` and the hypotheses
   of the theorem `force:exclude`. The latter needs only one high
   pair per triple. The factors $`10^5`$ and $9$ are $`N^{o(1)}`$.
   The total integrated weight at least $1/8000$ supplies the
   forbidden lower bound $`N^{-o(1)}`$, or at least $`N^2/8000`$ in
   the normalization `graph:mass`.

This verifies the contradiction conditional on those results. In
particular it uses a single representative with the same time variable
in steps 2 and 3. The argument supplies no effective constants. It
does not imply a bound for every designated subset, a linear height
cutoff or the lonely runner conjecture.

## Two exact obstructions at small denominators

At $N=n=3$ take $`V=\{1,24,25\}`$. The three unordered heights are
$24,25,25$, and $`24^{125}\gt 3^{357}`$. If the fractional parts of
$24t$ and $25t$ were both in $(1/3,2/3)$, their difference would
give $`\|t\|\lt 1/3`$. Thus $`G_3=P=0`$. Even weak avoidance at this radius
would force $t=1/3$ or $2/3$ modulo one, at which $24t$ is integral.

At $N=n=4$ take $`V=\{1,53,54,55\}`$. Every height is at least $53$,
and $`53^{125}\gt 4^{357}`$. Suppose the fractional parts of $53t,54t,55t$
all lie in $(1/4,3/4)$. The two successive differences lie in
$(-1/2,1/2)$ and are congruent modulo one, so they equal a common
number $u$. If $`\|t\|\gt 1/4`$, then $`|2u|\gt 1/2`$, impossible for the
difference of the last and first fractional parts. Hence $`G_4=P=0`$.
Here $t=1/4$ gives distances $(1/4,1/4,1/2,1/4)$, so the weak
threshold is attained.

Both examples have $N=n$. The lonely runner question uses $N=n+1$
and accepts equality. Also, at any integer $`N\ge3`$ the table
$`\{1,\ldots,N-1\}`$ has $`G_N=0`$ by applying the circular gap bound
to $`0,t,\ldots,(N-1)t`$. It has a weak witness at $`t=1/N`$.

## Exact finite search

From the directory containing `whole_table_stress.py`, run

~~~text
python -B whole_table_stress.py
~~~

The program requires Python 3.10 or later and uses only the standard
library. It reads no data files, uses no randomness and prints every
joint zero found. The reviewed script has SHA-256
`c53f8c876e59f00bbbc0168e8f1432b1ec3f37aaa71b0ebedb9fafce05bcabf0`
with LF line endings.

For each $`N=3,7/2,4,\ldots,12`$, let $`h=\lceil N^{357/125}\rceil`$.
The candidate universe comprises the 16 integers

```math
\{1,\ldots,6\}\cup\{h-2,\ldots,h+3\}\cup\{2h-2,\ldots,2h+1\}.
```

All nonempty subsets of size at most $`\lfloor N\rfloor`$ were tested.
The table counts inputs $(N,V)$. The equality column counts tables
with $`G_N=0`$ for which the weak threshold is attained.

| Denominators | Tables | $P=0$ | $`G_N=0`$ | Equality only | Both $`P=G_N=0`$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $3$ | 696 | 200 | 107 | 74 | 15 |
| $4$ | 2,516 | 265 | 47 | 29 | 4 |
| Integers $5$ through $12$ | 324,458 | 2,448 | 39 | 30 | 0 |
| Nine nonintegral denominators | 262,832 | 2,661 | 11 | 6 | 0 |
| Total | 590,502 | 5,574 | 204 | 139 | 19 |

Ten entries with $N=n+1$ had $`G_N=0`$, all with a weak witness.
The all-subset search covers only the stated universes. Different
denominators use different universes, so increasing $N$ need not
preserve the table being tested.

### Calculation and independent checks

For $N=p/d$ in lowest terms, the low-pair predicate is exactly
$`L^{125}d^{357}\lt p^{357}`$. The program also obtains $h$ by integer
bisection. When adding a new largest-index row to a subset, it adds
twice the number of previous neighbours with height below $h$.

Let $B$ be the least common multiple of all 16 speeds and use integer
time ticks of length $1/(pB)$. Row $v$ has centres spaced by $pB/v$
ticks and radius $dB/v$ ticks. The endpoints of all rows partition
one period. On every open cell the set of closed hits is constant.
At every endpoint a separate mask records the rows with distance
**strictly below** the target. For a selected table $S$, the total
length of cells whose masks lie in the complement of $S$ gives $`G_N`$
after scaling. The endpoint masks give the weak witness test. If
an open cell is admissible, continuity gives admissible weak endpoints.
Subset summation evaluates all masks exactly.

A second calculation sorts and merges the individual closed intervals.
For every denominator this checks one minimizer of $`\max(G_N,P/N^2)`$
and one minimizer of $`G_N`$ subject to $P=0$, retaining the first mask
in a tie. It also checks all 19 joint zeros and tracks touching intervals
to detect equality. For each of
the $`19\binom{16}{2}=2,280`$ two-row entries, a separate overlap formula
checks the cell calculation. Divide out the common factor and write the
coprime speeds as $`a\lt b`$. In units of $1/(Nab)$ the two half widths are
$b,a$ and their centre differences run over integer multiples of $N$
once per period after unfolding. This follows from the coprimality
of $a,b$. Thus the overlap at difference $jN$ has length
$`\min(2a,(a+b-|j|N)_+)`$ in these units. With
$`T(u)=\sum_{j\ge1}(u-jN)_+`$ the resulting avoidance measure is

```math
1-\frac4N+\frac{2a+2T(a+b)-2T(b-a)}{Nab}.
```

### Additional controls

* **Exact powers.** For $s=2,3$ use $`N=s^{125}+e/2`$ and
  $`V=g\{1,s^{357}+f\}`$, where $`e,f\in\{-1,0,1\}`$ and
  $`g\in\{1,2^{256}3^{200}5^{91}\}`$. The 36 comparisons include
  equality and its immediate integer neighbours. Exactly at equality
  the pair contributes zero.
* **Dilations and contacts.** For integer $`3\le N\le16`$, the 126
  controls use $`g\{1,\ldots,m\}`$ with $`m=N-2,N-1,N`$ and
  $g=1,6,30$. The merged intervals have positive avoidance, equality
  only and no weak witness, respectively. The calculation uses the
  unreduced rows before comparing to the primitive table.
* **Large translations and steps.** At $`n=N=3,\ldots,12`$ the
  program tests $`A+iD`$ for $`0\le i\lt n`$ at
  $(A,D)=(1,1),(1,7),(13,5),(37,3),(13,113),(113,13),(39,15)$.
  For $`3\le N\le6`$ it also tests $`(N^5,1)`$ and $`(1,N^4)`$.
  The resulting 78 measures are compared to an independently
  integrated rotation as detailed below.
* **Large pairwise common factors.** For pairwise coprime $`d_i`$ let
  $`M=\prod_i d_i`$ and $`V=\{M/d_i\}`$. The 47 direct controls take
  $`(d_i)=(2,3),(2,3,5),(3,4,5),(3,5,7,8),(4,9,5,7,11)`$ at
  integer $`\max(n,3)\le N\le12`$. Five more use
  $`d_i=1+iN!N^3`$, $`1\le i\le N`$, for $N=4,8,16,32,64$.
  Their measures use the exact conditional calculation below.

### Controls with large speeds

For a progression, write $`a=A/\gcd(A,D)`$, $`d=D/\gcd(A,D)`$.
Compare the actual pair $(at,dt)$ modulo one to independent uniform
variables $`(\theta,u)`$ with tests $`\|\theta+iu\|\gt 1/N`$.
Conditioning on $at$ leaves a shifted grid of $a$ points for $dt$,
by coprimality. For fixed $`\theta`$, row $`i\gt 0`$ excludes $i$ arcs
in $u$, and row zero is constant. A union of $k$ arcs has discrepancy
at most $k/a$ on such a grid by counting each connected component.
Conditioning in the other order leaves a $`d`$-point grid and at most
$n$ arcs. The absolute error in using the independent law is at most

```math
\min\left(\frac{n(n-1)}{2a},\frac{n}{d}\right).
```

For $`n=N=3,\ldots,18`$, the independent calculation partitions the
rotation variable at all $`ju\equiv 0,\pm2/N\bmod 1`$, $`1\le j\lt n`$.
Between cuts the cyclic order is fixed and the uncovered length
$`\sum_j(g_j-2/N)_+`$ for successive gaps $`g_j`$ is affine. Midpoint integration
is therefore exact. These comparisons use the discrepancy bound,
without any assumption that actual phases are independent.

For the reciprocal tables, $`L(M/d_i,M/d_j)=\max(d_i,d_j)`$.
Write $Mt=K+u$ with $K$ uniform modulo $M$ and $`0\le u\lt 1`$ independent.
Given $u$, the Chinese remainder theorem makes the residues of $K$
independent modulo the $`d_i`$. The number of excluded residues modulo
$`d_i`$ equals

```math
c_i(u)=\lfloor d_i/N-u\rfloor+\lfloor d_i/N+u\rfloor+1.
```

Indeed the eligible integers satisfy $`|k+u|\le d_i/N`$ and occupy
distinct residues since $`N\gt 2`$. Integrate
$`\prod_i(1-c_i(u)/d_i)`$ at its exact breakpoints. The factors differ
from $`1-2/N`$ by at most $`1/d_i`$, so telescoping bounds the difference
from $`(1-2/N)^n`$ by $`\sum_i1/d_i`$. The five large cases have common
gcd one and $P=0$. Pairwise coprimality follows since any shared
prime must divide $i-j$, hence $N!$, whereas every $`d_i`$ is coprime
to $N!$. All five have positive avoidance.

These calculations check the endpoint conventions and the use of
reduced heights on the stated inputs. They cannot decide the asymptotic
implication for arbitrary tables.
