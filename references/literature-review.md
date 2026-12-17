# The Lonely Runner problem in the literature

**Edition of 17 December 2026 UTC** · [Main paper](../papers/main-paper.pdf) · [Theorem index](../THEOREM_INDEX.md)

[Universal bounds](#explicit-universal-bounds-and-their-status) · [Reduced ratios](#reduced-ratios-and-the-polynomial-height-question) · [Finite counts and Fourier bounds](#fixed-runner-counts-conditional-height-and-fourier-relations) · [Common time](#common-time-fourier-coefficients-and-sampling) · [Progressions and powers](#bounded-speeds-additive-structure-and-perfect-powers) · [Local spectra](#tight-configurations-and-local-spectra)

## What the comparisons establish

The main paper asks what must happen **inside the original set of speeds** when the proportion of strictly good times is small. Its exponent $2.856$ bounds the reduced ratios of many pairs. A stronger numerical lower bound on the best separation can leave this question open. Conversely, many small ratios can coexist with equality in the conjecture.

For the classical reductions and the connections to Diophantine approximation, view obstruction and zonotopes, see [Perarnau and Serra's November 2025 survey](https://doi.org/10.1016/j.cosrev.2025.100798), in particular [§§2–3 of v3, pp. 4–13](https://arxiv.org/pdf/2409.20160v3#page=4). This review concentrates on quantitative comparisons and on subsequent work. It covers selected journal articles, preprints, public deposits and proof repositories available at the edition date. It is a bounded search, and dates identify public versions without settling priority.

We checked statements, assumptions and selected proof steps. Author reports of computation and declarations in Lean source files are identified separately. We did not rebuild the external proof libraries or rerun the external numerical certificates. For the status of the present paper's arguments see [Verification status](../VERIFICATION_STATUS.md).

Let $V$ consist of $n$ distinct positive integer speeds measured relative to a stationary observer. All runners start together. No common-divisor restriction is imposed. Use normalized length on the circle and put

$$
M(V)=\max_t\min_{v\in V}\lVert vt\rVert,\qquad
G(V,r)=\mu\{t:\min_{v\in V}\lVert vt\rVert>r\},\qquad
L(u,v)=\frac{\max(u,v)}{\gcd(u,v)}.
$$

Here $\lVert x\rVert$ denotes distance to the nearest integer. Write $g_V(b)=G(V,b/n)$ and $G_N(V)=G(V,1/N)$ for an auxiliary integer $N\ge n$. A simultaneous integer dilation preserves these quantities. The exact conjecture takes $N=n+1$ and accepts $M(V)=1/N$. Continuity gives $G_N(V)=0$ precisely when $M(V)\le1/N$. For example, $V=\{1,\ldots,n\}$ has $G_{n+1}=0$ and a valid time $1/(n+1)$. The upper bound in that example follows by putting $0,t,\ldots,nt$ on the circle and taking a shortest cyclic gap.

In comparisons involving nonzero real speeds, $M$ denotes a supremum over real times and a time proportion means limiting density on long intervals when it exists. For integer speeds, periodicity and continuity give the circle convention above.

A useful comparison for $b'\ge b\ge0$ is

$$
g_V(b)\ge g_V(b')\ge g_V(b)-2(b'-b).
$$

Each speed adds at most $2(b'-b)/n$ to the covered length. In particular a uniform positive measure at $b$ also yields one at some larger coefficient. A strict inequality for $M(V)$ alone guarantees a positive measure for each individual finite set. It supplies no specified lower bound independent of $n$ by continuity alone.

## Where the contributions differ

| Question | Earlier or parallel result | Contribution examined here | Limitation |
|---|---|---|---|
| Improvement over $1/(2n)$ | Hu and Jing give an absolute proportional gain and positive measure. Uyar gives explicit values. Several December manuscripts claim larger constants. | The earlier studies G1–G3 couple an inner and outer point using the same random variable, then use divisibility of the same interval label and finite estimates. | Lu and the Lonely Runner project (manthedan) report bounds implying several of these numbers on integer sets. |
| Many small reduced ratios | Green and Walker bound the size of sets already having many large gcds. Hu and Jing start with many ratios of height $O(n)$ in one branch of their proof. | The main paper starts from small $G_N$ and seeks at least $cN^2$ ordered distinct pairs with $L<N^{2.856}$ in the original set. | It gives neither a linear cutoff nor the same conclusion inside every designated half. |
| A large subset of bounded height | A majority theorem of Alvarez concerns exact weak covers with a bound on the logarithm of the subset height. | The project extracts a subset of polynomial height, measured after dividing by its own gcd, while retaining asymptotically small $G_N$. | The percentage of rows retained is distinct from the fraction of good times and from the exponent for pairs. |
| Short relations and Fourier tests | Tao uses threefold Bohr intersections. Beck and Everett force a short relation. Yi and coauthors study short odd relations. | The project also tracks full rational sections, actual common hit times and capacity bounds for completions of fixed pairs. | For large coefficients a relation among speeds alone need not persist upon rounding at a hit time. |
| Restricted families | Published and preliminary results range from fixed runner counts to bounded speeds, arithmetic progressions and powers. | The 31-speed result allows four unbounded odd speeds. The square and progression theorems use separate arithmetic hypotheses. | The 31-speed test is restricted. General square inputs of unbounded height remain open here. |
| Local spectra | Goddyn and Wong give tight constructions. Silver supplies an exact value for one acceleration. | Study L6 bounds the nonstandard parameters and gives a law for the set of all attainable pairs as the runner count varies. | The result assumes proximity to a dilated initial progression. |

## From the union bound to a fixed gain

**Pairwise correlations.** For positive integers $u,v$, put $a=u/\gcd(u,v)$, $b=v/\gcd(u,v)$. With $0<r<1/4$, [Perarnau and Serra, 18 March 2016, equation (7) and Proposition 8, pp. 6 and 8](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i1p50/pdf#page=8) give the exact measure of the joint hit,

$$
4r^2+\frac{2f(\{ar\},\{br\})}{ab},\qquad
f(x,y)=\min(x,y)+\max(x+y-1,0)-2xy ,
$$

where braces mean fractional parts. Their [Lemma 13, p. 14](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i1p50/pdf#page=14) uses Hunter's inequality to add the overlaps along a spanning tree to the lower bound for avoidance. Thus both an exact pair calculation and a graph for combining it have precedents.

**Tao.** In [the journal article, published 31 December 2018](https://cdm.ucalgary.ca/article/view/62728), [Theorem 1.3, p. 5](https://cdm.ucalgary.ca/article/download/62728/46825#page=5), the additive improvement for sufficiently large $n$ is at least $c\log n/(n^2(\log\log n)^2)$. The argument uses rank-two and rank-three Bohr intersections, Fourier analysis, arithmetic progressions and a sieve. [Theorem 1.4, p. 6](https://cdm.ucalgary.ca/article/download/62728/46825#page=6) reduces checking through a fixed count to checking bounded velocities through that count, with cutoff $n^{C_0n^2}$. These are [Theorems 1.2 and 1.3 in arXiv v4, 2 November 2017](https://arxiv.org/pdf/1701.02048v4#page=5). The second result concerns the existence of bounded tests. It puts no such height restriction on each original near-covering input.

**Riesz products.** [Bedert, v1, 20 November 2025, Theorem 1.3, p. 3](https://arxiv.org/pdf/2511.16636v1#page=3) gives the additive term $n^{-5/3-o(1)}$. [Bedert and Hu, 5 August 2026 snapshot, Theorem 1.2, p. 3](https://github.com/hxypqr/phase_riesz_products_lonely_runner/blob/d53fa46aedf01779481fc5f17726bb0ab6770ac4/phase_riesz_products_lonely_runner.pdf) give $n^{-13/8-o(1)}$ by randomizing phases in one part of the argument. Both additive terms are $o(1/n)$.

**Green and Walker.** The [journal article, online 8 April 2021](https://doi.org/10.1017/S0963548321000092), appeared in *Combinatorics, Probability and Computing* 30, 922–929. In [v2, 16 December 2020, Theorem 1.1, p. 1](https://arxiv.org/pdf/2012.02078v2#page=1), take integer sets $A\subset[X,2X]$, $B\subset[Y,2Y]$ and $1\le D\le\min(X,Y)$. If at least a fraction $\delta>0$ of $A\times B$ has gcd at least $D$, then for $0<\varepsilon<1$,

$$
\lvert A\rvert\lvert B\rvert\ll_\varepsilon \delta^{-2-\varepsilon}XY/D^2.
$$

The source states a more precise small-prime factor. The high-density hypothesis is an input. For example, if both sets lie in $[X,2X]$, the condition $L\le T$ implies $\gcd\ge X/T$. For $1\le T\le X$, applying the theorem with $D=X/T$ gives an upper bound proportional to $T^2$ at fixed density. It does not force such pairs in the absence of a density hypothesis.

**Hu and Jing.** [The preprint, v1 of 16 October 2026, Theorem 1.1, p. 3](https://arxiv.org/pdf/2610.23790v1#page=3) gives $M(V)>(1+c)/(2n)$ for every $n\ge2$, with absolute $c>0$. [Section 8, pp. 23–24](https://arxiv.org/pdf/2610.23790v1#page=23) obtains $g_V(1/2)\ge\kappa_0$ and $g_V((1+\kappa_0/2)/2)\ge\kappa_0/2$, with $\kappa_0=\min\{\kappa(64,1/64),5/96\}>0$. The displayed choice here uses the weak inequality obtained in the proof.

- At a common rational center the intervals nest. Retaining the largest leaves the union unchanged. [Lemma 3.1, p. 8](https://arxiv.org/pdf/2610.23790v1#page=8) accounts for this discarded length. [Theorem 7.2, pp. 21–23](https://arxiv.org/pdf/2610.23790v1#page=21) forces positive discarded length at $1/(2n)$ if at least $\varepsilon n^2$ **unordered** distinct pairs have $L\le Cn$ for fixed $C\ge1$ and $\varepsilon>0$. The proof selects populated dyadic intervals and a rational box.
- For few such pairs the distinct-center intersections can be compared at two radii by [Lemma 4.3 and Proposition 4.4, pp. 12–13](https://arxiv.org/pdf/2610.23790v1#page=12). At most $n^2/64$ unordered pairs with $L\le64n$ suffice for the calculation from (8.1) through p. 24, which gives $g_V(1/2)\ge5/96$. In this calculation the corresponding ordered count is at most $n^2/32$. The dense branch has a different constant.

This distinction matters at the conjectured radius. At $1/(2n)$ the expected hit count is one, so the integral of the excess hit count above one equals the uncovered measure. At $1/N$ it is $2n/N-1+G_N(V)$. For $N=n+1$ the latter can approach one even when $G_N(V)=0$. A positive lower bound on overlap at the smaller radius therefore does not contradict near coverage at the larger radius.

## Explicit universal bounds and their status

Here $n\ge2$ unless the row gives a larger starting value. All statements specialize to the common-start integer setting. The rightmost column records the evidence checked for the comparison.

| Source and version | Statement in the notation above | Evidence and scope |
|---|---|---|
| [Ali Uyar, 5 December 2026, Theorem 1.1(1)–(2), p. 2](https://aliuyar.dev/papers/math/lonely-runner-universal-gap.pdf?v=8b35c349#page=2) | $g_V(1/2)>2^{-117}$ and $M(V)>(1+1/(2^{117}-1))/(2n)$ | [Archived manuscript](https://doi.org/10.5281/zenodo.24852175) and [Lean declarations](https://github.com/aliuyar1234/verified-math-bounds/blob/85971c2db244a4109f904b40114bf547c58917c4/161-lonely-runner-gap/lean/LonelyRunner/Universal.lean#L9-L23), with verification reported by the author. |
| [Jiaxuan Ren, 14 December 2026, v1.1](https://doi.org/10.5281/zenodo.25183000) | G1 gives $g_V(.504)>10^{-18}$. G2 gives $g_V(.5025)>10^{-12}$. G3 gives $g_V(.508)>10^{-18}$ for $n\ge\exp(\exp(1000))$. | Theorem 1.1 of [G1, PDF p. 27](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=27), [G2, p. 50](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=50) and [G3, p. 74](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=74). These studies share methods and use finite checks. |
| [ZeHua Lu, 14 December 2026, Theorems A and B, p. 1](https://zenodo.org/records/25190405/files/lonely.pdf#page=1) | $g_V(.51505)>1/250000$ for integer inputs. For sufficiently large $n$, $g_V(.5265)\ge\eta$ for an unspecified absolute $\eta>0$. | [Deposit](https://doi.org/10.5281/zenodo.25190405) with numerical materials. Theorems A and B also cover lists of nonzero real speeds by long-time density. Theorem B uses $\ge$ for general real lists. |
| [Lonely Runner project, 16 December 2026, two-percent paper](https://github.com/manthedan/lonely-runner/blob/a5162535421a45b27bae79c3f2274b5030dc93ab/DoubleGap.lean#L96-L117) | $g_V(.51)>10^{-6}$ | The Lean declaration assumes only that the finite set contains at least two elements, all positive. |
| [Same project, 16 December 2026, 5.5 percent preprint, §1](https://github.com/manthedan/lonely-runner/blob/a5162535421a45b27bae79c3f2274b5030dc93ab/gain55-preprint/gain55.md#L1-L23) | Proposed $g_V(.5275)>10^{-14}$ | The [Lean supplement](https://github.com/manthedan/lonely-runner/blob/a5162535421a45b27bae79c3f2274b5030dc93ab/gain55-preprint/lean/Gain55.lean#L19-L57) covers the stated small cases $2\le n\le8$ and necessary conditions for the remaining cases. The [referee guide](https://github.com/manthedan/lonely-runner/blob/a5162535421a45b27bae79c3f2274b5030dc93ab/gain55-preprint/docs/referee-guide.md) details the computational parts. |
| [David H. Silver, 16 December 2026, Theorem 4.1(1)–(3), pp. 13–14](https://zenodo.org/records/25305947/files/lonely-runner-subproblems-barriers-sota.pdf#page=13) | Reports $M(V)>.505/n$ and $>.514/n$ for all $n\ge2$, $M(V)>.53605/n$ for $n\ge10^{10^{38}}$, and $g_V(.561)\ge\varepsilon>0$ for sufficiently large $n$. | [Summary manuscript and archive](https://doi.org/10.5281/zenodo.25305947). The scope of the Lean proof for the first bound and the available numerical evidence are discussed below. |

### Which December results would subsume which claims?

1. **The same population and the same quantity.** The earlier [project record L-103](../THEOREM_INDEX.md) gives $g_V(.5045)>10^{-18}$ for $n\ge\exp(\exp(100))$. L-201 uses the same onset and measure with $.505$. Both are distinct from the G1 bound at $.504$ for $n\ge2$. [Lu, Proposition 9.1 and Table 1, pp. 20–21](https://zenodo.org/records/25190405/files/lonely.pdf#page=20) reports $g_V(.505)>.0036$ and $g_V(.510)>.0016$ for all integer sets with $n\ge2$. If accepted, the first row quoted here implies the L-103 and L-201 claims by monotonicity, as well as the later project measure $>.0014$ at $.5000005/n$ for $n\ge\exp(\exp(100))$. The second row implies the G3 numerical bound, including its measure, for every $n\ge2$. [Lu, p. 2](https://zenodo.org/records/25190405/files/lonely.pdf#page=2) also notes that Theorem B implies $M(V)>.515052/n$ for integer speeds by spending the measure margin at $.51505$. The [two-percent Lean declaration](https://github.com/manthedan/lonely-runner/blob/a5162535421a45b27bae79c3f2274b5030dc93ab/DoubleGap.lean#L96-L117) would cover G1–G3, L-103 and L-201 as well. Its stated $10^{-6}$ alone does not give the last $.0014$ measure.
2. **Distance and time need separate comparisons.** The $.5275$ proposal has a larger radius and wider population than Lu's asymptotic $.5265$ result on integer inputs. Lu's asymptotic time constant is unspecified. At $.51505$ Lu explicitly gives a much larger time guarantee than the $10^{-14}$ inherited by shrinking the radius in the $.5275$ proposal. Extending the input class to nonzero real lists is a further distinction. The [5.5 percent paper's provenance note](https://github.com/manthedan/lonely-runner/blob/a5162535421a45b27bae79c3f2274b5030dc93ab/gain55-preprint/docs/provenance.md#L7-L13) cites Ren's G1 and G3. The citation documents shared methods and supplies no independent check of either paper.
3. **Silver's stated inequalities.** Write $\delta=2b-1$. [Theorem 4.1(1)–(2)](https://zenodo.org/records/25305947/files/lonely-runner-subproblems-barriers-sota.pdf#page=13) reports $\delta+(12/5)g_V(b)>.01$ on $0\le\delta\le.01$ and $\delta+4g_V(b)>.028$ on $0\le\delta\le.028$. The latter would give $g_V(.5045)>.00475$ and $g_V(.508)>.003$. At the right endpoint $\delta=.028$ this inequality gives strict positivity without a uniform numerical margin. Part (3) separately reports the larger effective distance threshold and an asymptotic uniform time bound at $.561$.
4. **What was available to check.** In Silver's [updated public source](https://github.com/silverdavi/lonely-runner/blob/b7f5c56b8af8f770bfd5b95efe09b29de7c6f13a/lean_sota/AtlasPublic/UniformClearance/TwoSpeeds.lean#L306-L328), the implication covering all $n\ge2$ retains a hypothesis named `hout` for $n\ge3$. Each putative violation must supply the [specified analytic and arithmetic estimates](https://github.com/silverdavi/lonely-runner/blob/b7f5c56b8af8f770bfd5b95efe09b29de7c6f13a/lean_sota/AtlasPublic/UniformClearance/AssemblyLemmas.lean#L32-L94). We found the conditional assembly and rational comparisons, but did not locate the nine common-start verification suites for part (2) in the [v2.0.0 source and Lean archive](https://zenodo.org/records/25305947/files/lonely-runner-sota-v2.0.0-source-and-lean4.tar.gz). The [published replay instructions](https://github.com/silverdavi/lonely-runner/blob/b7f5c56b8af8f770bfd5b95efe09b29de7c6f13a/README.md) include a different set of checks for *shifted* starts. The later [repository manuscript, §1.3, pp. 5–7](https://github.com/silverdavi/lonely-runner/blob/b7f5c56b8af8f770bfd5b95efe09b29de7c6f13a/paper/lonely-runner-subproblems-barriers-sota.pdf) distinguishes full verification from verification of the logical core. Page references elsewhere in this review use the 34-page Zenodo version. The four numerical levels are recorded here as claims. Part (4) attributes an auxiliary conjecture designated Y to Hu and Jing. We could not identify that statement in [the cited v1](https://arxiv.org/pdf/2610.23790v1). No inference about their Theorem 1.1 follows from the reported refutation.

The arithmetic differences between the methods are visible even at one endpoint. For a closed hit interval with right endpoint $z$ and half-length $a$, [Ren G1, §2](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/papers/paired-gap.tex#L212-L224) couples $z-2aU$ and $z+aU/(2-U)$ with one uniform $U\in(0,1)$. It counts loss at the outer point or from an interval extending farther right at the inner point. The later divisibility estimates condition on the center label. Comparing only the marginal distributions would discard the ordering this test uses.

Lu's [Lemma 3.1 and §§3.3–3.4, pp. 6–9](https://zenodo.org/records/25190405/files/lonely.pdf#page=6) use translation by residues modulo $Q$. Put $r=b/n$, $e=2b-1$, $g=G(V,r)$ and $a=2r\#\{v\in V:Q\nmid v\}$. If $g_Q$ uses just the multiples of $Q$ at the same radius, then $4g_Q\le6a^2+a+49g$ while $g_Q\ge a-e$. Hence this particular exclusion of an interval of possible $a$ requires $3a-6a^2>4e+49g$. The left side is at most $3/8$. As [Lu explains on pp. 26–27](https://zenodo.org/records/25190405/files/lonely.pdf#page=26), this requires $e<3/32$. At $r=1/(n+1)$ one has $e=(n-1)/(n+1)$. The obstruction concerns this step, leaving other uses of translation open.

For comparison, the [two-percent Lean proof](https://github.com/manthedan/lonely-runner/blob/a5162535421a45b27bae79c3f2274b5030dc93ab/DoubleGap.lean#L96-L117) reaches $51/(100n)$ by induction over 20,000 increments of $10^{-6}$ in $2nr$. The [5.5 percent proposal, §1](https://github.com/manthedan/lonely-runner/blob/a5162535421a45b27bae79c3f2274b5030dc93ab/gain55-preprint/gain55.md#L23-L33) combines pairs of points across interval endpoints with translations by fractions of prime-power denominator. It separates low and high speeds after division by a common factor of most of the set. For the high speeds an Euler product constrains how many distinct integers can meet the required divisibility estimates. Its symbol $N=200n/211$ is a real scale, distinct from the integer threshold denominator in this review.

## Reduced ratios and the polynomial-height question

### Which graph carries the arithmetic information?

[Koukoulopoulos and Maynard, v3, 2 May 2020, Definitions 6.1, 6.5 and 6.6, pp. 15–17](https://arxiv.org/pdf/1907.04593v3#page=15) equip a weighted bipartite graph with multiplicative data and define restrictions to exact prime valuations. Their [journal paper](https://annals.math.princeton.edu/2020/192-1/p05) concerns the Duffin–Schaeffer conjecture. A graph whose edges encode a large gcd, together with prime-by-prime restrictions on both endpoints, is therefore an established tool.

[Green and Walker, Lemma 2.1 and Proposition 3.1, pp. 3–5](https://arxiv.org/pdf/2012.02078v2#page=3) partition the two vertex sets by the valuation at a prime $p$. In their minimal-counterexample argument, outside a small exceptional set of edges the two valuations are at total distance at most one from a common level $k_p$. The size of the exceptional set is summable over the relevant primes. The minimality assumption matters for this statement about individual primes.

[Hu and Jing, Lemma 6.1, Theorem 6.2 and Proposition 7.1, pp. 17–21](https://arxiv.org/pdf/2610.23790v1#page=17) reuse the concentration lemma and penalize loss of vertices. For a graph on integer sets $X\subset[A,2A]$, $Y\subset[B,2B]$ with gcd threshold $D$, edge density $\rho$ and retained fraction $z=|X||Y|/(|X_0||Y_0|)$ of the original Cartesian product, the maximized expression is

$$
\rho^{5/2}|X||Y|\frac{D^2}{AB}\,z^{1/20}\,1000^{-r}.
$$

Here $r$ counts the small primes still present. With the normalized starting value bounded below, a positive fraction of $Y_0$ lies in a set of the form $\{\xi a/b:1\le a\le A',\,1\le b\le B'\}$ with area $A'B'$ bounded by a constant times the number of retained elements. The rational scale $\xi$ is common. The denominators $b$ may vary. A bound on this area is different from a bound on the maximum after division by a single integer gcd.

The [main paper](../papers/main-paper.pdf) has an additional step beyond a graph of pairs. Its argument on polynomially bounded representatives weights **ordered triples** of actual speeds. The three hit centers must be distinct, and the same primitive relation must annihilate both the speeds and their nearest integers at that time. For any two fixed positions and speeds in them, the sum over completions is at most $N^{o(1)}$ pointwise in time. The subsequent choice of four or five rows with many common columns uses the original labels. It does not require all edges in the array to occur at one time. These requirements explain why valuation concentration alone does not supply the exponent in the main paper.

### Two meanings of sparsity

Let $C_{64}$ denote the number of **unordered** pairs of distinct speeds with $L\le64n$. The following comparisons assume $C_{64}\le n^2/64$ and $n\ge2$.

| Source | Baseline $g_V(.5)$ | Larger radius |
|---|---|---|
| [Hu–Jing, §8, pp. 23–24](https://arxiv.org/pdf/2610.23790v1#page=23) | $\ge5/96$ | For example the elementary transfer above gives $g_V(.508)\ge5/96-.016$. |
| [Su MingKai, v3, 11 December 2026, Corollary 2.2 and Theorem 2.3, pp. 3–4](https://aixiv.online/pdf/2612.03227#page=3) | $>397189/7219200$ | $g_V(.57)>3279/120320000$ |
| [Uyar, Theorem 1.1(3)–(4), p. 2, including the intermediate estimates](https://aliuyar.dev/papers/math/lonely-runner-universal-gap.pdf?v=8b35c349#page=2) | $>.066830$ | $g_V(.59509)>.000633$ |
| [Project record L-30](../THEOREM_INDEX.md) | $>1/14$ | $g_V(.615)>1/650$ and $g_V(.619)>1/20000$ |

The [Su source](https://github.com/androidpoeple-agent-bot/lrc-chowla-lean4/blob/50f8e49e444c81ca91991870de29d598df932f20/LrcMathlib/SparsePairTheorem.lean) takes the spillover estimates as hypotheses for the algebraic deduction. The [Uyar source](https://github.com/aliuyar1234/verified-math-bounds/blob/85971c2db244a4109f904b40114bf547c58917c4/161-lonely-runner-gap/lean/LonelyRunner/Sparse.lean#L50-L89) expresses the statements on finite speed sets. L-30 is a historical project calculation. The four rows use the same pair threshold. None supplies the indicated stronger measure bounds for an arbitrary dense set.

The [earlier project study D, Theorem 1.1 and Corollary 1.2, PDF p. 91](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=91) uses a different asymptotic hypothesis. For **every** fixed $C>0$ there are $o(N^2)$ ordered distinct pairs with $L\le CN$. Under this condition and $G_N\to0$, it gives $\liminf n/N>.75847$. In its finite consequence there exist constants $C,\eta,\varepsilon>0$ such that at most $\eta n^2$ ordered pairs with $L\le Cn$ imply $g_V(.75847)\ge\varepsilon$ for all sufficiently large $n$. One cannot prescribe $C=64$ and $\eta=1/32$ in this consequence.

### Why 50.45 percent is a different statement

The historical figure **50.45%** counts actual speeds in a subset. It does not count good times. For a nonempty subset $W$ write $U(W)=\max W/\gcd W$. The earlier extraction in records L-97 and L-103 takes $b=1$. For fixed $0<\xi<.4955$ and all sufficiently large $n$, if $G(V,1/n)$ is small enough there exists $W\subseteq V$ with

$$
\lvert W\rvert\ge .5045n,\qquad U(W)\le n^{C},\qquad G(W,1/n)\le\xi .
$$

Here $C$ and the allowable size of $G(V,1/n)$ may depend on $\xi$. In particular the premise holds when $M(V)\le1/(n+1)$. The improved extraction in [record L-310](../THEOREM_INDEX.md) chooses one absolute $C$ for all sequences with $n\le N$, $N\to\infty$ and $G_N(V)\to0$. It keeps $G_N(W)\to0$ at the original radius with $U(W)\le n^C$. Together with G3 this gives $\lvert W\rvert>.508N$ eventually.

The arithmetic behind the last conversion is short. Put $m=\lvert W\rvert$. The union bound gives $m\ge(1-G_N(W))N/2$, so $m\to\infty$. If all sufficiently large sets of size $m$ have $g_W(b)\ge\eta>0$, then $m\le bN$ would imply $G_N(W)\ge g_W(b)\ge\eta$. Thus $m>bN$ eventually. One can even increase $b$ by any fixed amount below $\eta/2$. In particular the asymptotic claims of Lu or Silver, if established, would raise the corresponding lower bound on $m/N$ to more than $.5265$ or $.561$ **after** the extraction. A good-time estimate by itself does not supply $W$ or its height control.

There is also a finite analogue in [Silver, Theorem 4.1(2), p. 14](https://zenodo.org/records/25305947/files/lonely-runner-subproblems-barriers-sota.pdf#page=14). For $N=n+1$ it reports that $W\subseteq V$ with $y=G_N(W)\le.007$ has $|W|>(.514-2y)N$. This again counts the elements of a subset already assumed to have small uncovered measure. Existence of a suitable subset of bounded height is a separate assertion.

For comparison, [Alejandro Alvarez, 14 December 2026, majority declaration](https://github.com/Gusanidas/lonely-runner-height/blob/4bf7543f8bb6fbc1e3ba71df6512392e4fd93e93/Solution.lean#L60-L63) takes $n=N-1$, sufficiently large $N$, and the exact weak-cover assumption $M(V)\le1/N$. It states that some subset $S$ has more than $(1/2+2^{-119})N$ speeds and $\log U(S)\le\sqrt N$, without smaller cases. The onset is explicit. This theorem imposes no condition on the resulting $G_N(S)$. The separate [descent statement](https://github.com/Gusanidas/lonely-runner-height/blob/4bf7543f8bb6fbc1e3ba71df6512392e4fd93e93/Solution.lean#L65-L71) starts from a strict failure and permits a change of count and the addition of new speeds.

### What changes at exponent 2.856

For $b>0$ let $P_b(X)$ count ordered pairs of distinct speeds in $X$ with $L<N^b$. The whole-set claim of the [main paper](../papers/main-paper.pdf) is

$$
\exists c>0,\ N_0\quad\forall N\ge N_0,\quad
1\le n\le N,\quad G_N(V)<c
\quad\Longrightarrow\quad
P_{2.856}(V)\ge cN^2.
$$

There is no assumption on the maximum original speed or common divisor. The separate variants for a structured complement or a specifically extracted remainder have their own hypotheses. The [open problem H](../OPEN_PROBLEMS.md) instead asks for a fixed $K$ and a positive fraction of pairs with $L\le KN$ in **every** $X\subseteq V$ with $\lvert X\rvert=\lceil N/2\rceil$ under a uniform smallness assumption on $G_N(V)$.

- Polynomial subset height gives $L(u,v)\le U(W)$ on $W^2$. An unspecified exponent $C$ gives no comparison with $2.856$. A bound for many pairs also need not yield a single divisor putting all those speeds in a common window of the same height.
- In Hu and Jing's dense branch the pair cutoff is already linear at the outset. In their sparse branch the lower bound applies at a smaller radius. The new question reverses the direction of the inference and changes the radius. If $n=N-1$, even a uniform estimate at $.561/n$ is eventually at a smaller radius than $1/N$.
- [Beck and Everett, v3, 24 November 2026, Theorem 1(a), p. 2](https://arxiv.org/pdf/2609.06259v3#page=2) obtain an integer relation of odd coefficient sum and $\ell^1$ norm at most $2n+3$ when $n\ge2$ and $M(V)\le1/(n+1)$. Its support need not be a pair. A single short relation cannot serve as a count of many two-term relations. The theorem was numbered [1.1 in v2](https://arxiv.org/pdf/2609.06259v2#page=2).

An example separates the pair and subset conclusions even when **every** pair has linear height. Take $V=\{n!/j:1\le j\le n\}$. Then $L(n!/j,n!/k)=\max(j,k)/\gcd(j,k)\le n$. If $W$ corresponds to a nonempty set $J$ of indices, then

$$
U(W)=\frac{\operatorname{lcm}_{j\in J}j}{\min J}.
$$

Thus $U(W)\le n^C$ forces every $j\in J$ to divide the same integer at most $n^{C+1}$. For fixed $C$, such an integer has at most $n^{o(1)}$ divisors. Indeed, for any $\epsilon>0$, each factor $e+1$ in the divisor count is at most $p^{\epsilon e}$ for primes $p\ge2^{1/\epsilon}$, and each smaller prime costs only a bounded factor depending on $\epsilon$. Hence no fixed positive fraction of this example fits a single polynomial-height window. This tests an inference from pair counts alone. No near-cover property has been imposed on $V$.

These comparisons identify a distinct question in the sources examined. They give no claim of uniqueness or priority for the exponent.

## Fixed runner counts, conditional height and Fourier relations

### What the finite computations cover

Here $n$ counts moving speeds and $N=n+1$ counts all runners. Each unrestricted result below concerns the closed threshold $M(V)\ge 1/N$. The proof methods range from explicit searches to formal reductions with external inputs. The table records what the authors report.

| $n$ | $N$ | Primary source and scope |
| --- | --- | --- |
| 7 | 8 | Rosenfeld, [Theorem 1, p. 2](https://arxiv.org/pdf/2509.14111v2#page=2), v2 of 16 October 2025. The prime sieve forces divisibility of a hypothetical counterexample's speed product. [The journal record](https://api.crossref.org/works/10.1090/mcom/4243) gives 10 August 2026 as the online publication date in *Mathematics of Computation*. |
| 8, 9 | 9, 10 | Trakulthongchai, [Theorem 2, p. 2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i2p46/pdf#page=2), *Electronic Journal of Combinatorics* 33(2), P2.46, 5 June 2026. Rosenfeld also gives a [nine-runner proof, §3, pp. 3–5](https://arxiv.org/pdf/2512.01912v2#page=3), v2 of 27 January 2026. |
| 10–12 | 11–13 | Sungkawichai and Trakulthongchai, [Theorem 1.3, p. 2](https://arxiv.org/pdf/2604.23906v3#page=2), v3 of 28 November 2026. Their sieves and polynomial method give the result through $n=12$. [Crossref](https://api.crossref.org/works/10.1090/mcom/4304) dates the article in *Mathematics of Computation* to 26 November 2026. |
| 13, 14 | 14, 15 | Allikvere, [Theorem 1.1, p. 1](https://arxiv.org/pdf/2609.02604v2#page=1), v2 of 24 September 2026. The flag estimate in Theorem 3.8, p. 8, reduces the prime computation. [ORBSEER](https://zenodo.org/records/24780124/files/README.md) reports an independent recomputation of the 61 and 71 primes in §5 and Table 2. The 3 December 2026 deposit assumes the analytic arguments. |
| 15, 16 | 16, 17 | Allikvere, [Theorem 1.1, p. 1](https://zenodo.org/records/23304361/files/sixteen_lonely_runners.pdf#page=1), 11 October 2026. Toner, [Theorem 6.1, p. 6](https://zenodo.org/records/23552885/files/seventeen.pdf#page=6), 22 October 2026, assumes LRC for all sets of up to 15 moving speeds. |
| Through 17 | Through 18 | Silver, [Table 2 and §5, p. 6](https://zenodo.org/records/24662550/files/lonely-runner-paper-v1.0.1.pdf#page=6), v1.0.1 of 29 November 2026. The author reports unconditional Lean proofs through $n=7$ in this version. Larger cases use external certificates and geometric inputs. |
| 18 | 19 | Silver, [Theorem 1.2, p. 3](https://zenodo.org/records/24822932/files/lonely-runner-k18-paper.pdf#page=3), 4 December 2026. [Table 3 and §6.2, pp. 23–24](https://zenodo.org/records/24822932/files/lonely-runner-k18-paper.pdf#page=23) distinguish the formal implication from the product bound, lower cases and 102 prime verifications needed to apply it. |

Silver's [16 December 2026 survey, Theorem 3.1, p. 10](https://zenodo.org/records/25305947/files/lonely-runner-subproblems-barriers-sota.pdf#page=10) reports a subsequent Lean kernel verification through $n=9$. The declarations [lrc_eight](https://github.com/silverdavi/lonely-runner/blob/b7f5c56b8af8f770bfd5b95efe09b29de7c6f13a/lean_sota/LRC89_core/LRC89/LRC8.lean#L75-L80) and [lrc_nine](https://github.com/silverdavi/lonely-runner/blob/b7f5c56b8af8f770bfd5b95efe09b29de7c6f13a/lean_sota/LRC89_core/LRC89/LRC9.lean#L88-L93) are present in the source. The [release instructions](https://github.com/silverdavi/lonely-runner/blob/b7f5c56b8af8f770bfd5b95efe09b29de7c6f13a/README.md#L86) call for 1,124 separate segment modules. We did not rebuild them. The unrestricted 19-runner claim relies on additional computation outside Lean.

### The restricted result for 31 speeds

The [project result L-325](../THEOREM_INDEX.md) concerns **32 runners**. If $V=2U\cup W$, where $U$ consists of 27 distinct integers from 1 through 62 and $W$ consists of four distinct positive odd integers, it gives $M(V)>1/32+10^{-7}$. There is no upper bound on the odd speeds, and common factors are allowed. In [Allikvere's shift argument for 15 speeds, Lemma 2.3, p. 3](https://zenodo.org/records/23304361/files/sixteen_lonely_runners.pdf#page=3), the aggregate number of excluded shifts has to be smaller than the number available. That counting rule would allow four exclusions against just two shifts here. L-325 tests the two times $x/2$ and $(x+1)/2$ together. If all even speeds clear these times, blocking both requires at least two odd speeds $w$ with $\lVert wx\rVert\le 2(1/32+10^{-7})$. Interval estimates reduce the obstruction to finite tests of the first three odd speeds. An independent implementation within the project checked the 250 positive odd speeds below 500 individually and in all $\binom{250}{3}=2{,}573{,}000$ triples, leaving the last speed free.

Silver's [Theorem 6.1(2), p. 17](https://zenodo.org/records/25305947/files/lonely-runner-subproblems-barriers-sota.pdf#page=17) concerns, among other cases, four replacements in a dilated progression of length 32. It gives $1/33$ for **32 moving speeds**. His separate result allowing seven exceptions outside the first $n$ positive integers also has a different domain. At most 15 even and four odd speeds in L-325 can lie in the first 31 integers, even after removing a common divisor, which must be odd.

### Inductive height bounds

Write $u=V/\gcd(V)$. Assuming LRC for $n-1$ speeds, [Theorem A of Malikiosis, Santos and Schymura, p. 3](https://arxiv.org/pdf/2411.06903v2#page=3) ([published 1 October 2025](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/linearly-exponential-checking-is-enough-for-the-lonely-runner-conjecture-and-some-of-its-variants/A51A991DE89B8C9C2E2FF13FBD4501DA)) implies $\sum_i u_i\le\binom{n+1}{2}^{n-1}$ for strict counterexamples. Assuming all smaller cases, [Yancheng Jason Peng, Theorem 2, p. 2](https://zenodo.org/records/24372259/files/Peng-short-relation-rank.pdf#page=2) (v2, 19 November 2026) gives $\log\lVert u\rVert_2\le(3/4)n\log n+O(n\log\log n)$ for strict counterexamples. A weak cover satisfies $M(V)\le 1/N$, including equality. It is covered by [Yi et al., Theorem 1.6, p. 6](https://arxiv.org/pdf/2610.40694v3#page=6) under LRC for $n-1,n-2$ speeds, giving $\lVert u\rVert_2<nN(n(n-1))^{n-2}/2$ for $n\ge3$. Two subexponential results at this endpoint have different strengths.

* [Ren, study B, Theorem 1.1, PDF p. 101](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=101) (v1.1, 14 December 2026) gives $\log\lVert u\rVert_2=O(n^{2/3}\log^{2/3}(2n))$ for sufficiently large $n$ if **every** set of $n-1$ distinct positive integer speeds attains at least $1/N+n^{-3}$. The proof applies this hypothesis to auxiliary sets as well as to deletions from $V$.
* [Alejandro Alvarez, weak_cover_bound](https://github.com/Gusanidas/lonely-runner-height/blob/4bf7543f8bb6fbc1e3ba71df6512392e4fd93e93/Solution.lean#L49-L63) (14 December 2026) assumes all smaller cases and gives $\log\max u=O(N^{2/3}\log^{4/3}(2N))$ with an explicit onset. The [definitions](https://github.com/Gusanidas/lonely-runner-height/blob/4bf7543f8bb6fbc1e3ba71df6512392e4fd93e93/Challenge.lean#L35-L62) and [verification record](https://github.com/Gusanidas/lonely-runner-height/blob/4bf7543f8bb6fbc1e3ba71df6512392e4fd93e93/VERIFICATION.md#L3-L12) specify the integer formulation and the author's Lean checks. The distinction in logarithmic exponents persists because the two log heights differ by at most $\tfrac12\log n$.

### Short relations and sharp Fourier ratios

[Bedert, Lemma 4.1, pp. 6–7](https://arxiv.org/pdf/2511.16636v1#page=6) (20 November 2025) uses a Riesz product for dissociated speeds. The Beck–Everett result above bounds the sum of the absolute values of the coefficients. A ternary relation imposes the further restriction that each coefficient belong to $\{-1,0,1\}$. [Yi, Gill, Kim and Bu, Theorems 1.14 and 1.17, pp. 12–13](https://arxiv.org/pdf/2610.40694v3#page=12) (v3, 3 December 2026) give an odd ternary relation when $n\ge9$ and $M(V)\le1/(n+1)$. They also give an inequality counting both signs of each relation. In the latter, $M(V)\le\delta$, $0<\delta<1/2$ and $w=\tan^2(\pi\delta)$ with $nw<1$. Dividing the coefficient $1+(2h-n)w$ by $2w$ gives $h+(\cot^2(\pi\delta)-n)/2$ at support size $h$.

The number of independent integer relations is a different statistic. Without induction, [Peng, Theorem 1](https://zenodo.org/records/24372259/files/Peng-short-relation-rank.pdf#page=2) obtains at least $n/2-O(n/\log n)$ independent relations for $n\ge4$ at Euclidean length $O(\sqrt n\log^2 n)$ when $M(V)\le1/(n+1)$, even for positive real speeds. For integer speeds, [study B, Theorem A.1, PDF p. 126](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=126) reaches $\lfloor n/2\rfloor$ with step-dependent bounds that allow length $O(n^2)$ at the last step.

For a rational subspace $S$ spanned by odd-support ternary vectors and containing no ternary vector of support one or two, set

$$
P_S(z)=\sum_{m\in S\cap\{-1,0,1\}^n}z^{|\operatorname{supp}m|},
\qquad K(S)=P'_S(-1/2)/P_S(-1/2).
$$

The sum includes zero, even supports, both orientations and every ternary vector arising from rational combinations. The denominator is positive by [study R, Lemma 2.1, PDF p. 163](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=163). Indeed, choose an integer point $v\in S^\perp$ avoiding the finitely many hyperplanes $m\cdot v=0$ for ternary $m\notin S$. In particular every $v_i\ne0$. Then $P_S(-1/2)$ is the integral of $\prod_i(1-\cos(2\pi v_it))$, positive away from finitely many points.

[Ren, study R, Theorem 1.1, PDF pp. 161–163](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=161) gives sharp maxima $C_3=28/3$, $C_4=20$ and $C_5=26$ in dimensions $3,4,5$ respectively, with one equality space each up to signed coordinate permutations and inactive coordinates. When $S$ is the span of all odd ternary relations of $V$ and $d=\dim S\in\{3,4,5\}$, Corollary 1.2 gives $\cot^2(\pi M(V))<n+C_d$. For example, the rank-five extremizer comes from $V=\{1,3,4,5,7,11\}$, yet $t=1/6$ gives minimum distance $1/6>1/7$.

| Precedent | Overlap and scope |
| --- | --- |
| Allikvere, [Lemma 3.10, p. 8](https://zenodo.org/records/23304361/files/sixteen_lonely_runners.pdf#page=8) and [Lemmas B.1–B.3, pp. 18–19](https://zenodo.org/records/23304361/files/sixteen_lonely_runners.pdf#page=18) | The full rational section of the odd span $O$, greedy bases and signed weights already occur here. With opposite vectors paired, Allikvere's signed sum satisfies $S_O(t)-t=P_O(-1/2)(K(O)/2-t)$. The rank-three row $(3,3,3)$ gives $(5t+14)/8$ between $5137/1000$ and $2569/500$. It meets the line $y=t$ at $14/3$, outside that interval. |
| jerryckim16, snapshot of 13 December 2026, [rank-four census, §§1–4](https://github.com/jerryckim16/Math-Research/blob/a79c4cd829f799ff162aeb5685860d2fbba4ee9c/notes/lonely-runner/bound-rank4.md) and [kernels, §1](https://github.com/jerryckim16/Math-Research/blob/a79c4cd829f799ff162aeb5685860d2fbba4ee9c/notes/lonely-runner/bound-rank4-exclusion.md) | At the 17-speed parameter $1/(1-\cos(\pi/9))-9$, the three listed kernels yield $K=20,17,78/5$ by substitution. The equality kernel is explicit there. In particular the six forms $x,y,x+y,x-y,2x-y,x-2y$ give $P=1+10z^3+6z^4+4z^6$. |
| Same snapshot, [rank five, §§1–4](https://github.com/jerryckim16/Math-Research/blob/a79c4cd829f799ff162aeb5685860d2fbba4ee9c/notes/lonely-runner/bound-rank5.md) and [larger supports, §§2–5](https://github.com/jerryckim16/Math-Research/blob/a79c4cd829f799ff162aeb5685860d2fbba4ee9c/notes/lonely-runner/bound-rank5-deep.md) | The six-coordinate extremizer lies within the range of the 17-speed census through nine active coordinates. The larger cases use selected determinant ranges. [Silver, Table 4, p. 25](https://zenodo.org/records/24822932/files/lonely-runner-k18-paper.pdf#page=25) also studies determinant bounds under counterexample constraints. Study R uses cancellation on repeated supports and treats the ratio at every support size without a determinant cutoff. |

[Study T, Theorem 1.1, PDF p. 174](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=174) gives a distinct strict estimate for twelve speeds. Suppose four disjoint signed three-term relations and a fifth joining three of them span the full odd ternary relation space. Then $G(V,7693/100000)\ge1841/1540960200$. The consecutive speeds 1 through 12 admit the indicated triples yet have $M(V)=1/13$, so the incidence pattern alone would not suffice.

## Common time, Fourier coefficients and sampling

### The difference between one pair and many speeds

For a hit at a speed $x$, the nonconstant Fourier frequencies are integer multiples of $x$. In a two-speed calculation $kx=\ell y$ with $k,\ell$ positive implies that the least possible $\max(k,\ell)$ is $L(x,y)$. A product over several speeds allows a relation $ky=\sum_j\ell_j x_j$ instead. For instance, for $m\ge2$ the identity $2m+1=m+(m+1)$ uses coefficients of magnitude one, yet all three pair heights grow with $m$. The identity illustrates a possible frequency match. Evaluating the coefficient of a product still requires summing contributions with signs.

[Yi Yu, 4 December 2026, Theorem 1, p. 2](https://aixiv.online/pdf/2612.02139#page=2) treats $n\ge5$ nonzero real speeds with no nonzero integer relation supported on at most three speeds and coefficients bounded in absolute value by $100n^2$. The claimed lower bound on the density of times at distance at least $1/n$ is $(n-4)/(12n^2)$. Its assumptions constrain triples as well as pairs. This lower bound tends to zero, so the estimate alone cannot exclude a sequence with $G_n\to0$.

The [residual discrepancy paper](../open-problems/residual-discrepancy.pdf) works along a hypothetical failure of H, after extracting a minimal near cover and choosing the indicated partition into speeds. It obtains signed discrepancies at exposed right endpoints and a Fourier test at frequencies $ky$ with $dN\le k\le CN$ for fixed $0<d<C$ and a speed $y$ in the test. The multiplier controls just one side of a frequency match. The argument does not identify a single other speed $x$ satisfying $L(x,y)\le CN$.

In the [sampling paper](../papers/sparse-sampling.pdf), minimality means that $G_N(W)\to0$ while deleting any fixed positive proportion of $N$ speeds leaves a uniform positive lower bound for that proportion. Let $r\to\infty$ with $r=o(\log N)$. A uniform sample of $\lfloor |W|/r\rfloor$ speeds contains, with probability tending to one, a subset $S$ from which a list of $N^{1+o(1)}$ candidate speeds can be formed, given the parameters. That list contains all but $o(N)$ members of $W$. Choosing $S$ may use $W$. Candidates arise from either small pair heights or correlation with the indicator of simultaneous avoidance by $S$. The second alternative explains why a bound on the list size gives no linear height bound.

### Splitting by a divisor

At a prime runner count $p\ge5$, [Silver, 4 December 2026, Theorem 1.3, pp. 3–4](https://zenodo.org/records/24822932/files/lonely-runner-k18-paper.pdf#page=3) reduces the closed target for $p-1$ moving speeds to pairs of sets $U,W$ with $(p+1)/2\le |U|\le p-2$, $1\le |W|\le p-1-|U|$ and no multiples of $p$ in $U$. One seeks a common time of the form $(x+j)/p$ for $U\cup pW$. The distances of the speeds in $pW$ depend only on $x$ modulo one. Silver's explicit times in the critical split require further conditions.

[Ren, v1.1, study P2, Theorem 1.1, PDF p. 140](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=140) allows any positive integer $D=D_N$ and at most $(1/2+o(1))N$ speeds in $U$. Suppose that for each fixed $L$ only $o(N)$ members $u$ have $D/\gcd(D,u)\le L$. If $E_N$ is an event determined by $Dt\bmod 1$ with $\liminf\mu(E_N)>0$, then the intersection of $E_N$ with strict avoidance by $U$ at $1/N$ has positive lower limiting measure. In particular, for primes $D\to\infty$ and $U$ consisting of nonmultiples of $D$, the denominator condition is automatic. [Yi Yu's separate v2 deposit, 12 December 2026](https://doi.org/10.5281/zenodo.25109335) concerns a large prime dividing exactly half the speeds. Its files were restricted at the time of this review. The metadata do not support a detailed comparison of its hypotheses or conclusions.

The general P2 argument also uses [Koukoulopoulos, Maynard and Yang, v2, 20 September 2024, Theorem 2, p. 3](https://arxiv.org/pdf/2404.14628v2#page=3). For a count $Z$ of reduced fractions of denominator $q\le Q$ within $\psi(q)/q$ of a uniform point modulo one, with $0\le\psi\le1/2$ and mean $M$, their bound is $\operatorname{Var}(Z)\le M+O_\epsilon(M^{1+\epsilon})$. One takes $\epsilon=1/2$ and extends $\psi$ by $1/2$ beyond $Q$ to meet the divergence convention. The extension leaves this finite count unchanged.

### Which model of time?

[Alon, Bucić and Davies, v1, 28 September 2026, Theorem 3, p. 3](https://arxiv.org/pdf/2609.36220v1#page=3) allow arbitrary phases $b_i$ and a parameter $t\in\mathbb R^k$, $1\le k<n$. With every $k$ of the $n$ vectors $a_i$ linearly independent, they obtain $\sup_t\min_i\lVert a_i\cdot t-b_i\rVert\ge k/(2n)$, attained for rational $a_i$. At $k=1$ this gives $1/(2n)$. At $k=2$ the right side becomes $1/n$, with a different space of admissible times.

[Kravitz and Leng, v1, 20 October 2025, §8.2, pp. 28–29](https://arxiv.org/pdf/2510.17744v1#page=28) identify the minimum maximum loneliness over lists of nonzero real speeds with the least width parameter for a plane covering by the same number of closed periodic stripes. The equivalence allows rotations **and dilations**. It concerns an extremal width. It does not transfer an estimate for the measure of good times on one prescribed circle.

## Bounded speeds, additive structure and perfect powers

Put $U=\max V/\gcd V$ and $[m]=\{1,\ldots,m\}$. In the height and progression comparisons $N=n+1$ includes the observer. Dividing all speeds by a common factor preserves the maximum and the time measure since multiplication on the circle is surjective and preserves Haar measure. The distinction between $2n$ and $2N$ still matters at finite sizes.

### Bounds near twice the number of speeds

| Source and location | Scope of the statement |
|---|---|
| [Tao, 2018, Proposition 1.6, p. 7](https://cdm.ucalgary.ca/article/download/62728/46825#page=7) and [v4, 2 November 2017, Proposition 1.5, p. 7](https://arxiv.org/pdf/1701.02048v4#page=7) | For every $n\ge1$, positive integer speeds at most $1.2n$ suffice for the closed target. Proposition 1.7 in the journal treats a different distance for a general fixed linear height. |
| [Bohman and F. Peng, v1, 20 September 2021, Theorem 1.3, p. 3](https://arxiv.org/pdf/2109.09860v1#page=3) and [Pomerance, v1, 13 November 2021, p. 2](https://arxiv.org/pdf/2111.07157v1#page=2) | For large $n$, the former give **strict** clearance when $n<\max V\le2n-\exp(C(\log\log n)^2)$. The latter gives the closed target through $2n-c'(\log n)^2$ as an application of the improved coprime matching estimate, Theorem 1 and Proposition 1. |
| [Bonfioli, 9 November 2026, abstract and Theorem 3](https://github.com/ElVec1o/lonely-runner-covering/blob/b85b3813600e136516040b3e61902464bf0a5ddb/paper/dense-window/main.tex#L19-L81) and [Math-Research, 28–29 November, Theorem B and §4](https://github.com/jerryckim16/Math-Research/blob/c2516ccfd28d8e5b75d9930ef02fb1d784a1531e/notes/lonely-runner/general-n-window.md#L21-L28) | Bonfioli gives $2n$ when $n\ge2$ and $2n+1$ is prime. With certificates for the composite cases the range covers $2\le n\le126$. The project notes report $1.98n$ for all $n$ using a finite exceptional list, and $2n$ through $n=128$. |
| [Silver, v1.0.1, 29 November 2026, §4.3, p. 4](https://zenodo.org/records/24662550/files/lonely-runner-paper-v1.0.1.pdf#page=4) and [4 December, Theorem 1.4, p. 4](https://zenodo.org/records/24822932/files/lonely-runner-k18-paper.pdf#page=4) | The earlier manuscript reports $1.9n$ for all $n$. The later one gives $2N$ when $2N+1$ is prime. For $N\ge3$ and a prime $2N+c$ with $1\le c\le N/3$, it gives $2N-2c+2$. Part (b) allows $3n+2$ with $2n+3$ prime and omitted. |
| [P. Wu and Q. Peng, v1.0.0, 12 December 2026, (1) and Theorem 1.1, p. 1](https://zenodo.org/records/25114713/files/main.pdf#page=1) | Distinct nonzero integers with maximum absolute value at most $(2+1/X)n$ suffice for $n\ge\lceil\exp(X^2)\rceil$, with $X=(10^{10}P)^{1000}$ and $P$ specified in (1). Both constants are explicit. |
| [Dumitru and Nacu, v1, 13 December 2026, Theorems 1.1–1.3, p. 2](https://hexagonmath.org/pdf/2612.01658v1#page=2) and [F. Peng, v1, 13 December, Theorem 1.1, p. 1](https://arxiv.org/pdf/2612.20846v1#page=1) | Both state the closed target for a fixed factor above two and sufficiently many runners. Dumitru and Nacu state $(2+\varepsilon)N$ and a rational time. Peng states $(2+\varepsilon)n$ and uses compositions of reflections. Neither theorem specifies a numerical margin. |
| [Silver, 16 December 2026, Theorem 5.1, pp. 15–16](https://zenodo.org/records/25305947/files/lonely-runner-subproblems-barriers-sota.pdf#page=15) | The manuscript reports the full $2N$ interval for $2\le N\le12735$ and also when $2N+c$ is prime for some odd $1\le c\le35$. At $N=57,58$ it cites separate exhaustive runs for $2N$ and certificates for $2N-2$. For all $n\ge2$ it gives $2n-20-(2n+1)/(25\log^2 n)$. The reported Lean result for $9n/5$ has $74\le n\le1{,}100{,}000$. |

[Ren, v1.1, 14 December 2026, study H, Theorem 1.1, pp. H-1–2, PDF pp. 13–14](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=13) gives $20000U\le40001N$ for every $N\ge2$. The factor $2.00005$ first permits an integer above $2N$ at $N=20000$. The paper separately gives $2.00050$ when $\log N\ge850$. It credits Silver for doubling signed residue classes and shifting a single obstruction, and Dumitru and Nacu for folding and counting ideas. The quantitative comparison concerns the numerical width and the starting size. The qualitative passage beyond twice the number of speeds has several precedents. The scale of the explicit margin in Wu and Peng can be compared directly since $X\ge10^{10000}$. No such numerical comparison follows from an unspecified $\varepsilon$.

The larger width $7N/3$ in Dumitru and Nacu has a separate hypothesis. Theorem 1.2 converts $G_N\to0$ with $o(N)$ speeds outside $[2N]$ to $o(N)$ replacements from $[n]$ or $2[n]$. Theorem 1.3 gives the closed target for large $N$ under at most $\alpha N$ replacements from one of those two sets **and** a maximum speed of at most $7N/3$, for a computable $\alpha>0$. The authors report Lean verification. [The Lonely Runner project, 16 December 2026, §1](https://github.com/manthedan/lonely-runner/blob/a5162535421a45b27bae79c3f2274b5030dc93ab/bounded-height/reflection/README.md#L1-L23) assumes at most $N$ speeds, $o(N)$ exceptions above $7N/3$ and $G_N\to0$. It also requires that the limiting density on a subsequence depend on the $5$-adic coordinate only through divisibility by five. On that subsequence the symmetric difference from $[N-1]$ or $2[N-1]$ is $o(N)$. The argument retains the density restriction at five.

A [17 December 2026 preprint from the same project, §1](https://github.com/manthedan/lonely-runner/blob/4c71b3c31c3bd32ce461ad78e33af3b3eb964b71/bounded-height/three-intervals/README.md#L1-L23) gives the same subsequence conclusion with another restriction. It allows the full coordinates at $2,3,5,7$, but at primes $p\ge11$ the density may depend only on which primes divide the label. The two results are complementary. Allowing unrestricted dependence at five in the second theorem does not remove its restriction at the larger primes. For $N-1$ speeds both statements use the replacement theorem to obtain eventual clearance along that subsequence.

### Arithmetic progressions and small sumsets

[Pandey, 2010, Theorems 3.1–3.3, pp. 65–67, PDF pp. 4–6](https://dml.cz/bitstream/handle/10338.dmlcz/140683/MathBohem_135-2010-1_6.pdf#page=4) treats a full arithmetic progression and certain small sumsets. Apply the progression formula after dividing its initial term and difference by their gcd. Theorem 3.2 treats $|V+V|<3n-3$ for $n\ge4$. When the containing progression has step one, it requires the start to exceed one. Theorem 3.3 treats $3n-3+b$ with $0\le b\le\varepsilon n$ for large $n$, excludes containment in a bi-arithmetic progression and requires a start of at least $2((1+\varepsilon)n-1)/(n-1)$ at step one. The target allows equality. The underlying inverse theorem, [Jin, 2007, Theorem 1.4, p. 5 of the long version](https://jinr.people.charleston.edu/research/3k-3long.pdf#page=5), confines a large $m$-element set with sumset size $3m-3+b$, $0\le b\le\varepsilon m$, to one progression of length at most $2m-1+2b$ or a bi-arithmetic progression of total length at most $m+b$. Turning either containment into a common time for the original table is a further step.

[Ren, v1.1, S1, Theorems 1.1–1.3, pp. S1-1–2, PDF pp. 183–184](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=183) tests a signed set $A$ after at most $\varepsilon n$ deletions. For all sufficiently large $n$ and some absolute $\varepsilon>0$, any one of the following suffices for the closed target on **all original speeds**.

* $|A+A|\le(3+\varepsilon)|A|$.
* One progression of at most $(2+\varepsilon)n$ terms contains $A$.
* Two progressions of common difference and total length at most $(1+\varepsilon)n$ contain $A$.

The signs may be chosen independently. The starts are unrestricted integers and lengths include holes. The two lengths count common positions twice. With $\varepsilon=\varepsilon_N\to0$, Theorem 1.2 also characterizes $G_N\to0$ by $|V\mathbin{\triangle}d[N]|=o(N)$ for some sequence of positive integers $d=d_N$.

For positive integers $k_q$ indexed by $1\le q<N$, [Goddyn and Wong, 2006, Theorem 3.1, p. 7](https://zenodo.org/records/8275490/files/g38.pdf#page=7) give a sufficient condition for equality on $\{k_q q:1\le q<N\}$. They require $\gcd(F,q)>1$ for every integer $N-q\le F<k_q(N-q)$, for every $q$. Within the three S1 classes and for suitable common constants, Theorem 1.3 also gives a converse. An equality set has this form after division by its gcd, with $k_q(N-q)<N$ and unique multipliers.

An explicit estimate is available for changes to the initial progression. [Alvarez, version 2 candidate, 15 December 2026](https://github.com/Gusanidas/lonely-runner-classification/blob/b77cb0f06523976f3d42c71545c3163dce3c2b1d/README.md#L5-L15) takes $r=|V\setminus[n]|$ with $29r\le N$ for $N\ge2$. The [classification statement](https://github.com/Gusanidas/lonely-runner-classification/blob/b77cb0f06523976f3d42c71545c3163dce3c2b1d/Challenge.lean#L78-L103) and [Lean export](https://github.com/Gusanidas/lonely-runner-classification/blob/b77cb0f06523976f3d42c71545c3163dce3c2b1d/Solution.lean#L8-L13) give equality precisely when each missing $q=N-d$ has a partner $kq\in V$ with $k\ge2$, $2kd<N$ and $\gcd(F,q)>1$ for every integer $d\le F<kd$. All other such sets have strict clearance. The registered version 1 had $256r\le N$. The explicit fraction applies to replacements of actual entries of $[n]$. S1 allows arbitrary translations, holes, signs and a small exceptional fraction with no numerical value specified.

[Bettner, v2 dated 15 December 2026, deposited 16 December, Theorem 1, pp. 1–3](https://zenodo.org/records/25266049/files/Bettner_Lonely_Runner_priority_note_v2_2026-12-15.pdf#page=2) claims all sizes for the disjoint union of two progressions of one common difference. This is a proof outline. Theorem 2, pp. 3–4, separately treats $n\ge3$ with $2n+1$ prime and $V\subseteq[3n+2]\setminus\{2n+1\}$. The withdrawal on p. 1 concerns priority for an earlier conditional $2n$ result. For two disjoint progressions of lengths $a,b$ with $a+b=n$, the three sumsets have total size at most $(2a-1)+(a+b-1)+(2b-1)=3n-3$. Thus for large $n$ this unsigned case already falls within S1. [Silver, Theorem 7.1(1), p. 19](https://zenodo.org/records/25305947/files/lonely-runner-subproblems-barriers-sota.pdf#page=19) reports the $3n-3$ threshold for positive real sets at all sizes, using the supremum over real times in (1.1). The $3n+1$ clause requires rational span of dimension at least two, which excludes integer speeds.

[Ren, v1.1, S2, Theorems 1.1 and 1.3, pp. S2-1–2, PDF pp. 205–206](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=205) uses separate hypotheses. The positive-measure statement for multidimensional progressions of volume comparable to $n$ needs the enlarged-box exclusion of integer relations in (1). With at least two long directions it allows bounded offset coordinates, holes and up to $\eta n$ arbitrary exceptions. It gives measure greater than $\eta$ at strict radius $(1+\eta)/n$ for a suitable $\eta>0$. The $4+\varepsilon$ doubling result requires a retained set $W$ of size $m\ge(1-\eta)n$ with $\max W/\gcd W>Hm$. Both height and signed doubling refer to that same set.

### Translated progressions

The [16 December 2026 translation lemma and corollary, §9](https://github.com/manthedan/lonely-runner/blob/a5162535421a45b27bae79c3f2274b5030dc93ab/bounded-height/replacement.md#L191-L223) give the closed target for large $N$ with at most $\eta N$ exceptions outside $h+g\{0,\ldots,\lfloor(2+\eta)N\rfloor\}$, where $h\ge0$ and $g\ge1$ are integers. The proof uses Dumitru and Nacu's stability result. For replacements of $g[n]$ the [opening theorem](https://github.com/manthedan/lonely-runner/blob/a5162535421a45b27bae79c3f2274b5030dc93ab/bounded-height/replacement.md#L7-L24) also states strict clearance if any insertion is not divisible by $g$, subject to a sufficiently small absolute replacement fraction. S1(ii) already covers this qualitative conclusion for a sufficiently small $\eta$ because $(2+\eta)N+1\le(2+\varepsilon)n$ and $\eta N\le\varepsilon n$ eventually if $0<\eta<\varepsilon$.

[Project record L-472](../THEOREM_INDEX.md) credits the denominator sampling argument in §9. For fixed $C\ge1$ let $r$ count the exceptions outside the progression $h+gj$ with $0\le j\le CN$. When $r=o(N)$ and $G_N\to0$, it gives eventual divisibility $g\mid h$ and $h/g=O_C(1+r+NG_N)$. Combined with the earlier stability bound L-293, it gives the closed target at the **specified width** $C=2.00051$ for sufficiently large $N$ and $r\le\eta N$, with $\eta>0$ unspecified. This allows arbitrary heights among the exceptions. It leaves open how to obtain such a progression from an arbitrary near cover.

### Squares and higher powers

For the square sequence, the direction of the inequality matters. [Zaharescu, 1995, pp. 379–380, (2) and the corollary to Theorem 2](https://link.springer.com/content/pdf/10.1007/BF01884304.pdf#page=1) bounds $\min_{1\le j\le X}\|j^2\alpha\|$ **above** for every $\alpha$, with exponent below $4/7$. His discussion of prime nonresidues and square cosets gives a precedent for the choice of a multiplier. For example, let $p\equiv1\bmod 4$ be prime and let $b$ be a quadratic nonresidue. Since $-1$ is a square, $\min_{1\le j<p}\|bj^2/p\|$ is the least positive nonresidue divided by $p$. This last equality follows directly by listing the residues. [Kurlberg and Rudnick, v2, 7 January 1999, §1, p. 2](https://arxiv.org/pdf/math/9812046v2#page=2) count all square residues for odd squarefree $q$. Their mean spacing is $s_q=2^{\omega(q)}/\sum_{d\mid q}d^{-1}$.

[Project record L-321](../THEOREM_INDEX.md) uses a finite count at the origin. For odd squarefree $q$, a uniform unit $b\bmod q$ and any fixed integer $d>0$, the probability that $bdx^2\equiv j\pmod q$ for some integer $x$ and some $0<|j|\le J$ is at most $2J/s_q$. Indeed each prime divisor of $q$ missing from $j$ imposes one quadratic character condition or makes the congruence impossible. Summing over nonzero $j$ uses $\sum_{1\le j\le J}2^{\omega(\gcd(j,q))}=\sum_{e\mid q}\lfloor J/e\rfloor$. The restriction $0<dx<q$ excludes residue zero since $q$ is squarefree. This makes the treatment of nonunits explicit and needs no statistical spacing hypothesis.

For $n\le N$ with $N$ sufficiently large, the strengthened square result gives $G_N>0$ when every normalized speed $v/\gcd V$ is a square and

$$
U\le N^2\exp\left(\frac{2(\log2)\log N}{\log\log N}
+\frac{2\log N}{(\log\log N)^2}\right).
$$

This is a height limit of $N^{2+o(1)}$. The lower bound on time measure from this construction can decay. A version for several classes takes $0\le\beta<1$, $0<\gamma\le1/2$ and $s,a\ge0$ with $s+a<(1-\beta)\log2$. Put $B=N\exp(s\log N/\log\log N)$. The main speeds have form $Ddx^2$ with common positive integer $D$, positive integers $d,x$, $dx\le B$ and at most $\exp(a\log N/\log\log N)$ values of $d$. One may include at most $N^\beta$ arbitrary speeds and at most $(1/2-\gamma)N$ additional speeds above $DN^5$, keeping $n\le N$. The resulting estimate is $G_N\ge\gamma/(2NB^2)$ for all sufficiently large $N$.

At arbitrary height, even a positive fraction of pairs with reduced height below $N^{2.856}$ would only put those pairs of square roots below $N^{1.428}$, since $L(x,y)=\max(x,y)/\gcd(x,y)$ gives $L(x^2,y^2)=L(x,y)^2$. Indeed, append a square of arbitrarily large size to $\{1^2,\ldots,(n-1)^2\}$ with $N=n+1$. The pairs within the initial segment meet the cutoff and the normalized height is unbounded. This example concerns the pair condition alone.

[Record L-316](../THEOREM_INDEX.md) has a different scope. For some absolute $c,\delta>0$ and all sufficiently large $N$, it gives $G_N\ge c$ for $n\le N$ if the speeds occupy at most $N^\delta$ cosets of $(\mathbb Q_{>0})^k$ in $\mathbb Q_{>0}$ for one common integer $k\ge3$. The exponent may vary with the table. There is no height cutoff. [Silver, Theorem 7.1(2), p. 19](https://zenodo.org/records/25305947/files/lonely-runner-subproblems-barriers-sota.pdf#page=19) reports the closed target under the different hypothesis that the subgroup generated by the speeds has rank at most $(\log n)^{3/5-\varepsilon}$. For example, the cubes of $n$ different primes occupy one cube class but generate a subgroup of rank $n$.

In the proof of L-316, [Dujella, v1, 6 December 2023, Theorem 1.1, p. 2](https://arxiv.org/pdf/2312.03655v1#page=2) counts points of bounded canonical height on an elliptic curve with a rational point of prime order, subject to a threshold depending on the model height. The cubic and quartic reductions supply orders three and two. [Dimitrov, Gao and Habegger, v3, 31 March 2021, Theorem 1.1, pp. 1–2](https://arxiv.org/pdf/2001.10276v3#page=1) bound rational points on a smooth projective curve of genus at least two in terms of genus, field degree and Jacobian rank. The higher-degree argument controls that rank separately by descent. Neither point count by itself implies a simultaneous avoidance result. The unrestricted square case remains outside these conclusions.

## Tight configurations and local spectra

Set $N=n+1$ and call equality $M(V)=1/N$ *tight*. When one entry $q$ of $[n]$ is replaced by $jq\ge N$ with $j\ge2$, [Goddyn and Wong, 12 December 2006, Theorem 2.3, p. 4](https://zenodo.org/records/8275490/files/g38.pdf#page=4) give, for $N\ge4$, a necessary and sufficient condition for tightness. It is the coprimality obstruction above, namely that no integer in $[N-q,j(N-q))$ be coprime to $q$. Several refinements treat different kinds of replacement.

* [Besson, 16 July 2026, Theorem 1.3, p. 2](https://zenodo.org/records/21393876/files/converse_v2.pdf#page=2) allows any number of deletions from $(2N/3,N-1]$ and the same number of distinct replacements in $[N,2N]$. Equality requires exactly the doubles of the deleted entries, each satisfying the condition. Otherwise the lower bound is $1/N+3/(8N^3)$.
* [Zhang, v3, 18 October 2026, Theorems 1.2 and 1.4, p. 3](https://arxiv.org/pdf/2608.13599v3#page=3) allows one arbitrary insertion $w\ge N$ in place of $q$, for $N\ge4$. Beyond the multiples classified above the tight cases are $(N,q,w)=(5,2,7),(6,2,9)$. The limsup of the largest tight insertion divided by $N\log N$ is $1/2$.
* For $n/2<q\le n$ and $j\ge2$, [Silver, v1.0.1, §4.3, Theorem C, p. 4](https://zenodo.org/records/24662550/files/lonely-runner-paper-v1.0.1.pdf#page=4) gives $M=\max\{1/N,j/(jq+b_0)\}$ with $b_0$ the least integer at least $N-q$ coprime to $q$. This exact value also supplies examples above the tight threshold.

[Silver's 16 December manuscript, Theorem 6.1(3), pp. 17–18](https://zenodo.org/records/25305947/files/lonely-runner-subproblems-barriers-sota.pdf#page=17) reports an upper bound of $\log^* N+O(1)$ on the number of changes in a tight modification of $[N-1]$ by distinct multiples. There is overlap with [Ren, v1.1, study L1, Theorem 1.1, PDF p. 265](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=265). For integers $m\ge2$, $D\ge1$, put $k=|D[m]\setminus V|$. If $k\le\varepsilon m$ with $\varepsilon$ sufficiently small, L1 gives

$$
k\le \log^* m+O\!\left(1+(n-m)_++m\sqrt{G_m(V)}\right).
$$

Here $\log^*$ counts iterations of the natural logarithm down to at most one. For $m=N$, $D=1$ and a tight set, each missing original entry is counted by $k$, which may also count the absent term $N$. The small-deletion hypothesis is essential to this application of L1. The general form permits arbitrary insertions, nonzero uncovered measure and any step $D$.

### Which spectrum varies?

For $M(V)<1/n$, [Kravitz's Conjecture 1.2, 15 December 2021, p. 3, PDF p. 4](https://escholarship.org/content/qt3wx931fh/qt3wx931fh.pdf?t=r96vly#page=4) predicted the form $a/(na+1)$ with $a$ a positive integer. His [2019 preprint, Proposition 11.3, p. 23](https://arxiv.org/pdf/1912.06034v1#page=23) restricts the possibilities when all speeds are at most $1.5n+1$ and $n\ge2$. In the interval $[1/N,1/n)$ only $a=1,2,3$ can then occur. The proposition explicitly leaves open the case $M(V)<1/N$. The [journal discussion in §7, p. 22, PDF p. 23](https://escholarship.org/content/qt3wx931fh/qt3wx931fh.pdf?t=r96vly#page=23) states an equivalence up to $1.5n$. Neither passage by itself establishes the closed target through that height.

For $M\in[1/N,1/n)$ rational, write $M=a/(na+b)$ in lowest terms, $1\le b\le a$. Even at fixed $n$ values with $b>1$ occur. [Fan and Sun, 27 February 2026, Theorem 5, p. 4](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i1p38/pdf#page=4) give $V=\{8,4s+3,4s+11,4s+19\}$ with $M=(2s+7)/(8s+30)$ for every positive integer $s$. This has $b=2$.

[Trakulthongchai, v1, 28 November 2026, Theorem 1.3, p. 3](https://arxiv.org/pdf/2611.38398v1#page=3) fixes an ambient subtorus $U$ and studies the distances $D(T)$ from its codimension-one subtori to the center of the cube, in the maximum norm and under the paper's properness condition. Up to finite symmetric difference, $D(T)-D(U)$ ranges over reciprocals of finitely many arithmetic progressions. For a circle parameterized by $V$, the distance convention is $D(T)=1/2-M(V)$.

[Ren, v1.1, study L6, Theorems 1.1–1.2, PDF pp. 383–384](https://zenodo.org/records/25183000/files/Lonely-Runner-Black-and-White.pdf#page=383) instead lets $N$ grow and restricts to $|D[N]\setminus V|\le\varepsilon N$ for some positive integer $D$ and a sufficiently small absolute $\varepsilon$. At large $N$, if $M<1/n$, then $M\ge1/N$, and for $b>1$ the estimate is $a+b\le(1+o(1))\log N$ uniformly. The lower constructions use the one-entry formula credited above. For each $N$ one can record the **whole set** of attainable pairs $(a,b)$ with $b>1$ in this class. With $N$ uniform up to $X$ the law of this record converges in total variation with error $X^{-1+o(1)}$. Only the number of runners is sampled. There is no assumed random distribution on speed sets.
