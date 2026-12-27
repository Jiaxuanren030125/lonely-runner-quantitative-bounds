# Open problems in near coverage

## Whole-table linear height

[Supplement 2, pp. 3–5](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/102d601f16685a45da2506a31eb2802794bfc272/supplements/research-update.tex#L121-L283) asks whether the signed excess from triples outside the prescribed return lists has limit superior at most $0.0126$ for a suitable choice along one subsequence of each hypothetical dispersed near cover. The [handoff](RESEARCH_HANDOFF.md#the-open-estimate) gives the definitions and the strict lower bound it would contradict. This would yield many pairs of height at most a constant times $N$ somewhere in the table. The next question specifies where the pairs must lie.

## The residual discrepancy problem

[Precise reduction and full endpoint conventions](open-problems/residual-discrepancy.pdf) · [Eight-page sampling paper](papers/sparse-sampling.pdf) · [Limits of the methods](CURRENT_BOTTLENECKS.md) · [Notation](NOTATION.md)

### The half-table assertion

The half-table assertion **H** asks for absolute $`K,\rho_0,c_0\gt 0`$ such that, for all sufficiently large integers $N$, for every set $V$ of at most $N$ distinct positive integer speeds with $`G_N(V)\lt c_0`$, **each** $`A\subseteq V`$ of size $`\lceil N/2\rceil`$ contains at least $`\rho_0 N^2`$ ordered distinct pairs with $`L\le KN`$. This assertion is open. Theorem 1.2 of the main paper counts pairs at height below $`N^{2.856}`$ on the whole table.

## A signed return problem from Supplement 1

[Question 4.3, page 7](supplements/half-cuts/half-cuts.pdf) concerns a half chosen inside the residual group after extraction. Keep all original return labels and the same displacement for the other rows. The statistic averages a conditional excess minus its time mean. Can its lower limit be made nonpositive after deleting each probe's nearby ratios with a sufficiently slow cutoff? The [formula and quantifiers](supplements/half-cuts/README.md#the-missing-estimate) specify the weight and the order of choices.

Theorem 1.2 of the supplement gives a positive lower bound outside an exponentially small exceptional event. A subexponential fraction of unshortened halves with a vanishing upper bound along a subsequence would suffice for a contradiction. One isolated half could be much rarer. Theorem 4.1 identifies an equivalent test **before** deletion. Proposition 4.2 supplies only one direction afterwards. This experiment uses a different cut from the endpoint problem below. [Dependency and review notes](supplements/half-cuts/REVIEW.md#main-proof-chain)

## An endpoint estimate that would suffice

Failure of H gives an extracted sequence with the following data. The [endpoint paper, Definition 1.2 and Theorem 1.3](open-problems/residual-discrepancy.pdf), specifies the allowed cutoffs and exceptions. Take a minimal near cover $`W=Z\sqcup W_f`$ of polynomial common height after dividing by its gcd. Keep the original $N$. For a speed scale $`T\gg N`$,

```math
\max(Z\cup\{0\})=o(T),\qquad
\lim_{B\to\infty}\limsup_N\frac{\#(W_f\setminus[T/B,BT])}{N}=0.
```

Both $`\#W_f/N`$ and $`\#R_*/N`$ tend to limits above $1/2$, where $`R_*\subseteq W`$ has $`E_+(R_*)=o(N^3)`$ and $`P_{\le KN}(R_*,W)=o_K(N^2)`$ for each fixed $K$. Its complement is approximable, up to an arbitrarily small fixed fraction of $N$, by the prefixes covered by boundedly many sets of sumset size $O(N)$ in the definition. Fix $`D_N\to\infty`$ slowly enough that the cross-pair estimate still holds with $`K=D_N`$.

Choose a cut $`Y\subseteq R_*\cap W_f`$ of size $`\lceil N/2\rceil-\#Z`$, and put $`X=W_f\setminus Y`$. Use the prescribed fixed bands $`X'=X\cap[T/R,RT]`$ and $`Y'=Y\cap[a'T,b'T]`$, with any allowed probe omissions. In particular one may take no omissions. The cuts are made **after** extraction, with linear slack. They need not be the original violating half.

For $`x\in X'`$ and $`0\le m\lt x`$, use the actual right endpoint $`t_{xm}=(m+1/N)/x`$. Let $`j_{xm}=1`$ when an open interval of avoidance of $X'$ starts there and $x$ is the least speed ending a hit there. Set it to zero otherwise. Mere contact does not create a gap. A fixed test $`D=(I_1,I_2,J,\mathcal A)`$ consists of three bounded half-open intervals and a finite, possibly empty, set of rationals. Define

```math
\ell_{xm}=j_{xm}\prod_{h\in\mathcal A} F_{X'}(t_{xm}+h/(NT)),\qquad
\bar\ell_x=\frac1x\sum_{m=0}^{x-1}\ell_{xm}.
```

Sum over $`(x,y)\in X'\times Y'`$ with $`x/T\in I_1`$, $`y/T\in I_2`$ and $`L(x,y)\gt D_N N`$. With the signed convention $`\langle u\rangle\in[-1/2,1/2)`$, put

```math
S_D(Y)=\sum_{(x,y)}\frac1x
 \sum_{\substack{0\le m\lt x\\x\nmid my}}
 (\ell_{xm}-\bar\ell_x)\,\mathbf1_{\{N\langle my/x\rangle\in J\}}.
```

**Necessary condition.** For some fixed finite family $`\mathcal L`$ and cutoffs on the sequence,

```math
\liminf_{N\to\infty}\min_{Y\ \mathrm{permitted}}\max_{D\in\mathcal L}\frac{\lvert S_D(Y)\rvert}{N}\gt 0.
```

The test attaining the maximum may depend on $N$ and on $Y$. **Open task.** On each putative failure sequence, pass to a subsequence and find one permitted cut at each index for which **all** the required sums are $o(N)$ simultaneously. It suffices to handle every fixed finite family with its admissible bands. A bound uniform over all cuts is unnecessary. Using different cuts for different tests does not give the contradiction.

The row mean uses all $x$ labels before the pairwise exclusion. Every lift of a residue counts. All offset readings refer to the same original endpoint and complement. Replacing them with fresh independent times or summing absolute values before the signed sum changes the problem. The Fourier localization in §6 and the cut controlling fixed rational ratios in §8 preserve important parts of this structure. Neither gives cancellation for this test.

## The random-block version at endpoints

Sections 12–15 of the [endpoint paper](open-problems/residual-discrepancy.pdf) freeze the weighted records $a=(x,y,m)$ of the full test before sampling any blocking rows. Here the starting test is Theorem 1.3(a), with $`C=X'\cup Z`$ if $`\lim \# Z/N\gt 0`$ and $C=X'$ otherwise. In the notation of Definition 12.1, $`w_a`$ is the signed weight, $`R_a`$ the specified rows that prevent ownership, and $`Q_a`$ the permitted interior blockers at the actual time, with all three centres distinct. Retain every margin and representative in that definition. The statistic is

```math
\Xi(E)=\sum_a w_a\mathbf1_{\{E\cap R_a=\varnothing\}}
                    \mathbf1_{\{E\cap Q_a\ne\varnothing\}}.
```

Put $`r=2\lfloor\log N/(2(\log\log N)^2)\rfloor`$. Choose an integer $s$ uniformly between $`-r^4`$ and $`r^4`$, inclusive, then take the first $`\lfloor\# C(1/r+s/r^6)\rfloor`$ elements of an independent uniform permutation of the blocker pool $C$. Call this block $`E_1`$. Theorem 15.3 forces $`\lvert\Xi(E_1)\rvert\ge\exp(-Ar\log r)=N^{-o(1)}`$ with probability tending to one. The theorem also handles all the blocks in the alternating partition simultaneously.

The open question is whether each putative failure sequence admits suitable cuts and a fixed $`\alpha\gt 0`$ for which

```math
\limsup_{N\to\infty}\Pr\{\lvert\Xi(E_1)\rvert\le N^{-\alpha}\}\gt 0.
```

A positive answer would contradict the necessary bound. The probability must include both sources of randomness. An unspecified decay to zero would be compatible with the bound.

## A second question with a shorter prerequisite

Read [Sparse Sampling, §§1 and 6](papers/sparse-sampling.pdf). Let $`r\sim\log N/(\log\log N)^2`$, let $E$ be a uniform sample of $`\lfloor \# W/r\rfloor`$ rows, and allow **every** $`S\subseteq E`$ with $`\#W/(40r)\le\#S\le\#W/(2r)`$. For $`i\in R_*`$ use $`S_i=\{v\in S:L(i,v)\gt D_NN\}`$ and $`\mathcal C_i(f)=N\int(B_i-2/N)f`$.

Can one pass to a subsequence of each possible failure sequence and find fixed $`\alpha,\delta\gt 0`$ such that, with probability bounded away from zero, every admissible marking has at least $`\delta N`$ probes $i$ satisfying

```math
\left|\mathcal C_i((Z_{S_i}-1)_+)\right|\le N^{-\alpha}\ ?
```

This would contradict the simultaneous lower bound of Theorem 1.2 of the sampling paper. A proof for a single marking chosen in advance would leave exponentially many choices uncontrolled. This experiment samples the entire table. The separate $`\Xi(E_1)`$ problem in §15 of the endpoint paper samples rows that can obstruct specific endpoint records. No equivalence of the two experiments is asserted.

## What H would leave open

Even a proof of H would leave a density and width problem for the resulting arithmetic structures, simultaneous control of the other rows, the exact equality threshold and finite sizes. The set $`\{1,\ldots,N-1\}`$ illustrates why a strict-measure conclusion alone cannot settle the conjecture. See the [full bottleneck report](open-problems/current-bottlenecks.pdf) and [counterexample register](FAILED_APPROACHES.md).

