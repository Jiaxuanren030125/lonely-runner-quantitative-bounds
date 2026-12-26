# What was checked in Supplement 1

[Paper](half-cuts.pdf) · [Orientation and reproduction](README.md) · [Scope of the base edition](../../VERIFICATION_STATUS.md)

**Internal mathematical review, 25–26 December 2026 UTC.** The research drafts were checked in separate AI-assisted reviews. This is an edited English account of the reviewed arguments. The review was internal to one project. It did not reprove every imported statement, independently referee the final typeset edition, establish priority, or supply a formal proof. The general conjecture, H and the sign in Question 4.3 remain open.

The [fixed base revision](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/tree/8d789ee11fa8f16db5ca26dd60f407477e5c295a) identifies the earlier texts used. The original table contains at most $N$ distinct positive integer speeds. Keep the same $N$ after restrictions. Hits are closed, avoidance is strict, and all conditional laws use a common time.

## Main proof chain

1. **Input.** [Definition 1.2](../../open-problems/residual-discrepancy.tex#L89-L121) and [Proposition 4.3](../../open-problems/residual-discrepancy.pdf) of the endpoint paper provide the sequence from a hypothetical failure of H. The supplement isolates its inputs in §2. [Lemma 3.3](../../open-problems/residual-discrepancy.pdf) allows a designated subset of arcs to be shortened. [Lemma 4.1 and equation (4.2)](../../open-problems/residual-discrepancy.tex#L1261-L1322) give the first-moment comparison with the structured complement. That comparison uses more than pair sparsity.
2. **Surplus.** In Lemma 2.2 one fixed fast band contains enough residual rows. Proportional deletion minimality gives their representatives positive mass. Shorten those representatives without reassigning any centres. Apply the first-moment comparison before and after shortening. Take the small shortening parameter fixed before the large-table limit. Bound the raw-count tail by Cauchy–Schwarz with the second moment of the number of distinct centres.
3. **Sampling.** In equation (3.1) the falling factorial ratio uses the number of hitting rows, including coincidences. The nonnegative truncated statistic is increasing in the prefix. Its lower-tail bound is needed only at the first prefix. Theorem 1.2 then holds simultaneously for a linear interval of sizes with failure probability at most $`e^{-cN}`$. The constants can depend on the sequence. The theorem permits a very small exceptional set of cuts.
4. **Signed average.** In [Theorem 4.1](sections/returns.tex) replace the falling factorial ratio by the fixed power $x^k$ at $x=\lceil N/2\rceil/|R|$. Retain the odd-$N$ error and the missing self factor. Before deletion, a nonpositive lower limit of the signed average is equivalent to the subexponential probability test (1.4) on a subsequence. The reverse direction uses truncation and the exponential lower-tail estimate, beyond a variance bound.
5. **One-sided deletion.** Dropping the nearby factors increases the product. The cost of restoring its unconditional mean is at most $`2\sum_i |H_i|/(N|R|)`$. The linear terms cost at most $2/D_N$ by conditioning on the faster row. The use of the same integer return and displacement for all remaining rows is essential. Proposition 4.2 proves only the upper comparison (4.3).
6. **Missing step.** Inequality (4.4) would contradict the necessary lower bound. No upper estimate with this sign has been proved for every extracted sequence. In (5.3) a single cut would suffice for a different test with shortened rows. Do not apply that quantifier to a full-width half.

## Other reviewed calculations

| Location | What was checked | Scope or dependency |
| --- | --- | --- |
| [§5](sections/returns.tex) | The two common-centre terms have different definitions. The subtraction in (5.1) has a minus sign. The two expansions in (5.2) cancel the same centre count | [Selected-pair factorisation, Proposition 2.6](../../open-problems/residual-discrepancy.tex#L681-L718) and the retained first moment |
| [§6](sections/progressions.tex) | Truncation by reduced denominator, exposure in two orders, union over assignments, simultaneous Poisson approximation, the primitive annulus calculation | Sampling without replacement from a progression of length $U$ with $U/N$ tending to infinity. The annulus transfer has separate size and coprimality conditions |
| [§7](sections/progressions.tex) | Averaging one shared residue, variation on both translated grids, the three forward gaps, the multi-interval bound, the integer construction | The complement has the specified structure. No general reduction to these progressions is supplied |
| [§8](sections/models.tex) | Factorial moments, admissible marks, deterministic label assignments across joins, shortening and the exact law of the count | The Jensen estimate uses a raw second factorial moment. A bound on distinct centres alone does not provide it |
| [Appendix A](sections/auxiliary.tex) | Pair multiplicity in the two-coordinate inequality, smoothing, transfer from the torus and clearing common denominators | The encoding includes all relevant indices and vector multiples up to $`\max(N^2,3KN)`$. The nonresonance assumption and the exception in (A.3) both matter |
| [Appendix B](sections/periods.tex) | Upper and reverse derivative bounds, simultaneous preservation of pulses under a prime-component map, clipped loss, damping, common-denominator test | The obstruction to (B.4) uses [records 239–241](../../data/catalogue/r006.md#l-239) as stated inputs. The qualitative divisibility observation has an [earlier antecedent](../../data/catalogue/r018.md#l-471) |
| [Appendix C, §§1–3](sections/spectrum.tex) | Residual marks, bin means, a cut-independent list and the high-pair signed sum including zero differences | See [equation (4.3) of the endpoint paper](../../open-problems/residual-discrepancy.tex#L1324-L1334). Compute the list on the polynomial representative. The contributing subset may depend on the cut. No polylogarithmic cutoff is claimed |
| [Appendix C, §§4–5](sections/mixed.tex) | Mixed-term identity, exchange variance, both effective multiplier bands for arbitrary speed ratios, cancellation at equal centres before divisor truncation | [Progression representation](../../proofs/main-theorem/23-energy-decomposition.tex) and [Theorem 13.1](../../open-problems/residual-discrepancy.tex#L3589-L3626), including its Koukoulopoulos–Maynard–Yang variance input. A large frequency count gives no signed lower bound |
| [Appendix D](sections/sampling.tex) | Conditional means, sensitivity of a single inclusion, real-interval and discrete interpolation, two-rate variant and the error-scale example | This uses an unmarked Bernoulli sample from the whole table. It is distinct from the half-sized permutation, the [earlier marked sample](../../papers/sparse-sampling.pdf) and the [endpoint records](../../open-problems/residual-discrepancy.pdf) |

## Counterexamples and exclusions

### Integer speeds and large raw multiplicity

[Example 7.3, pp. 12–13](sections/progressions.tex) tests the implication (7.4) without near coverage. For $N=40h^2$, the probe group has $21h^2$ rows and additive energy at most $`h^{5+o(1)}`$. There are few cross-pairs of height at most any fixed multiple of $N$. Nevertheless $105h^2$ different frequencies each have at least $h$ representations with multiplier at most $N/4$. The squared tail divided by $N^2$ is at least $21/320$ for every fixed cutoff once $h$ exceeds it.

The signed discrepancy tends to zero by Theorem 7.1. With the parameters of Example 7.3, $t=1/(2PT)$ gives every distance greater than $1/N$, and hence greater than $1/(N+1)$ for these $N$ speeds. A single such time does not give a uniform lower bound on strict avoidance measure. **This refutes the proposed tail implication only.**

### Event and interval models

[Example 8.1](sections/models.tex) gives exact pairwise laws in an abstract marked-event model. Its shortening range may decrease as the parameter tends to zero. [Example 8.2](sections/models.tex) gives a deterministic circle schedule with genuine slow rows and free fast schedules. The limit $0.12713879\ldots$ holds uniformly for all half cuts of the fast labels. The checks apply to the specified aggregate and time-local laws. They do not supply pointwise independence at every slow age or arbitrary time lags.

**Neither model consists entirely of integer speeds.** In particular the fast intervals of Example 8.2 need not have equally spaced returns. This positive discrepancy and the integer family's multiplicity tail occur in different constructions. Combining them would assert a result for which there is no witness.

### Two examples omitting near coverage

- In [§C.5](sections/weights.tex), the supremum over arbitrary nonnegative unit-ball weights is at least $9/16-o(1)$ while the expected absolute mixed term tends to zero. This tests a relaxation of the weight. It does not give a lower bound for the actual prefix coefficients. Avoidance has a positive lower bound.
- In [§D.1](sections/stress.tex), a short translated interval among $N-1$ integer rows suffices to exceed the sparse-grid threshold with probability tending to one. The same tables have small fixed-density means and avoidance at least $`e^{-2}-o(1)`$. The example rules out obtaining that error rate from additive energy and pair height alone.

### A limitation of the method

The two conditions in (B.4) would suffice for a one-sided upper bound. On the target near-half cuts they are incompatible under the three historical inputs restated in Appendix B. This limits a proposed proof strategy. It does not exclude other arithmetic estimates or provide a counterexample to the desired sign.

## Exact finite checks

The [runner](verify.py) checks file digests, runs each program with assertions enabled and compares the output counts with the reference run. All computations use integer or rational arithmetic for the identities tested.

| Program | Finite scope |
| --- | --- |
| [Cut statistics](checks/check-split.py) | 9 tables, 27 residual sets, 92 size tests, 754 cuts and 2,530 exchanges |
| [Return laws](checks/check-score.py) | 11 tables, 65 probe laws, 1,807 return labels, 346 ordered pairs, 511 residual sets, 3,355 half cuts and 2,044 neighbourhood tests |
| [Independent sampling](checks/check-one-sample.py) | 9 tables, 2,524 time-cell types, 108 split/cutoff combinations, 5,568 samples, 16,704 bit changes, 432 mean/variance checks, 109 pair tests and 216 two-rate means |
| [Examples](checks/check-examples.py) | Integer witness at $h=2,3,4,6,8,12,20$ covering 26,920 rows. Full multiplier enumeration for $h=2,3,4$ checks 3,045 target frequencies. Nine event-model parameter pairs and two exact calculations of the interval count law |
| [Periods](checks/check-periods.py) | 24 tables sampled with seed 425, $4\le N\le8$, speeds 1–12 and periods 1–9. Checks on 3,382 time cells and 120 generating-function values |

The finite checks do not certify limits, universal quantifiers, numerical priority or the existence of a counterexample. For the proofs use the [paper](half-cuts.pdf) and its [section sources](sections/).
