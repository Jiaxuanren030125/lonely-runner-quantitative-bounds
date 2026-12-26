# Random Halves and Simultaneous Returns in the Lonely Runner Problem

**Jiaxuan Ren · Research edition 2.0, Supplement 1 · 26 December 2026**

[**Read the paper (34 pages)**](half-cuts.pdf) · [LaTeX](half-cuts.tex) · [Review and counterexamples](REVIEW.md) · [Finite checks](checks/) · [Main repository](../../README.md)

**The half-table assertion H and the general Lonely Runner Conjecture remain open.** The new result is a necessary condition for a hypothetical failure of H. The whole-table exponent $2.856$ and the distance bounds are unchanged. The arguments received internal AI-assisted checks. External peer review and formal verification remain outstanding.

## What changed

For $`n\le N`$ distinct positive integer speeds, count a hit when $`\|vt\|\le1/N`$. All rows are observed at the same uniform time on the circle. Write $G_N$ for the probability of no hits. The [half-table assertion H](../../OPEN_PROBLEMS.md) would force a positive proportion of ordered pairs of reduced height at most $KN$ in **every prescribed half** of a sufficiently large near cover.

Suppose H fails. Use the [earlier extraction](../../open-problems/residual-discrepancy.pdf) to pass to a minimal near cover $`W=R\sqcup S`$ with $`|R|/N\to\rho>1/2`$. The other hypotheses, including dispersion, the structured approximation of $S$ and the two analytic inputs, are listed on pp. 2–3. Order $R$ uniformly at random. Let $Y_m$ be its first $m$ rows, and $A_m=W\setminus Y_m$. Count **all** hits in $Y_m$ by $Z_{Y_m}$, count distinct active rational centres by $C_{Y_m}$ and write $F_{A_m}$ for the indicator that every row of $A_m$ misses.

**Theorem 1.2 of the supplement.** There are constants $`a,c,\varepsilon>0`$ depending at most on the extracted sequence. For sufficiently large $N$, with probability at least $`1-\exp(-cN)`$ over a **single** ordering, the following inequalities hold together for every integer $`\lceil N/2\rceil\le m\le(1/2+\varepsilon)N`$.

```math
\Delta(Y_m)=\mathbb E_t[F_{A_m}(Z_{Y_m}-2m/N)]
\ \ge\ \mathbb E_t[F_{A_m}(C_{Y_m}-2m/N)]\ \ge\ a .
```

The half is selected from the extracted residual group. It need not be the half originally violating H. A single exceptional unshortened cut can be too rare to contradict this theorem.

## The missing estimate

At $`m=\lceil N/2\rceil`$ put $x=m/|R|$. For $i\in R$ write $H_i$ for the rows $v\in W$ with $`\max(i,v)/\gcd(i,v)\le D_NN`$, including $i$. Let $s_i,z_i$ count hits in $S\setminus H_i,R\setminus H_i$ respectively. Set

```math
P_i g=\frac1{2i}\sum_{a=0}^{i-1}\int_{-1}^1 g\left(\frac{a+u/N}{i}\right)\,du,
\qquad
Q_i=\mathbf 1_{\{s_i=0\}}x^{z_i}-1+s_i+(1-x)z_i.
```

**Question 4.3, p. 7, remains open.** On every sequence supplied by the extraction, can one choose $`D_N\to\infty`$ with $`\sum_i|H_i|=o(N^2)`$ such that

```math
\liminf_{N\to\infty}\frac1{|R|}\sum_{i\in R}
      (P_iQ_i-\mathbb E_t Q_i)\le 0\ ?
```

The sparsity assumption permits the choice of slowly growing cutoffs. The sign is missing. A positive answer would rule out failure of H by Theorem 4.1 and Proposition 4.2. All other rows in a return integral use the **same** integer $a$ and displacement $u$. A nonzero $P_iQ_i$ needs two further hits, whose centres may coincide. Keeping the negative term is essential.

## Reading guide

| Pages | Argument | Boundary |
| --- | --- | --- |
| 1–5 | [Random prefixes, surplus and variance](sections/halves.tex) | Requires the stated extraction inputs for the positive lower bound |
| 5–8 | [Signed average over actual returns](sections/returns.tex) | Equivalence before deletion, one-sided comparison after deletion |
| 8–13 | [Progression sampling, translated progressions and integer example](sections/progressions.tex) | The Poisson law holds simultaneously on all subtables of a typical sample from a long progression. The translated case has separate arithmetic assumptions |
| 13–17 | [Pairwise laws and an interval model](sections/models.tex) | Free fast schedules do not satisfy the equal-spacing requirement for integer speeds |
| 17–20 | [Separated coordinates](sections/auxiliary.tex) | Requires nonresonance and control of single-block representations |
| 20–24 | [Row-dependent periods](sections/periods.tex) | The two sufficient common-denominator conditions conflict on the target cuts under the stated historical inputs |
| 24–30 | [Frequency list](sections/spectrum.tex), [mixed term](sections/mixed.tex) and [relaxed weights](sections/weights.tex) | Linear multipliers do not imply linear reduced heights |
| 30–33 | [One Bernoulli sample](sections/sampling.tex) and [error scale](sections/stress.tex) | This experiment uses the entire table and no adaptive marking |
| 34 | [Checks, attribution and references](sections/closing.tex) | Review of individual derivations is internal |

## What the counterexamples show

- **Integer speeds, Example 7.3.** Low additive energy of the probe set and few low-height pairs across the table do not force a vanishing squared tail for raw Fourier multiplicities. For $K=1/4$ the normalized tail is at least $21/320$ in the limit for every fixed truncation. The signed discrepancy tends to zero. The same family has an explicit qualifying time.
- **Relaxed models, Examples 8.1–8.2.** Pair information alone can coexist with positive excess for every half. The interval model retains real slow speeds but drops equal spacing of fast returns. It is a different construction from Example 7.3.
- **Missing hypotheses, §§C.5 and D.1.** Arbitrary square-summable weights can overestimate a mixed term. A sparse-sampling error threshold can also fail without near coverage. Both examples have avoidance bounded away from zero.

None refutes H, the general conjecture or Question 4.3. The [review record](REVIEW.md) specifies the exact limits.

## Reproduce

Run from the repository root with CPython 3.11 or later. The default command uses only the standard library. For a fresh build add `--build` with Tectonic installed. It writes to `build/half-cuts/` and leaves the issued PDF untouched.

~~~sh
python -I -B -X utf8 supplements/half-cuts/verify.py
python -I -B -X utf8 supplements/half-cuts/verify.py --build
~~~

The [manifest](SHA256SUMS.txt) names files relative to this directory. The [base edition checks](../../REPRODUCIBILITY.md) cover the shared style and earlier materials. For citation give the author, title, supplement number, theorem or example, and Git revision. The [base text](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/tree/8d789ee11fa8f16db5ca26dd60f407477e5c295a) is pinned for references.
