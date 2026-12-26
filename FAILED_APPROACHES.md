# Failed approaches and open implications

A failed inference can leave the underlying conjecture entirely open. This register separates explicit counterexamples from estimates that lose information and questions requiring stronger hypotheses. Section numbers refer to [Current Bottlenecks](open-problems/current-bottlenecks.pdf). Historical record numbers are searchable in the [theorem index](THEOREM_INDEX.md). See also the [verification status](VERIFICATION_STATUS.md) for the scope of the internal checks.

## Supplement 1 · What the new examples rule out

| Example | Inference that fails | Limitation |
| --- | --- | --- |
| [7.3 · Integer speeds](supplements/half-cuts/sections/progressions.tex) | Low probe energy and few low-height cross-pairs do not imply a vanishing squared tail of raw Fourier multiplicities. At $K=1/4$ the normalized tail has lower limit at least $21/320$ at every fixed cutoff | The signed discrepancy tends to zero and there is an explicit qualifying time |
| [8.1–8.2 · Events and intervals](supplements/half-cuts/sections/models.tex) | The stated pair laws and local coverage conditions cannot force small excess on a half. Example 8.2 gives a limit of $0.12713879\ldots$ uniformly over half cuts | The fast schedules in the interval model need not be equally spaced. The event model has no integer-speed representation requirement |
| [§C.5 · Arbitrary weights](supplements/half-cuts/sections/weights.tex) | Replacing actual prefix coefficients by arbitrary nonnegative weights of norm at most one can saturate the upper bound even for a small mixed term | Near coverage is omitted. No lower bound for the actual coefficients follows |
| [§D.1 · Sparse error scale](supplements/half-cuts/sections/stress.tex) | Small fixed-density means and low energy with all pairs far do not guarantee the proposed sparse-grid error threshold | The avoidance measure is bounded away from zero |

These examples have different hypotheses. They furnish no counterexample to H, the signed estimate of Question 4.3 or the general conjecture. The [review record](supplements/half-cuts/REVIEW.md#counterexamples-and-exclusions) also describes the separate obstruction to the two common-denominator assumptions in (B.4).

## Conventions

There are $`n\le N`$ distinct positive integer speeds, starting together. Write $`G_N`$ for the proportion of times when all distances to the nearest integer strictly exceed $`1/N`$, and $M$ for the largest attainable minimum distance. A near cover is a sequence with $`N\to\infty`$ and $`G_N\to0`$. It is minimal if deleting any fixed positive proportion of $N$ rows forces $`G_N`$ to stay bounded below by a positive constant, with the old $N$ unchanged.

The pair height is $`L(v,w)=\max(v,w)/\gcd(v,w)`$. A short pair has $`L\le KN`$ for a fixed constant $K$. Assertion H asks for a fixed positive multiple of $`N^2`$ ordered short pairs inside **every** prescribed half of size $`\lceil N/2\rceil`$ whenever $`G_N`$ is sufficiently small and $N$ is large. The exact Lonely Runner Conjecture takes $N=n+1$ and accepts equality.

## Inferences ruled out by examples

| Proposed inference | Witness and scope | Where to look |
| --- | --- | --- |
| Zero strict avoidance gives a strict counterexample. | For the first $N-1$ positive speeds, $`G_N=0`$ and $`M=1/N`$. The time $`1/N`$ works. | §1 |
| Height below $`N^{1+\epsilon}`$ for every fixed $`\epsilon\gt 0`$ suffices for many short pairs by counting alone. | A length comparable to $N$ translated interval starting just above $`N\log N`$ has only $`O_K(N^2/\log N)`$ short pairs. Its additive energy has order $`N^3`$. It has positive avoidance bounded away from zero. | §1 |
| Many short pairs in the whole table must occur in each half. | Adjoin $`N^7`$ times the first $`\lfloor N/3\rfloor`$ integers to the translated interval, adjusting its length to give $N-1$ rows. The added block supplies many short pairs and a half in the original interval has few. Again the table has positive avoidance. | §1 |
| The geometry of one simultaneous triple always permits a sublinear list of fourth rows covering a fixed proportion of its distinct-centre event. | There are actual integer tables with one triple of measure comparable to $`N^{-3}`$. Exactly one other row hits at each such time. Any list of $l$ other rows sees at most $O(l/N)$ of the event in relative measure. The event has vanishing mass and the table has positive avoidance. | §3, L-467 |
| Low cost for a projected relation with three rows gives a short pair with one of those rows. | For the triple $(a,a+1,3a+1)$ the fourth speed $2a+1$ has cost one and is coprime to all three. The time $1/a$ works for this fourfold hit when $`a\ge4N`$. The ratio $`a/N`$ can diverge. | §3 |
| A reduced difference specifies the arithmetic of all lifts. | At $N=8$, speeds $15,21$, the difference $7m-5n'=1$ gives three lifts. The probe centres have denominators $21,21,7$. | §4 |
| The sign of the full signed union persists in sparse samples. | Use $N=8$, exit rows $11,25,13$ and probe $41$. The expected signed union for independent inclusion at rate $p$ equals $p(1/732875-9(1-p)/18040)$. It reverses sign between $1$ and $1/10$. This is a finite test of the expression. | §5 |
| Low additive energy and few short pairs suffice for power cancellation of the sampled endpoint statistic. | In narrow intervals above any superlinear scale there are primitive examples with $`G_N\ge e^{-8}/4`$. For each permitted near-half cut fixed before sampling, all blocks have positive discrepancy of size at least a constant times $`\sqrt{\log\min(T/N,r)}/r`$ with probability tending to one. This example omits near coverage. | §5, L-477 |
| Bounded average log size of repeated prime factors of the common label modulus extends to the whole modulus. | The speeds $`N^4+i`$, $`1\le i\lt N`$, force a lower bound of order $`\log N`$ for the full expression. The common modulus can depend on time. | §7, L-454 |
| One blocked grid per divisor gives the prime-power inequality at $`N=2p^2-1`$. | For every odd prime $p$ an odd-speed table has precisely $2p-2$ nonmultiples of $`p^2`$ and all the required grids. Every speed attains distance $1/2$ at time $1/2$. Stronger hypotheses for a minimum-population counterexample can cross this threshold. | §7, L-273 |
| A primitive minimal near cover of maximum height $`N^{1+o(1)}`$ with almost all standard rows has a free denominator in some fixed linear range. | One set of $o(N)$ exceptional rows can supply a multiple of every $`q\le A_NN`$ for some $`A_N\to\infty`$. The construction has an explicit time with every distance strictly above $`1/N`$. | §8, L-473 |

None of these examples refutes H or the Lonely Runner Conjecture.

## Places where the proof loses the desired conclusion

### Pair counting and additive structure

The [whole-table argument](papers/main-paper.pdf) uses a cutoff $`N^{2.856}`$. The factor to remove to reach $KN$ is $`N^{1.856}/K`$. Counting both signs and all lifts of one nonzero label difference gives a useful pairwise time bound. Summing over differences removes the dependence on height. The later incidence estimates use divisibility and actual rational equalities. An early parameter restriction already fails if one substitutes exponent one.

A fixed number of progressions of bounded rank and volume $O(N)$ meets a low-energy remainder in $o(N)$ rows. That is how the structured-complement version can recover a prescribed set. An arbitrary complement of linear size could take a positive fraction of that remainder. Also, $`o(N^3)`$ additive energy is compatible with $`N^{3-o(1)}`$ along a subsequence. A fixed power saving would be stronger.

### A common time for a fourth row

The earlier truncation allows a prescribed list of size $`N^\beta`$ with fixed $`\beta\lt .85`$ in the balanced case at speed scale at least $`N^{2.85-o(1)}`$. The projection estimate permits each fixed $`\beta\lt 1`$ in that case without the speed restriction. The list must be chosen before the time is read. At length $N/2$ the normalized unweighted main term is already one.

The positive-mass result for a family of triples requires fixed nonnegative weights on full sections, a normalization budget and uniform integrability. Passing from time-dependent weights to those hypotheses remains unjustified. Moreover, a triple hit already covers that time. Near coverage alone imposes no obligation on the complement to hit there as well.

### Fourier analysis and actual exit labels

The [residual discrepancy paper](open-problems/residual-discrepancy.pdf) obtains a signed bias at frequencies $ky$ with $k$ comparable to $N$. The complement indicator is a product. Sums of several harmonics can contribute at $ky$ without any individual row $x$ providing a mode $jx=ky$ at comparable multiplier. The desired pair estimate needs additional arithmetic information.

At an endpoint several blockers can be present. Counting all witnesses replaces a union by a sum. Recomputing representatives after sampling changes the exit labels. Ignoring a probe when forming a sum leaves that row in the table determining the representatives. Each change produces a different statistic.

### The sampling quantifiers

In the endpoint experiment the sample is a perturbed block from the truncated complement. The original exits, probes and labels stay fixed. For a record to contribute the block must meet its blocker set and miss its veto set. Both conditions use the same block. Fixed-size variance is $`O_\epsilon(N^{-1+\epsilon})`$. Randomizing the size also contributes the variance of the conditional mean. Power cancellation on a positive fraction of the perturbations would suffice. At a single unperturbed size, the equivalent test requires simultaneous cancellation across several allowed numbers of vetoes.

The [whole-table sampling argument](papers/sparse-sampling.pdf) draws from the entire minimal table. After sampling, one may use that table to mark a subset of the sample. One marking works for both correlations and nearly all residual probe rows. Each probe separately discards its nearby rows. A small-correlation estimate for a single predetermined marking leaves the existential choice untouched. Repeated hits at the same centre count with multiplicity in this experiment.

The cube-root sampling estimate has a third population, the extracted remainder. It keeps the original slowest representatives and uses an unsampled background. It does not supply a cube-root block for the original endpoint experiment.

## Concrete tests still open

1. **Endpoint test.** For a hypothetical failure sequence of H, find one permitted cut on a subsequence for which the first block has $`|\Xi(E_1)|\le N^{-\alpha}`$ with probability bounded below for some fixed $`\alpha\gt 0`$. Section 5 gives an equivalent smallness condition on a complex disk.
2. **Whole-table test.** With probability bounded below over the sample, show that every allowed marking has a fixed positive proportion of residual rows with at least one of the two absolute correlations at most $`N^{-\alpha}`$. Section 6 explains why the multiple-hit correlation alone would suffice.
3. **Window test.** Even granting H, control the width needed to capture all but $o(N)$ rows of a minimal near cover. Width may grow as the allowed omission falls. At the specific width in the historical stability result, the near-cover hypothesis itself would force nearly full mass. Separate inputs then handle arbitrary exceptional rows at the critical distance.
4. **Finite populations.** A successful asymptotic argument leaves all populations below its threshold. Scanning rational boundaries is exact for each specified table. Fixed population alone permits infinitely many primitive tables.

The first two tests are separate sufficient routes toward H. Their equivalence has not been established. The last two issues remain on the route from H to an exact all-population conclusion.
