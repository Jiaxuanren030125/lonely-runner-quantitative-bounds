# Audit of the reduction from a near cover to weighted triples

## Scope and finding

The whole-table reduction passes the checks below, conditional on the structural and arithmetic inputs stated here. The reduction produces triples of actual speeds at a common time. It makes no assertion about the existence of a lonely time.

Let $V$ consist of $`n\le N`$ distinct positive integer speeds starting together. A hit means $`\|vt\|\le 1/N`$ for Haar-uniform time modulo one. Write $`G_N`$ for the probability of no hits, $`L(v,w)=\max(v,w)/\gcd(v,w)`$ and $`P_b`$ for the number of ordered pairs of distinct speeds with $`L\lt N^b`$. Take $b=2.856$. A failure of the claimed uniform implication gives a sequence with $`N\to\infty`$, $`G_N\to0`$ and $`P_b=o(N^2)`$ by sending the proposed positive constant to zero.

The following are separate inputs to the reduction.

* One can pass to an actual near-covering subtable and divide by one common integer so that $`\max W\le N^C`$ with $C$ fixed. The original $N$ is retained. Multiplication of time by this common integer preserves Haar probability, and all reduced pair heights are unchanged.
* On a subsequence there is a partition $`W=X\sqcup Y`$ with $`E_+(X)=o(N^3)`$, where $`E_+`$ counts ordered equal-sum quadruples. At each rational centre in $X$ retain the smallest speed before changing any radii. Its unshrunk count has limiting mean at least one. For arbitrary deterministic row radii in phase between zero and $`1/N`$, the retained $X$ count and the event of any $Y$ hit have covariance $o(1)$. For total unfiltered $Y$ mean $B$, the latter event has probability at most $`B-B^2/4+o(1)`$.
* The subpower tail estimate applies to one primitive relation per ordered triple with full support, a pair of height at least $`N^b`$, and bounded pointwise completion sums in all three directions. Its precise order of limits is used below.

The first two inputs include the construction of a positive residual set and the comparison with independent phases on fixed finite families of progressions. This audit checks the use of those results. Their proofs, the arithmetic proof of the tail estimate, and the later exclusion of large coefficients are separate parts of the argument.

## Two uses of the structural input

For the area estimate, clear bounded denominators on a fixed finite prefix. The coefficients in one rational direction are integer multiples of a primitive vector, with absolute multipliers $O(N)$ for this prefix. The same ratios hold for the actual speeds. A direction of positive density would therefore give a positive density of pairs of height $O(N)$. Thus the largest directional union has measure $o(1)$. If the sum $T$ of directional union measures tends to zero, use the union bound. Otherwise, after passage to a subsequence with $T$ bounded below, the planar area inequality gives avoidance at least $`(1-T/2)^2`$. Here $`T\le B\le2`$. Restore the omitted rows using their summed unfiltered means, taking the population limit first.

The event that $X$ and $Y$ have an active centre in common has probability $o(1)$. Indeed, shrink both groups uniformly by fixed $`0\lt \lambda\lt 1`$. The expected number of shared centres shrinks by exactly $`\lambda`$, since at each centre the longest arc of each group determines its contribution. The new expectation is at most the retained $X$ count paired with the $Y$ hit indicator in expectation. The covariance estimate bounds this by $`4\lambda^2+o(1)`$. Divide by $`\lambda`$, take the population limit, then let $`\lambda`$ decrease to zero. This controls a probability without treating the number of all coincident pairs as small.

## A common span and the last exit

Use physical time and count raw occurrences. Set
\[
 d_N(s)=\sum_{v\in W}\min(2/N,vs).
\]
Choose $s$ so that $`d_N(s)=d=2/5`$. This is possible by continuity and the lower bound on the unshrunk retained mean. Let $`r_v=(1-Nvs/2)_+`$. Survival of a single real arc from the beginning to the end of the span is equivalent, up to endpoints, to a midpoint hit at phase radius $`r_v/N`$. At each centre the time radii $`r_v/(Nv)`$ decrease with speed. Thus the event of any surviving $X$ arc is exactly $`\{U\gt 0\}`$, where $U$ counts surviving retained $X$ arcs. Let $J$ indicate any surviving $Y$ arc. In subsequent formulas use subsequential limits
\[
 y=\lim\mathbb E U,\qquad w=\lim\mathbb E J,\qquad
 B=\lim\sum_{v\in Y}2r_v/N,\qquad M=\lim\sum_{v\in X}2r_v/N .
\]
Then $`0\le B\le1`$, since the unshrunk retained $X$ mean is at least one in the limit. Also $`y\ge1-d`$ and $`M+B\le2-d`$.

Here is the check that
\[
 \limsup\Pr(U=0,J=0)\le d^2/2.
\]
Choose a fixed number $r$ of subintervals using $`d_N(t_i)=id/r`$, $`t_0=0`$, $`t_r=s`$. Multiply all the grid times by the same uniform $`\theta\in[1-\eta,1]`$ for fixed $`0\lt \eta\lt 1`$. The change in the probability of no surviving arc is at most $`d_N(s)-d_N(\theta s)\le\eta d`$. All grid points are hit except on an event of probability at most $`(r+1)G_N`$.

If no initial arc survives, take a last initial arc to fail. At its first failed grid point $i$ there must be a receiving arc absent at the start. Their real centres differ, even if the row is the same. Two arcs with the same centre are nested and cannot exchange roles. For row $v$ the mean number of exits at step $i$ is its raw contribution to $`d_N(\theta t_i)-d_N(\theta t_{i-1})`$. For row $w'$ the mean number of possible receiving arcs is its contribution to $`d_N(\theta t_i)`$.

For clarity, put $`g=\gcd(v,w')`$, $D=vw'/g$ and $`\rho_v=1/(Nv)`$. The time windows for exit and receipt are subintervals of the initial and final arcs, respectively. For any nonzero real centre difference $`j/D`$ there are $g$ pairs modulo common integer translation. The overlap function has variation $`O(1/(N\max(v,w')))`$, uniformly in translation. Its grid sum with zero removed gives the product of means up to $O(1/(NL(v,w')))$. The errors on high pairs sum to $o(1)$. For $`N/4\le L\lt N^b`$ the bound per pair is $`O(N^{-2})`$.

For $`L\lt N/4`$, one has $`\rho_v+\rho_{w'}\lt 1/(2D)`$. A contributing nonzero difference requires $`t_i\ge1/(2D)`$ and there are $`O(Dt_i)`$ possibilities. For each, integrate the overlap of the two full arcs over $`\theta`$. The average is at most $`4\rho_v\rho_{w'}/(\eta t_i)`$ by change of variables. After multiplication by $g$ and summation the cost is $`O(1/(\eta N^2))`$ per pair, including repeated rows. Thus all exceptions cost $o(1)$ at fixed $`r,\eta`$.

Writing $`\lambda_i=d_N(\theta t_i)`$, the product sum is
\[
 \sum_i(\lambda_i-\lambda_{i-1})\lambda_i
   =\tfrac12\lambda_r^2+\tfrac12\sum_i(\lambda_i-\lambda_{i-1})^2
   \le\tfrac12d^2(1+1/r+\eta).
\]
Each increment is at most $`d/r+\eta d`$. Send $N$ to infinity, then $`\eta`$ to zero and finally $r$ to infinity. This proof permits arbitrary relative speeds and gaps between hits.

## Pointwise weights

Let $`(u)_j`$ be a falling factorial. For integers $`k\ge\ell\ge0`$ put $`h=k-\ell`$ and let $C$ indicate $J=1$, $`U\le k+1`$ and no original active centre shared by the two groups. Consider
\[
 T=\min\bigl((U)_3,(k-hC)(U)_2\bigr)+hC(U)_2 .
\]
The following capacities hold at each time after fixing any two actual rows in the indicated positions.

| Ordered slots | Weight per admissible triple | First two fixed | Outer two fixed | Last two fixed |
|---|---|---|---|---|
| $XXX$ | $`\min(1,(k-hC)/(U-2))`$ for $`U\ge3`$ | $k$ | $k$ | $k$ |
| $XXY$ before multiplying by $h$ | $1$ on $C=1$, with one selected surviving $Y$ row | $1$ | $k$ | $k$ |

Only distinct retained $X$ occurrences are used. Choose the surviving $Y$ row deterministically, for example the smallest speed. Its centre differs from both $X$ centres. The table counts ordered choices, so the mixed term needs no factor of three. Removing every low pair in each slot choice costs $o(1)$ by the capacities and the distinct-centre intersection bound $`4/N^2`$. Equality at $`N^b`$ belongs to the high side.

## From three hits to a relation

Use one Euclidean shortest nonzero integer relation $a$ per ordered speed triple, with ties settled before inspecting time. It is primitive. Write $`H_2=|a|_2`$, $`H=\|a\|_\infty`$ and $`V_*`$ for the Euclidean length of the speed triple divided by its gcd. Then $`V_*\ge N^b`$ and $`H_2^2\le2V_*/\sqrt3`$. If $m$ is the vector of actual nearest integers, the nonzero layers $`a\cdot m\ne0`$ cost at most
\[
 \frac{8r_xr_yr_z}{N^3}+\frac{12H_2}{N^2V_*}
\]
per triple. The symmetric rectangular box is essential in the volume term. Its slice areas decrease away from the middle by convolution of symmetric intervals. On each layer the chord lengths are unimodal. These are the two right-sum estimates in the slicing argument. The error sums to $`O_k(N^{1-b/2})`$. The two volume totals are bounded by $`M^3`$ and $`hBM^2`$ in the limit.

On the zero layer a vanishing coefficient forces coincidence of the other centres. Otherwise the distinct-centre integral is at most $`4\sqrt3/(N^2H_2)`$, so $`H\gt AN`$ costs $`O_k(1/A)`$. For fixed $A$ suppose every fixed $`\kappa\gt 0`$ gives vanishing mass on $`N^\kappa\le H\le AN`$. Choose $`\kappa_N=1/j`$ on increasing ranges where this mass is at most $1/j$ and $`\log N\ge j^2`$. Then $`N^{\kappa_N}\to\infty`$ and all remaining triples have $`H=N^{o(1)}`$ uniformly. The three-direction tail input gives
\[
 \lim_{R\to\infty}\limsup_N\sum_{R<H<N^{\kappa_N}}\int p_e(t)\,dt=0
\]
for either normalized weight. If the weights in that input are written as $`W_e=N^2\int p_e`$, its sum must be divided by $`N^2`$.

For fixed full-support coefficients, the number of possible triples is at most $`\sqrt{NE_+(X)}`$ by Cauchy–Schwarz on the two $X$ difference multiplicities and then over the last row. This is $`o(N^2)`$ and each integral is at most $`4/N^2`$. Thus the bounded part vanishes at fixed $R$. Letting $A$ increase last proves $`\limsup\mathbb E T\le M^3+hBM^2`$ under the supposition. The original common clock is preserved throughout. Dividing by a triple gcd is valid for a single marginal estimate only.

## Scalar check

Set $`K=\lfloor(k+2)^2/4\rfloor`$ and $`H'=\lfloor(\ell+1)^2/4\rfloor`$. The integer maxima of $u(k+2-u)$ and $`(u-1)(\ell+2-u)`$ give
\[
 T\ge k(U)_2-K(U-1)_+(1-J)-H'UJ
\]
apart from a bounded loss on the shared-centre event when $`U\le k+1`$. For $`U\ge k+2`$ the leading term already equals $`k(U)_2`$. The exceptional loss therefore vanishes in expectation. Using $`\mathbb E(U)_2\to y^2`$, the first moment with $J$ and the last-exit estimate yields
\[
 0\ge k y^2-(k-\ell)BM^2-M^3
       +K\{(1-w)(1-y)-d^2/2\}-H'yw.
\]
Replace $M$ by $`8/5-B`$ to decrease the right-hand side. Completing the square in $y$ bounds that expression below by
\[
 G=K(23/25-w)-(k-\ell)B(8/5-B)^2-(8/5-B)^3
       -\frac{(K-(K-H')w)^2}{4k}.
\]
It is concave in $w$. Put $`w_0=B(9/10-2B/5)`$ and $`w_1=B-B^2/4`$, so $`0\le w_0\le w_1`$. For $`w\le w_0`$ take $(7,4)$. On $`[w_0,w_1]`$ take $(7,2)$ for $`B\le1/2`$ and $(9,2)$ otherwise.

The following are the independently recomputed smallest degree-four Bernstein coefficients for each endpoint, after scaling the indicated $B$ interval affinely onto $`[0,1]`$.

| $`(k,\ell)`$ | $w$ | $B$ interval | Minimum coefficient |
|---|---|---|---|
| $(7,4)$ | $0$ | $`[0,1]`$ | $16/875$ |
| $(7,4)$ | $`w_0`$ | $`[0,1/4]`$ | $333/112000$ |
| $(7,4)$ | $`w_0`$ | $`[1/4,1]`$ | $197/28000$ |
| $(7,2)$ | $`w_0`$ | $`[0,1/2]`$ | $137/28000$ |
| $(7,2)$ | $`w_1`$ | $`[0,1/2]`$ | $16/875$ |
| $(9,2)$ | $`w_0`$ | $`[1/2,1]`$ | $449/2250$ |
| $(9,2)$ | $`w_1`$ | $`[1/2,1]`$ | $57/500$ |

For a direct check, if the affine substitution gives $`\sum_i c_i z^i`$, coefficient $j$ is $`\sum_{i\le j} c_i\binom ji/\binom4i`$. The smallest of all 35 values is $`333/112000\gt 0`$. Nonnegativity and the partition of unity for the Bernstein basis prove positivity on every closed interval. The supposition about vanishing mass on every fixed positive power is contradictory.

## Conclusion and boundary

For some fixed $`A,\kappa\gt 0`$ and on a subsequence, one normalized class has positive limiting lower mass on $`N^\kappa\le H\le AN`$. It has three distinct actual centres and both $`a\cdot v=a\cdot m=0`$. Its completion sums are bounded at each time. These conditions imply the hypotheses of the separate large-coefficient exclusion, including its weaker allowance of mass $`N^{-o(1)}`$. No uniform exponent in $`\kappa`$ or effective starting value of $N$ is required.

A failure restricted to a designated subset does not imply a small pair count in its complement. The directional estimate and the omission of all axis events above rely on the whole-table hypothesis. This audit does not extend that simplification to arbitrary complements. Also, $`G_N=0`$ need not preclude equality at the threshold, which counts as success in the lonely runner conjecture at $N=n+1$.
