# Independent mathematical audit of sparse sampling

## Verdict and scope

I found no gap in the proofs of Theorems 1.1 and 1.2 of *Sparse Sampling of Minimal Near Covers in the Lonely Runner Problem* or in its counting corollary, **with the common-point interpolation parameter in Lemma 3.2**. An earlier parameter choice does not justify the proof. The distinction matters even for low-degree polynomials.

The two existence statements may use different markings of the same sample. Within Theorem 1.2 one marking must work for both tests and for all but the stated number of probes. Its selection may use the full table. The sample alone need not identify a successful marking.

| Result | Outcome of this review | Limitation |
| --- | --- | --- |
| Theorem 1.1, L-482 | Derivation checked, including the list size at arbitrary height | List cardinality gives no bound on the largest candidate or the height of a positive fraction of pairs |
| Theorem 1.2, L-483 | Derivation checked with the corrected interpolation argument | Requires a sparse set of low pairs from the probes to the whole table |
| Corollary 5.3, L-481 | Counting argument checked | Describes unordered speed sets given a height bound |
| Endpoint sampling, L-475 and L-476 | Conditional variance, interpolation and simultaneous row estimates checked below | The endpoint test has a different sampling population and requires a separate full-table discrepancy input |
| Boundary examples, L-477 | The cut and probability quantifiers are essential | None of the examples with positive avoidance refutes a statement about minimal near covers |

This is an internal mathematical review. It does not supply external peer review, formal verification or a proof of the Lonely Runner Conjecture. The source identifiers and the edition compared are recorded at the end.

## The hypotheses used by the two sampling theorems

Let $`N\ge3`$ be an integer and let $W$ be a set of $`n\le N`$ distinct positive integer speeds with common starting point. All time averages use Lebesgue probability measure on $`\mathbb R/\mathbb Z`$. Write $`\|t\|`$ for distance to an integer and set

```math
B_v(t)=1_{\{\|vt\|\le 1/N\}},\qquad
Z_A=\sum_{v\in A}B_v,\qquad
F_A=1_{\{Z_A=0\}},\qquad G_N(A)=\mathbb E_t F_A.
```

The threshold is closed for hits and strict for avoidance. The exact conjecture at $N=n+1$ accepts equality. No normalization by a common divisor is required.

Fix $`0\lt b,\delta\lt 1`$. The needed statements about the original table are

```math
G_N(W)\le be^{-2}/2,\qquad G_N(A)\ge b
\quad\text{whenever } A\subseteq W,\quad |W\setminus A|\ge\delta N.
```

In particular $`|W|\ge(1-be^{-2}/2)N/2`$. For a minimal near cover the first measure tends to zero and for each fixed $`\delta`$ a suitable $`b\gt 0`$ works eventually. The loss is measured against $N$, even when the number of speeds is smaller.

Write $`L(i,v)=\max(i,v)/\gcd(i,v)`$ and $`\mathcal C_i(f)=N\mathbb E_t[(B_i-2/N)f]`$. Both theorems take $`r\to\infty`$ with $`r=o(\log N)`$. The sample $E$ is uniform of size $`\lfloor |W|/r\rfloor`$, or consists of independent selections of probability $1/r$. A permissible marking satisfies

```math
S\subseteq E,\qquad |W|/(40r)\le |S|\le |W|/(2r).
```

For a suitable fixed $`K=K(b,\delta)`$, Theorem 1.1 produces with probability tending to one a marking for which all but $`2\delta N`$ original speeds have a neighbour in $S$ of height at most $`e^{Kr}`$, or pass $`|\mathcal C_i(F_S)|\ge e^{-Kr}`$. Equality of the two speeds is allowed in the neighbour test. The second theorem uses probes $`R\subseteq W`$, $`|R|\gg N`$, and a sequence $`D_N\to\infty`$ with

```math
\#\{(i,v)\in R\times W:L(i,v)\le D_NN\}=o(N^2).
```

It gives a marking with both $`|\mathcal C_i(F_{S_i})|`$ and $`|\mathcal C_i((Z_{S_i}-1)_+)|`$ at least $`e^{-Kr}`$ for all but $`2\delta N`$ probes, where $`S_i=\{v\in S:L(i,v)\gt D_NN\}`$. The two signs may differ. $`Z_{S_i}`$ counts original rows, including hits at coincident rational centres.

## Reconstruction of the common marking

### Selecting batches before drawing the sample

For the first argument take every row as a probe, with $`H_i`$ the height neighbourhood through $`e^{Kr}`$. Each possible neighbour is determined by the numerator and denominator of its reduced ratio to $i$. Thus $`|H_i|\le e^{2Kr}=o(N)`$ for any fixed $K$. For the second argument use the neighbourhood through $`D_NN`$. If the cross count is $`\epsilon_NN^2`$, discarding probes with more than $`\sqrt{\epsilon_N}N`$ neighbours costs at most $`\sqrt{\epsilon_N}N`$ probes. The discarded speeds remain in the population. In either construction each retained probe belongs to its own $`H_i`$, and $`h=\max_i |H_i|=o(N)`$.

Start $A$ with the rows outside the retained probe set. Let $`I=W\setminus A`$, $`\mu=2|I|/N`$ and $`f(z)=\mathbb E_t[F_A z^{Z_I}]`$. For $`0\le z\le1`$ and $`0^0=1`$,

```math
\frac1N\sum_{i\in I}\mathcal C_i\left(F_{A\setminus H_i}z^{Z_{I\setminus H_i}}\right)
\ge f'(z)-\mu f(z)-\frac4{N^2}\sum_{i\in I}|H_i|.
```

On the positive part $`B_i=1`$, removing $i$ itself reduces the exponent by at least one. Deleting any additional hits only increases the term. At $z=0$ the derivative contribution of a row with $`B_i=0`$ is defined as zero. The negative part changes only on a set of measure at most $`2|H_i|/N`$, with coefficient $`2/N`$. This establishes (2.2), including its direction and the factor of $N$.

If $`|I|\ge\delta N`$, integrating against $`e^{-\mu z}`$ leaves the main term $`e^{-\mu}G_N(A)-G_N(W)\ge be^{-2}/2`$. Each signed functional has total variation at most four. Truncating the last $`\xi=be^{-2}/64`$ of the integration interval costs at most $`4\xi`$. For large $N$ the remaining integral exceeds $2a$ with $`a=be^{-2}/8`$. At one point at least $aN/4$ summands are at least $a$, since each is at most four and there are at most $N$ of them. Move those rows into $A$ and repeat. There are at most $`\lceil4/a\rceil`$ selected batches, plus the initial and final parts. Fewer than $`\delta N`$ probes remain unselected.

For the resulting parts $`I_\ell`$ put

```math
U_i(\mathbf z)=\mathcal C_i\left(\prod_\ell z_\ell^{Z_{I_\ell\setminus H_i}}\right).
```

Setting earlier coordinates to zero and all remaining coordinates to the selected real point recovers the witness for each batch. This argument needs a fixed bound on the number of parts. It permits a different $`H_i`$ for each row.

### Why the corrected interpolation is needed

Conditioning on the phase of the larger speed gives an equally weighted grid of $L(i,v)$ phases for the smaller speed. A closed arc has grid-count error at most two. Multiplication by the larger speed's hit probability gives $`|\mathrm{Cov}_t(B_i,B_v)|\le4/(NL(i,v))`$, also valid on the diagonal.

For the second theorem introduce

```math
V_i(\mathbf z)=U_i(\mathbf z)+N\sum_\ell(1-z_\ell)
  \sum_{v\in I_\ell\setminus H_i}\mathrm{Cov}_t(B_i,B_v).
```

The plus sign follows from $`(Z-1)_+=Z-1+1_{\{Z=0\}}`$. On the closed polydisc $`|V_i-U_i|\le8/D_N`$. At a witness point for $`U_i`$, both factors are real and $`U_iV_i\ge a^2/2`$ eventually. Elsewhere the product has modulus at most 20 for large $N$. Interpolating this product avoids any assumption that $`1/D_N`$ is smaller than the eventual exponentially small threshold.

For Theorem 1.1 use $`P_i=U_i`$, and for Theorem 1.2 use $`P_i=U_iV_i`$. Each has modulus at least $`a^2/2`$ somewhere in $`[0,1-\xi]^d`$. The following compactness step is uniform over all degrees. If the sublevel set $`|P_i|\lt u`$ in $`[1/4,1/2]^d`$ could have a positive fraction bounded away from zero as $`u\downarrow0`$, a sequence of offending polynomials would have a locally uniform limit, by bounded Taylor coefficients and a diagonal subsequence. Compactness of the first box keeps the limit nonzero somewhere. Uniform convergence on the second box implies that its zero set there has positive real measure. Taking one-variable slices by Fubini and applying the identity theorem successively rules this out. Averaging now gives one $`\mathbf z^0`$ where at most $`\delta N/8`$ selected rows have $`|P_i|\lt u`$, for some fixed $`u\gt 0`$ depending only on the fixed inputs.

**Test of the former parameter.** As an analytic example take $a=1/128$ and $`U(z)=V(z)=a(1-z)^8`$. Both factors have modulus at most two on the unit disc, agree identically, and have value $a$ at zero. Throughout the entire second real interval,

```math
|U(z)V(z)|\le a^2(3/4)^{16}\lt a^2/8.
```

The old remainder estimate $`a^2/8`$ therefore need not be smaller than the value available after the common point is chosen. This example diagnoses a gap in an inference about bounded polynomials. It makes no claim about realization by speeds.

For the retained rows put $`g_i(t)=P_i(\mathbf z^0+(\mathbf 1-\mathbf z^0)t)`$. The affine map preserves the polydisc bound. The necessary input is now $`|g_i(0)|\ge u`$. Lemma 3.2 takes

```math
m=\lceil8r\log(80/u)\rceil,\qquad l=\lceil8m/\delta\rceil.
```

For any $m$ nodes $`t_j=1-p_j`$ from the $l$ equally spaced choices of $p$ in $`[1/(8r),1/(4r)]`$, $`20\prod t_j\le u/4`$. Integrating $`g_i(z)/(zB(z))`$ on the unit circle with $`B(z)=\prod_j(z-t_j)/(1-t_jz)`$ and multiplying the residue identity by $B(0)$ gives the inequality

```math
u\le 20\prod_j t_j+
\sum_j |g_i(t_j)|(1-t_j^2)
       \prod_{k\ne j} t_k\frac{1-t_jt_k}{|t_j-t_k|}.
```

After sorting, the fraction in the product is at most $`4l/|j-k|`$. Summing the coefficients gives at most $`(8l)^{m-1}/(m-1)!=\exp(O_{u,\delta}(r))`$. The factorial is essential for this exponent. Fewer than $m$ nodes can be bad for any one row at threshold $`e^{-Cr}`$ for sufficiently large fixed $C$. A common node costs at most another $`\delta N/8`$ rows. For the product, divide by the upper bound of the opposite factor to retain both estimates at level $`e^{-C_0r}`$, increasing $`C_0`$ by a fixed amount. The batch rates $`p_\ell=(1-z_\ell^0)p`$ lie in $`[1/(16r),1/(4r)]`$. All constants through $`C_0`$ are uniform before choosing $K$.

### Two-time variance and transfer to the required law

First include rows independently at rate $1/(2r)$ and then retain them independently at rates $`2rp_\ell`$ within the preliminary sample. Unconditionally the final inclusion indicators $`J_v`$ are independent with means $`p_{\ell(v)}`$. In this proof only, set $`S_i=S\setminus H_i`$ for both theorems. The signed tests are

```math
X_i=\mathcal C_i(F_{S_i}),\qquad
Y_i=X_i+\sum_{v\notin H_i}J_v N\mathrm{Cov}_t(B_i,B_v).
```

The sum runs over $W$. Their means are $`U_i(\mathbf1-\mathbf p)`$ and $`V_i(\mathbf1-\mathbf p)`$. The second test is used only for the far probes. No independence of these tests is available.

I checked the variance bound by keeping the row probabilities in the covariance. With $`A_t=\{v\in W\setminus H_i:B_v(t)=1\}`$ and $`q(A)=\prod_{v\in A}(1-p_{\ell(v)})`$, the covariance over the sampling law is exactly

```math
q(A_t\cup A_{t'})(1-q(A_t\cap A_{t'})).
```

It is nonnegative and at most $`e^{-s_t}\sum_{v\in A_t}p_{\ell(v)} B_v(t')`$, where $`s_t=\sum_{v\in A_t}p_{\ell(v)}`$. For $`\nu_i=N|B_i-2/N|\,dt`$, the grid bound gives $`\nu_i(B_v=1)\le 8/N+4/D`$ when $`L(i,v)\gt D`$. Integrate in $t'$ first and use $`s_t e^{-s_t}\le1`$. The resulting upper bound on $`\mathrm{Var}(X_i)`$ is $4(8/N+4/D)$. An empty active set contributes zero. In particular the weaker $`O(r(N^{-1}+D^{-1}))`$ in Lemma 4.1 suffices.

* For Theorem 1.1 take $`K\gt 2C_0+3`$ and $`D=e^{Kr}`$. Chebyshev at half the threshold $`e^{-C_0r}`$ has failure probability $o(1)$ uniformly per retained row. If $S$ meets $`H_i`$, the row has its required neighbour. If it misses, the successful integral uses exactly $`F_S`$.
* For Theorem 1.2 take $`D=D_NN`$. The variance of the added linear sum is at most $`16/(ND_N^2)`$ by independence of the row indicators. Use $`\mathrm{Var}(X+Z)\le2\mathrm{Var}(X)+2\mathrm{Var}(Z)`$, allowing arbitrary dependence. Each failure probability is bounded above by $`N^{-1+o(1)}`$. This is an upper bound, so it permits a probability of zero.

The expected number of additional failures is $o(N)$. Markov's inequality permits $`\delta N/2`$ failures with probability tending to one, simultaneously for the required tests. Adding $o(N)$ discarded probes, fewer than $`\delta N`$ unselected probes and $`\delta N/4`$ interpolation losses gives fewer than $`2\delta N`$ exceptions eventually. The mean of $`|S|`$ lies between $`|W|/(16r)`$ and $`|W|/(4r)`$, and its variance is at most the mean. Both size cutoffs consequently hold with probability tending to one.

The property that a sample **contains** a successful marking is increasing under enlargement of the sample. An unsuccessful preliminary sample forces failure of the joint experiment. Couple its binomial size to a uniform permutation prefix. That size exceeds $`\lfloor |W|/r\rfloor`$ with probability $`O(r/|W|)`$ at most. For a Bernoulli sample of rate $1/r$, use nested inclusion events. These operations keep the marking itself unchanged. A fixed-size sample does not have independent row indicators, and the argument never imposes that condition on it.

## Candidate count and encoding

Each selected neighbour contributes at most $`e^{2Kr}`$ candidates. For any $m$ different speeds passing the correlation test, choose signs making the correlations nonnegative. Cauchy–Schwarz, $`\|F_S\|_2\le1`$ and the grid estimate imply

```math
\frac{m^2e^{-2Kr}}{N^2}\le
\sum_{v,w}|\mathrm{Cov}_t(B_v,B_w)|
\le\frac4N\sum_{v,w}1/L(v,w).
```

Lemma 5.1 majorizes $1/L(v,w)$ by $`\gcd(v,w)/\sqrt{vw}`$. Replacing entries less than $1/m$ by zero costs at most $m$ in the sum. For the resulting symmetric matrix $T$, a nonzero step with reduced ratio $`a_j/b_j`$ has $`a_jb_j\le m^2`$. In a closed walk of length $2k$, the two products equal the same integer $P$ and the weight is $`1/P`$. In fact $`P\le m^{2k}`$, so the paper's larger cutoff $`m^{4k}`$ is safe. A starting vertex and both ordered factorizations specify the walk. Writing $`\tau_s`$ for the ordered factorization count gives

```math
\mathrm{tr}(T^{2k})\le
m\sum_{P\le m^{4k}}\tau_{2k}(P)^2/P
\le m(1+4k\log m)^{4k^2}.
```

For each prime, match the units in the two ordered exponent lists by a deterministic rule to make an integer matrix with those margins. Its margins recover the two lists, so $`\tau_s(P)^2\le\tau_{s^2}(P)`$. Extending the remaining harmonic sums separately gives the last bound. The even trace controls the operator norm even if truncation has introduced negative eigenvalues. Applying it to the all-ones vector and choosing $k$ of order $`\sqrt{\log m/\log\log(3m)}`$ shows first $`\log m=O(\log N)`$ and then

```math
m\le N\exp\left(O_{b,\delta}\left(r+\sqrt{\log N\log\log N}\right)\right).
```

This holds for every finite selection of passing speeds and therefore rules out an infinite list. Enumeration is also finite by integration by parts. The primitive of $`B_v-2/N`$ can have supremum norm at most $2/(Nv)$ and the total variation of $`F_S`$ is at most $`2\sum_{x\in S}x`$. Thus the second test need only inspect $`v\le4e^{Kr}\sum_{x\in S}x`$. The bound depends on the sizes of the marked integers, even though the cardinality estimate does not.

For Corollary 5.3, let $`H\ge N`$ be known and $`r=\lceil\sqrt{\log N}\rceil`$. Record $S$, the omitted speeds and their lengths, then the rank of the remaining unordered subset in the candidate set of size $M$. If $`M\le2N`$ use the incidence vector. Otherwise $`\sum_{j\le N}\binom Mj\le(N+1)(eM/N)^N`$. Rounding the ratio cutoff up to a binary power and the correlation threshold down to its reciprocal makes all comparisons rational. The exponent can be included in the header. The claimed bound follows,

```math
(2\delta N+N/r)\log_2 H+
O_{b,\delta}(N\sqrt{\log N\log\log N}).
```

Along a fixed minimal sequence let $`\delta=1/j`$ and choose successive starting indices so that the failure probability, the exponent loss divided by $`\log N`$, and $`K_jr/\log N`$ are all at most $1/j$. This yields $o(N)$ omitted rows and a list of size at most $`N^{1+o(1)}`$. For the bounded-interval encoding the bit cost is $`o(N\log H)`$. The rate may depend on the sequence. The marking and omissions describe the unordered table itself without any discarded portion of a larger table.

## Application and the limits of the inference

The companion residual argument is used only to supply the table and the sparse cross count for the application to the half-table assertion H. H asks for absolute $`c,\rho,K\gt 0`$ such that, for all sufficiently large $N$, each $`\lceil N/2\rceil`$-row subset of a table with $`G_N\lt c`$ contains at least $`\rho N^2`$ ordered distinct pairs of height at most $KN$.

The relevant implication uses a positive-density residual $R$ of a minimal near cover with additive energy $`E_+(R)=o(N^3)`$, where $`E_+`$ counts ordered solutions of $i+j=k+l$. Here is the check of the cross-count step, taking the companion proposition *Concentration of weighted pairs* as an input. Assign each reduced denominator to its slowest multiple in $W$. Let $`x_v`$ be the fraction of row $v$'s centres assigned to it. Deleting every row with $`x_v\lt \epsilon`$ loses at most $`2\epsilon`$ of the covered measure. Every newly uncovered point had a covering representative among the deleted rows. Minimality therefore makes their upper density tend to zero with $`\epsilon`$. If a fixed height cutoff $CN$ contained a positive fraction of $`R\times W`$, fixing $`\epsilon`$ first would leave a positive fraction of total weight $`\sum x_i x_v`$ in units of $`N^2`$. Both endpoint weights meet the denominator allocation condition. The cited proposition would then place $`\gg N`$ residual rows in some $`d[KN]=\{dj:1\le j\le KN\}`$ with $K$ fixed. For that intersection $P$,

```math
|P|^4\le |P+P|E_+(R)\le 2KN E_+(R)=o(N^4),
```

a contradiction. One can now let $`D_N`$ diverge sufficiently slowly. This use of the full $`R\times W`$ hypothesis cannot be replaced by a bound on pairs internal to $R$ without justification.

Equation (6.1) is a sufficient obstruction that remains open. Take a fixed $`\rho\gt 0`$. If **every** permissible marking leaves at least $`\rho N`$ probes with readings bounded by $`N^{-\alpha}`$ for some fixed $`\alpha\gt 0`$, and this event has probability bounded below along a subsequence, then choosing $`2\delta\lt \rho`$ contradicts Theorem 1.2. The bad probes may depend on the marking. A bound for one predetermined marking would leave the selection freedom intact. The companion extraction of a suitable minimal sequence is a separate upstream result. Neither theorem by itself proves H.

## The endpoint experiment in the companion paper

### Records, masks and probability space

This second experiment samples a complement $`C=B\sqcup V`$ fixed after a cut. Here $B$ denotes a structured set of speeds, distinct from a hit indicator $`B_v`$. Use retained exit rows $`X'\subseteq C`$ and probe rows $`Y'\subseteq Y`$, where $C$ and $Y$ are disjoint parts of the table. Each $`x\in X'`$ and $`y\in Y'`$ is comparable with a scale $T$. All possible blockers in $C$ are at most a fixed multiple of $T$. Use the prescribed fixed $`M\gt 2`$ and radii $`3/4\le r_y\le1`$, chosen before sampling. A record uses

```math
t_a=(m+1/N)/x,\quad 0\le m\lt x,\quad
n'=\lfloor yt_a+1/2\rfloor,\qquad u=N(yt_a-n'),\qquad d=y/\gcd(y,n').
```

For a table $A$ let $`a_A(d)`$ be its smallest multiple of $d$, or infinity if absent. Require $`x\nmid my`$, $`L(x,y)\gt D_NN`$, $`x=a_C(x/\gcd(x,m))`$ and $`y=a_Y(d)`$ in the full probe table $Y$. For a fixed margin $`0\lt \delta\lt 1/2`$ use $`\delta\le|u|\le M-\delta`$ and $`|u|\ge y/a_C(d)+\delta`$, interpreting a missing multiple as a zero threshold. The signed weight is $`w_a=P_{r_y,M}(u)/(Ny)`$, with

```math
P_{r_y,M}(u)=\mathrm{sgn}(u)
   \left(\min(|u|,r_y)-(r_y/M)\min(|u|,M)\right).
```

The following disjoint sets of blockers exclude $x$.

* $`R_a`$ is empty for $`x\in V`$. For $`x\in B`$ it contains the other rows of $B$ individually preventing ownership of the right endpoint. This includes an interior hit, a hit starting there, and an end tie won by a slower row.
* $`Q_a`$ uses representatives in $C$ hitting to scaled radius $`1-\delta`$, at a centre different from both prescribed centres and with both additional heights greater than $`D_NN`$. For $`x\in B`$ the blocker must lie in $V$.

For $`T_a=R_a\cup Q_a`$, the identity

```math
\Xi(E)=\sum_a w_a 1_{\{E\cap R_a=\varnothing\}}1_{\{E\cap Q_a\ne\varnothing\}}
      =\sum_a w_a\left(1_{\{E\cap R_a=\varnothing\}}-1_{\{E\cap T_a=\varnothing\}}\right)
```

keeps each contributing record once. Neither of the two representative assignments changes with $E$. The probe is guaranteed only within $`M/N`$. The endpoint application uses a fixed $`c\gt 0`$ with $`\Xi(C)\ge c`$. The derivation of that positive discrepancy from failure of H belongs to the separate residual analysis. In the following sampling arguments I use it as an explicit premise wherever needed.

With $`g=\gcd(x,y)`$, the integer $my-xn'$ ranges through multiples of $g$ in an interval of length $`2Mx/N`$, with at most $g$ lifts for each value. Since $`g\ll x/(D_NN)`$, there are $O(x/N)$ records per pair and the absolute weight of one pair is $`O(N^{-2})`$. This gives $`\sum_a|w_a|\le B_0`$ for a fixed constant, and an absolute bound $`O(N^{-1})`$ per vertex on either side.

### Influence and the source of the moment estimate

Write $`Z_{A,J}^{\mathrm{cen}}`$ for the number of distinct rational centres hit in $A$ at phase radius $`J/N`$. The two geometric inputs are bounded moments of every fixed order $`q\lt 3`$ for fixed $J$, and a bound $`4J^2/N^2`$ for the measure of distinct-centre simultaneous hits by two specified rows. The latter follows by summing the even, decreasing intersection length over nonzero multiples of the inverse least common multiple, with the gcd multiplicity. The two one-sided sums are bounded by the integral. With differences restricted to nonzero multiples of an additional integer $l$, the bound gains $1/l$.

I checked the use of [Koukoulopoulos, Maynard and Yang, arXiv 2404.14628v2, Theorem 2 and the remark on printed and PDF page 3](https://arxiv.org/pdf/2404.14628v2#page=3). In the variance theorem take $`Q=\max A`$ and $`\psi(d)=Jd/(N a_A(d))`$ through $Q$, zero when absent, then $1/2$ beyond $Q$ to meet the divergence hypothesis. At $`J\lt N/2`$ this counts precisely the representative centres up to null boundaries. The variance constant is uniform in the prescribed finite prefix. The theorem bounds the variance by $`\Psi+O_\epsilon(\Psi^{1+\epsilon})`$, with $`\Psi\le2J`$. The higher moment used here requires the companion paper's additional multiplier argument.

In that argument $D=H/100$ and the primes lie in $`(D,2D]`$. At least a fixed fraction of the ordered centre pairs are used on average over translations in the same-valuation case or the split-valuation case. If the first denominator has $`p`$-valuation $a$, the map $`s\mapsto ps+b/p^a`$ gives weight $`p^{-a}`$ per choice of $b$. When $`a\gt 0`$ the first output denominator and numerator impose one residue of $b$ modulo $p$. The $`p^{a-1}`$ choices each have at most $p$ preimages of the time, giving total preimage weight at most one. For $a=0$ the first denominator is prime to $p$, so its centre and signed offset determine the original time. In the split case one must count the other output centre in the table of divided speeds $j/p$ when its denominator decreases by $p$. This avoids assuming that its old speed still owns it. The slope gives a factor at least $D$. Using the difference estimate with $l$ the product of the distinct primes in the expansion of a fixed $`k`$-th power gives the recursion for the supremum $F(H)$ of the second-moment tail,

```math
F(H)\ll_{k,\epsilon}(\log H)H^{-1+\epsilon+1/k}
    +H^{-1/2+\epsilon/2}F(H/4)^{1/2}.
```

The starting bound $`F\le6`$ follows from the pair and first-moment estimates. Choosing $`\epsilon,1/k\lt \eta/4`$ closes induction at $`O_\eta(H^{-1+\eta})`$. Splitting into a fixed number of smaller tables at denominator $`\lfloor N/\lceil J\rceil\rfloor`$ gives the asserted moments for fixed wider arcs. This argument counts distinct centres throughout. Applying it to the raw $`Z_A`$ of Theorem 1.2 would be unjustified.

For the sampling influence write $`I(D)=\sum_{a:T_a\cap D\ne\varnothing}|w_a|`$. Every $`v\in T_a`$ has a hit at $`t_a`$, including vetoes at exact endpoints. It cannot hit at $x$'s centre, since $x$ is its slowest representative and $`v\gt x`$ would already be outside its arc. It cannot hit at $y$'s centre, since that would give $`|u|\le y/v\le y/a_C(d)`$. Comparing lifts is valid since the two time radii sum to less than one eventually.

Thicken the endpoint to an interval of radius $e=1/(NT)$ and take fixed $J$ large enough for all the indicated centres to remain in the wide arcs. For each of $`A=C,Y`$ count only centres with an accompanying hit from $D$ at a different centre. The first moment of this restricted count is $`O(|D|/N)`$ by the pair estimate. Interpolating between the first and $`q`$-th moments for $`2\lt q\lt 3`$ bounds its second moment by $`O((|D|/N)^\theta)`$ with $`\theta=(q-2)/(q-1)`$. The two centres recover both representatives and the full lift $m$. Hence the product of the restricted counts dominates the multiplicity of the affected intervals. Since $`|w_a|\ll e`$, Cauchy–Schwarz gives

```math
I(D)\ll_\theta (|D|/N)^\theta,\qquad 0\lt \theta\lt 1/2.
```

The companion paper needs only the weaker exponent $1/5$, from Hölder on the union of the widened hits. Either argument applies to an entire changed set of rows. No endpoint claim at $`\theta=1/2`$ is needed.

### Conditional variance and a check against mixing the sample sizes

Put

```math
f(z)=\sum_a w_a\big(z^{|R_a|}-z^{|T_a|}\big),\qquad
\Upsilon_j(E)=\sum_a w_a1_{\{|E\cap R_a|\le j\lt |E\cap T_a|\}},\qquad \Upsilon_0=\Xi.
```

For independent selections of probability $p$, $`\mathbb E\Xi=f(1-p)`$. In a uniform sample of exactly $k$ out of $`m_C=|C|`$ rows, each avoidance probability is instead $`\binom{m_C-t}k/\binom{m_C}k`$ for a set of $t$ rows. When $`|k-pm_C|\le1`$ the difference from $`(1-p)^t`$ is $O(1/(k+1))$ uniformly in $t$. For $`1\le t\le m_C/2`$ compare each factor $`(1-k/(m_C-i))_+`$, $`0\le i\lt t`$, of the hypergeometric product with $`z_k=1-k/m_C`$. Clipping at zero keeps the correct product even when fewer than $k$ rows remain. Telescoping costs at most $`kt(t-1)z_k^{t-1}/m_C^2`$, and the rounding error costs at most $`t e^{-(k-1)(t-1)/m_C}/m_C`$ for $`k\ge2`$. For longer sets use $`z_k^t\le e^{-k/2}`$, with the analogous bound after rounding. The remaining bounded $k$ and the empty set are immediate.

A direct proof of the fixed-size variance splits $`\Upsilon_j`$ into four nonnegative threshold functions with signs, using the two masks and the two signs of the weights. For one such function, assign each successful record to $h=j+1$ of its witnesses deterministically from the final sample. Give each witness the full absolute record weight. The decreasing scores satisfy $`c_{(i)}\ll hN^{-\theta}i^{\theta-1}`$ by the set influence bound. Replacing one selected row can lower the function by at most the score of that row. Reveal the first $k$ entries of a uniform permutation. At each step compare two independent next choices by swapping their labels in the completion. Conditional variance equals the expected squared positive difference of their conditional means by symmetry. Jensen's inequality bounds this by the expected squared score of the first choice. After averaging over the past, its position is uniform in the final set. Thus each step costs at most $`k^{-1}\mathbb E\sum c_v^2`$. Sum the steps and use the triangle inequality in $`L^2`$ for the four functions to get

```math
\mathrm{Var}_k\Upsilon_j\ll_\theta (j+1)^2N^{-2\theta}.
```

The endpoint sample sizes are functions of a common random integer $s$. Consequently $`\mathrm{Var}\Xi=\mathbb E_s\mathrm{Var}_{k_s}\Xi+\mathrm{Var}_s(\mathbb E_{k_s}\Xi)`$. The second term is necessary. For an abstract record system on $N$ rows with one positive record of weight $`1/N`$ per singleton $`Q_a`$ and all $`R_a`$ empty, $`\Xi(E)=|E|/N`$. Every fixed-size variance vanishes. Under the perturbation below, the variance of the conditional means is asymptotic to $`1/(3r^4)`$, since $`\mathrm{Var}s=r^4(r^4+1)/3`$ and rounding costs at most $`1/N`$. This example is a test of the probabilistic inference only.

The optional exponential tail uses [Sambale and Sinulis, arXiv 2010.16289v1, Proposition 1.7, printed and PDF page 6](https://arxiv.org/pdf/2010.16289v1#page=6). Its full binary multislice has multiplicities $`(m_C-k,k)`$ and convex distance defined by weighted coordinate disagreement. The exponential moment has denominator 144. Deleting the largest $`\lfloor N(u/(2Ah))^{1/\theta}\rfloor`$ scores removes at most $u/2$ when $`I(D)\le A(|D|/N)^\theta`$. Normalizing the remaining scores by their Euclidean norm separates levels at distance squared $`\gg_\theta N(u/(Ah))^{1/\theta}`$. This gives the stated scale about a median and then the mean. The variance argument above and the basic simultaneous lower bounds do not require this external input.

### The random grid and simultaneous lower bounds

Use the even integer

```math
r=2\left\lfloor\frac{\log N}{2(\log\log N)^2}\right\rfloor,\qquad
s\text{ uniform on the integers from }-r^4\text{ to }r^4,\qquad
p_\pm=1/r\pm s/r^6 .
```

Alternate the two probabilities starting with $`p_+`$. For a uniform permutation of $C$, take consecutive blocks $`E_\ell`$ ending at $`\lfloor m_C\sum_{k\le\ell}p_k\rfloor`$. The sum is one because $r$ is even. A given block is marginally uniform of its prescribed size, and that size differs from $`m_Cp_\ell`$ by less than one. The same $s$ is used in every block.

Assume $`f(0)=\Xi(C)\ge c\gt 0`$, so $`m_C\gg N`$ by influence. The disk bound is $`2B_0`$. Any $`m=\lceil2r\log(4B_0/c)\rceil`$ distinct grid nodes $`z=1-p_+`$ have product at most $`c/(4B_0)`$. The residue bound used above, with node spacing $`r^{-6}`$, implies that at least one such node has

```math
|f(z)|\ge b_*=\frac{c}{4m(2r^6)^{m-1}}.
```

At most $2(m-1)$ perturbations therefore fail for either sign. This costs $`O(r^{-3})`$ **once**, and $`b_*=\exp(-O(r\log r))=N^{-o(1)}`$. Given a good perturbation, the independent-sampling variance with exponent $1/5$ and a binomial-prefix coupling to the prescribed size cost $`O(N^{-1/5}b_*^{-2}+N^{-1/3})`$ per block. Indeed a size change of at most $`2N^{2/3}`$ changes the discrepancy by $`O(N^{-1/15})`$. Summing over all $r$ marginal failure probabilities costs $`o(r^{-3})`$. The sharper fixed-size variance above gives the same conclusion directly by comparison of the two means. There is no assumption of independent blocks.

Thus all blocks have absolute discrepancy at least $`b_*/2`$ except with probability $`O(r^{-3})`$. After retaining the contributing sign, deleting pairs with fewer than $`\epsilon b_*x/N`$ such labels costs $`O(\epsilon b_*)`$ summed over all pairs. Since one pair contributes $`O(N^{-2})`$, there remain $`N^{2-o(1)}`$ pairs, each with at least $`(x/N)N^{-o(1)}`$ labels. This argument allows a different sign and different pairs in different blocks.

### The rowwise strengthening, L-476

Write $`\Xi_y`$ for the sum restricted to one probe. The fixed positive full discrepancy and uniform per-probe absolute weight $O(1/N)$ imply that a fixed positive fraction of probes satisfy $`N\Xi_y(C)\ge c/2`$. Restrict attention to these probes, chosen before drawing the sample.

To check concentration simultaneously in the rows, set $`H=N^{1/4}`$ and temporarily discard records whose thickened interval spends at least half its length where either distinct-centre count exceeds $H$. Hölder with two moments of order $5/2$ and Markov's inequality bound the discarded absolute weight by $`O(H^{-1/2})=O(N^{-1/8})`$. At most $`O(N^{15/16})`$ vertices on either side can lose more than $`N^{-1/16}`$ in weight after multiplying by $N$.

For each remaining vertex and a fixed blocker the good portion of each retained interval has length at least $e$. There are at most $H$ such intervals at each good time, since one vertex is fixed and the other centre recovers its row. The blocker and the fixed vertex must occur at different centres. The pair estimate therefore bounds the change of the truncated normalized reading on toggling one blocker by

```math
O(NH\cdot N^{-2})=O(N^{-3/4}).
```

This estimate is for the truncated sum, before putting the discarded records back. The bounded-difference martingale for independent row selections at tolerance $`N^{-1/16}`$ then gives failure probability at most $`2\exp(-c' N^{3/8})`$ per vertex. The exponent is $`N^{-1/8}/(N N^{-3/2})`$. A prefix coupling changes at most $`2N^{5/8}`$ rows except with probability $`O(N^{-1/4})`$ per block, and hence changes every truncated normalized reading by $`O(N^{-1/8})`$. Restoring the discarded records affects the mean and the actual value by at most $`N^{-1/16}`$ each on retained vertices.

Apply the grid argument to each normalized row polynomial. The expected number failing at either sign is $`O(N/r^3)`$, so the chance of more than $N/r$ exceptions is $`O(r^{-2})`$. One may absorb the preliminary $`O(N^{15/16})`$ discarded vertices by halving the Markov allowance. The concentration and coupling errors over all vertices and blocks are $`o(r^{-2})`$. Thus on the same draw all but $N/r$ of the preselected probes satisfy

```math
\min_{\ell\le r}|\Xi_y(E_\ell)|\ge N^{-1}\exp(-Ar\log r)
```

for a fixed $A$. The same proof works for exit rows. A fixed graph of pairs with $`N^2\Xi_{xy}(C)\ge c/2`$ contains $`\gg N^2`$ edges. Iteratively deleting low-degree vertices with a sufficiently small fixed linear cutoff leaves positive linear minimum degree and a positive fraction of the edges. Its restricted vertex sums satisfy the same estimates.

The independent-sampling means for all but $`N^2/r`$ edges can also be controlled by the grid argument. The normalized absolute weight per edge is bounded. The hypergeometric comparison above therefore transfers these lower bounds to the conditional means for the same edges given $s$, with an additive error $O(r/N)$ on the normalized scale. Such a mean does not force a realized reading for that edge. In contrast, an actual vertex reading of magnitude at least $`b/N`$ leaves at least $b/(2N)$ in the contributing sign even after dropping all edges of magnitude below $`b/(2N^2)`$. The per-edge bound gives $`\gg bN`$ neighbours. They may change with the block.

### Which smallness conditions are equivalent

For the displayed choice of $r$, let $`z_0=1-1/r`$ and $`D=\lfloor\log N/\log r\rfloor`$. Keep the cut and subsequence fixed, and allow a smaller fixed positive exponent in each implication. Provided $`m_C\gg N`$, the following tests are equivalent under the absolute weight and influence bounds.

1. The chance of $`|\Xi(E_1)|\le N^{-\alpha}`$ stays bounded below for some $`\alpha\gt 0`$.
2. The supremum of $`|f|`$ on the complex disk $`|z-z_0|\le r^{-2}`$ is at most a fixed negative power of $N$.
3. On one uniform sample of size $`\lfloor m_C/r\rfloor`$, all $`|\Upsilon_j|`$ with $`0\le j\le\gamma D`$ are at most $`N^{-\gamma}`$ with probability bounded below, for some $`\gamma\gt 0`$.

To check the conversion, define $`b_j`$ by summing with weights $`w_a`$ the probability of $j$ successes among $`|R_a|`$ trials minus the corresponding probability for $`|T_a|`$ trials, at rate $1/r$. Then

```math
f(z_0+t/r^2)=\sum_{j\ge0} b_j(t/r)^j,\qquad \sum_j|b_j|\le2B_0.
```

Truncation at $D$ costs at most $`2B_0/N`$ on the unit disk. The conditional variance and mean comparison turn the first test into a positive fraction of good grid points after reducing $`\alpha`$ below $`\theta`$. Since $`D=o(r^4)`$, taking equally spaced ranks among the good points gives $D+1$ nodes spaced by at least $`\eta/D`$ for some fixed $`\eta\gt 0`$. The sum of the absolute coefficients of their Lagrange basis polynomials is at most $`(4e/\eta)^D=N^{o(1)}`$. This proves the second test. Restriction to the grid and concentration give the converse.

Cauchy's estimates give small $`b_j`$ up to a sufficiently small multiple of $D$, and the geometric tail gives the reverse implication after a further exponent loss. For one sample, the difference $`\Upsilon_j-\Upsilon_{j-1}`$ with $`\Upsilon_{-1}=0`$ reads the difference of the two exact-count indicators. Its conditional mean differs from $`b_j`$ by $`O(N^{-1+o(1)})`$ for $`j\le(\log N)^2`$. For a mask of length $`t\le(\log N)^5`$ couple the samples with and without replacement, paying at most $`t(t-1)/(2m_C)+t/m_C`$ including rounding. For longer masks the probability of at most $j$ successes is bounded in either model by $`\binom tj e^{-(t-j)/(2\log N)}`$. The fixed-size variance suffices for a simultaneous comparison of all these thresholds by a union bound. Taking differences and partial sums proves the third equivalence. This argument relies on the prescribed growth of $r$ for the grid spacing step.

These equivalences are conditional reductions. Under the extra fixed positive discrepancy assumption the lower bounds already exclude the first test. Smallness at the unperturbed node alone is a different requirement. An absolute moment bound on $`|Q_a|`$ can imply a signed coefficient sum bound by the triangle inequality. The converse is unjustified since opposite weights on identical masks can cancel every coefficient.

### A threshold that can be fixed before drawing an unperturbed sample

Suppose $`f(0)\ge c\gt 0`$ and take an integer $`2\le r=o(\log N)`$. Take $`J=\lceil r\log(4B_0/c)\rceil`$ and write $`\phi(w)=(z_0-w)/(1-z_0w)`$. Then $`r(\phi(w)-z_0)=-(1+z_0)w/(1-z_0w)`$. If $`B_*=\max_{i\lt J}|b_i|`$, the coefficient of degree $j$ in $`f(\phi(w))`$ for $`1\le j\lt J`$ is bounded in absolute value by

```math
B_*\sum_{i=1}^j2^i\binom{j-1}{i-1}=2B_*\,3^{j-1}.
```

The Taylor polynomial through degree $J-1$ therefore has norm at most $`3^{J-1}B_*`$ on the unit disk. Divide the remainder by $`w^J`$ and apply the maximum principle. At $`w=z_0`$ this gives

```math
c\le3^{J-1}B_*+z_0^J(2B_0+3^{J-1}B_*),\qquad z_0^J\le c/(4B_0).
```

Thus $`B_*\ge c/(4\cdot3^J)`$. Taking the difference of two successive prefix sums of the coefficients yields a prefix of magnitude at least $`c/(8\cdot3^J)`$. Its index $`j\lt J`$ is fixed before sampling. The expectation and variance comparisons above transfer this bound, up to a fixed factor, to the corresponding $`\Upsilon_j`$ on all blocks of an unperturbed equal partition, allowing rounding. Indeed $J=O(r)$, so $`3^J=N^{o(1)}`$ and summing the variance bounds over the $r$ blocks still gives probability of failure tending to zero. The index may depend on the table and the cut. It need not be zero.

## Adversarial checks of scope

### Sign changes on actual integer rows

For $N=8$, $`B=\{11,25\}`$, $`V=\{13\}`$ and $`Y=Y'=\{41\}`$, take $`D_N=1`$, $M=5/2$, $`r_y=1`$ and $`\delta=1/32`$. Enumerating the original lifts and all eight blocker subsets gives

```math
\mathbb E_p\Xi(E)=p\left(\frac1{732875}-\frac9{18040}(1-p)\right).
```

The full value is $1/732875$, while independent inclusion at $p=1/10$ gives $-5249/117260000$. The negative term comes from $x=11,m=10$. The record requires row 13 and is vetoed by row 25. Thus sign preservation fails for the finite expression. These four odd speeds all have distance $1/2$ at time $1/2$, and the example does not meet the asymptotic hypotheses.

### Specified cuts and the longer relation

In the specified-cut example underlying L-477, two short segments of exit rows interact with a probe segment through $y=x+v$. In the version with growing coefficients let $`\ell=\lfloor\sqrt K\rfloor`$, $`c=2\ell+1`$, $`\alpha=\ell+1`$ and $`\beta=\ell`$, with $`K\to\infty`$ of subpower size. The special rows are $x=c(A+i)$, $v=c(A'+j)$ and $`y=\alpha A+\beta A'+k`$. At a fixed endpoint residue $`r_0\bmod c`$ the relevant determinant has absolute value $`c|k-\alpha i-\beta j|`$. A nonzero value gives two independent uniform phases in the free integral. In the dependent case $`cy=\alpha x+\beta v`$, and a blocker lift $`s_0\bmod c`$ can participate only if $`\alpha r_0+\beta s_0=0\bmod c`$. Since $`\gcd(\beta,c)=1`$, exactly the lift $`s_0=r_0`$ participates. Its measure is $`d\eta/(cN)`$ for scaled blocker phase $`\eta`$. Averaging over all equally frequent endpoint residues incurs no further factor of $1/c$. The primitive relation has maximum coefficient $c$, so the exclusion test must use a strict inequality below $c$.

For the free integral to represent the actual endpoint calculation, three checks matter.

* The eight frequencies built from $`1,P,\ldots,P^7`$ with $`P=N^b`$, $`b\ge60`$, have no nonzero relation of norm at most $`N^{40}`$ by successive reduction modulo $P$. After fixing the exit coordinate, the remaining Fourier modes of norm at most $`N^{30}`$ have zero average on the endpoint grid. For $`x=cx_0`$ this uses each residue class separately with $`x_0`$ lifts.
* Adding product Fejér noise with cutoff $`N^{30}`$ gives a uniform point on the free coordinates. The chance of a coordinate change above $`N^{-15}`$ is $`O(N^{-15})`$. Phase coefficients are $`O(N^4)`$, so the chance of crossing any of $O(N)$ boundaries is $`O(N^{-10})`$ under the **smoothed** uniform law. Shared centres are removed separately using the pairwise gcd bound. This comparison includes the endpoint tie rules.
* After the bounded-complexity boxes are chosen, moving at most $`N^{1/2+o(1)}`$ rows costs $`O(N^{-1/2+o(1)})`$. Each moved exit or probe affects $O(N)$ pairs of absolute weight $`O(N^{-2})`$ each. For a moved blocker, only $O(N)$ pairs have dependent phases. In the remaining pairs the joint phase cost is $`O(N^{-2})`$ before the additional $O(1/N)$ weight.

The special segments have length $`h=\lfloor N/K^2\rfloor`$. An uncorrelated special blocker costs $`O_M(N^{-2})`$ in conditional phase probability. Across the special pairs this yields a relative error $`O(c^2h/N)=O(1/K)`$ in the growing-coefficient example. The special blocker count in a random block has hypergeometric mean $(2+o(1))h/r$ and variance at most the mean. A union bound gives failure probability $`O(r^2/h)`$ across the blocks. Their resulting discrepancy has order $`1/(rcK^4)`$ in that version. The construction keeps $`G_N\ge1/16-o(1)`$ and its full discrepancy tends to zero. A specified cut without near coverage is all that this example can test.

### The example allowing every near-half cut

A separate translated construction in L-477 permits any integer $T$ with $`P=T/N\to\infty`$. Write $`R_0=\min(P,r)`$, $`J=\log R_0`$ and $`U=\lceil N\sqrt J\rceil`$. The table consists of $N-1$ rows in $`T+[1,U]`$ for even $N$. The cut has $`|Y|=N/2`$, $`C\subseteq W\setminus Y`$, $`Y'\subseteq Y`$, $`|C|,|Y'|=(1/2+o(1))N`$, and $`|B|=o(N)`$. The cut is fixed before the sample. Here are the critical checks on this different argument.

For offsets $a,b,c$ put $x=T+a$, $y=T+b$, $v=T+c$, $d=b-a$, $h=c-a$. On the parallel part of the calculation write $s/d=i/q+j'$ in lowest terms, where $s$ is the nearest integer to $`1/N+dt_a`$. The blocker condition uses $`q\mid h`$. With $k=m-xj'$ and $`\Delta=qk-xi`$, the two phases are

```math
u=1+d/x+Nd\Delta/(qx),\qquad
w=1+h/x+Nh\Delta/(qx).
```

The original $`x\nmid my`$ excludes $`\Delta=0`$. For $`g=\gcd(x,q)`$ only $`\Delta=gz`$ with $`\gcd(z,q/g)=1`$ occurs, with multiplicity exactly $`\varphi(q)/\varphi(q/g)`$ by reduction of the unit group. Counting nonzero multiples of $g$ cancels the possible factor $g$ in the upper bound on lifts. The three numerator gcds divide $`\Delta`$. On the retained large layers their reduced denominators exceed $U$, precluding shared centres in this table. These steps avoid paying an unquantified error against a vanishing signal.

The loss from trimming endpoints requires the separate three-position sum with weight $`\varphi(q)/\sqrt{|dh|}`$, in addition to estimates with denominator $`\max(|d|,|h|)`$. For $`q\ge Q_0=U/(R_0J)`$ the former has expectation $`O(N^3J/U)`$ in the uniform offset selection. Indeed with $d=qi,h=qj$ the inner sum of $`1/\sqrt{|ij|}`$ is $O(U/q)$. It must be imposed when choosing the table. Restore the discarded integral layers before exchanging $a$ and $c$. With $`\beta=d/h`$ and $`F(t)=\int_0^tP_{r_y,M}(u)\,du`$, the two oriented integrals sum to

```math
\frac{F(1)-F(|1-2\beta|)}{\beta(1-\beta)}.
```

It is positive on either side of the interval $`[0,1]`$ as well as inside it, with limit $`2P_{r_y,M}(1)\gt 0`$ at both endpoints. The probe and its radius are unchanged in the exchange. The rounding of the phase variable uses the absolute Jacobian $`qx/(N|d|)`$.

The claimed lower bound for a block is of order $`\sqrt J/r`$, under the stated small fixed margin and a sufficiently slowly growing height cutoff. Extending the cutoff to arbitrary $`D_N=o(P)`$ needs the additional weighted gcd estimates. The probabilistic conclusion is for each preselected cut. It is not simultaneous over all possible cuts in one draw. Most importantly, among the candidate translates at least half the times hit at most $`4U/N`$ rows by averaging. On those times a uniform $`(N-1)`$-subset misses every hit with probability at least $`e^{-8}`$ eventually. Taking the summed failure probability for the other selection constraints below $`e^{-8}/4`$ leaves a valid choice with $`G_N\ge e^{-8}/4`$. The example therefore leaves the question about minimal near covers open.

## Independent finite checks

The companion program `check_sampling_audit.py` uses only the Python standard library. From the directory containing the program run

```text
python -B -X utf8 check_sampling_audit.py
```

Use Python 3.10 or later with assertions enabled. The program takes no data files. It constructs open time cells by sorting exact integer boundary events with a shared denominator. Tied changes are applied together. Rational endpoint records use a separate enumeration, so endpoint equalities there have their specified ownership.

* **Raw times.** Take all four-element subsets of $`\{1,\ldots,9\}`$ at $N=5,6,9$ and the tables $(3,17,23,29,43)$, $(6,12,18,30,36)$ and $(7,13,19,23,31)$ at $N=11$. At each cutoff $`1,2,4,N`$ use every nonempty batch and $z=0,1/3,1$ for the derivative inequality. For each probe use all subsets of the rows above the cutoff under two heterogeneous product laws. The second law permits deterministic selections.
* **Interpolation.** For $r=2,5,11$ use nine evenly spaced points from $1-1/(4r)$ to $1-1/(8r)$. Check all subgrids of sizes one through five on three polynomials, including $`(1-z)^{16}`$. Both the coefficient bound and the remainder inequality are tested.
* **Endpoints.** At $N=8$, $`D_N=1`$, $M=5/2$, $`r_y=1`$ and $`\delta=1/32`$, take all four-element subsets of $`\{7,9,11,13,15,17,19,21,23,25,31,41\}`$, partitioned in increasing order into $`B,V,Y`$ of sizes $2,1,1$. Add the sign reversal example and all seven-element subsets of $`\{7,8,11,13,16,17,19,23,29\}`$ with sizes $3,2,2$. Set $`Y'=Y`$. Enumerate every sample size, every subset and every count threshold from zero through the population size. Compare exact means with the hypergeometric formulas, and variances with the bound from the selected hit certificates. Check the independent-sampling formula at rates $1/3$ and $1/10$.

The run passed on 381 raw tables with 15,285 time cells. There were 69,156 derivative comparisons, 6,123 pair covariance checks, 33,576 pointwise differences, 12,216 joint mean and variance checks, and 3,429 interpolation bounds. On 532 endpoint tables there were 9,232 fixed-size mean and variance checks. Of the 4,362 records with a nonempty $Q$, 326 also had a nonempty $R$ and 327 had multiple rows in $Q$. The enumeration encountered 279 boundary ties for the $R$ test. These counts check finite identities and inequalities. They supply no estimate for how large $N$ must be in the sampling theorems.

## Review of the release text

I compared the version headed *Sparse Sampling of Minimal Near Covers in the Lonely Runner Problem* with the derivations above. Lemma 2.1 selects the batches before any draw. Equation (2.4) uses the linear correction with the correct sign. Lemmas 3.1 and 3.2 pass the common interior lower bound to the interpolation cutoff. Lemma 4.1 treats two times in the same realized sample. Section 5 bounds the list for arbitrary heights, then introduces the height restriction for the counting corollary. The enumeration statement is Remark 5.2. The abstract distinguishes vanishing avoidance measure from a pointwise assertion. Section 6 counts exponentially many admissible markings already at one permitted size. Its proposed estimate (6.1) is an open sufficient condition.

**Verdict.** I found no remaining gap in this edition of Theorems 1.1 and 1.2 or Corollary 5.3. The comparison with endpoint sampling covers the specified masks, moment input, influence estimates, conditional variance, perturbation and row statements. The extraction of the endpoint premises from a general residual table is a separate proof. The checks on boundary constructions above concern the indicated arithmetic and quantifiers. They do not extend the two sampling theorems to arbitrary cuts, nor do they certify every auxiliary construction in the surrounding series.

The following identifiers are the first 16 hexadecimal digits of SHA-256 over the compared source bytes, before typesetting or combining documents.

| Source | Identifier |
| --- | --- |
| Sampling abstract | `b37c6f8ee7fc4fcd` |
| Sampling sections 1–3 | `5313f036ab9d0c0e` |
| Sampling sections 4–6 | `cbc84eed0ace48bc` |
| Earlier direct selection proof | `72f72b0e74d416d7` |
| Earlier common marking proof | `155194cce2316bb3` |
| Earlier far-row argument | `db7e780c1c99b1a4` |
| Common-point correction (Q) | `158c9c41a676b808` |
| Rowwise extension, §8 | `1dfef3b6221442df` |
| Conditional edge estimates | `bcf3f5c4efd39e4e` |
| Endpoint masks and weights | `f391170ad5676982` |
| Endpoint sampling grid | `a7b90032e1594a4a` |
| Independent finite checks | `a03c7829f07285ec` |
