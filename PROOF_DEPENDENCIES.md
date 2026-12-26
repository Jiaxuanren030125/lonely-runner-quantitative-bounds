# Proof of the reduced pair-height theorem

[Main paper](papers/main-paper.pdf) · [Full source](papers/main-paper.tex) · [Internal reviews](verification/independent-audits/README.md) · [Inputs from the literature](EXTERNAL_DEPENDENCIES.md) · [Notation](NOTATION.md)

## Where Supplement 1 enters

The [new argument](supplements/half-cuts/REVIEW.md#main-proof-chain) starts from the extraction in Proposition 4.3 of the endpoint paper. The first-moment and shortening inputs give a positive surplus, then sampling and concentration give Theorem 1.2 of the supplement. Theorem 4.1 and Proposition 4.2 convert this to a necessary sign constraint. The opposite estimate in Question 4.3 is open. No step of the original pair-height theorem below uses the supplement.

## A short route through 342 pages

The main statement is **Theorem 1.2**, p. 5. Read **§38**, pp. 299–300, for the final assembly. It uses exactly three interfaces described below. Numbered proof components are included in the TeX driver. Statements, proofs and bibliographies are present in the PDF. Historical research notes are unnecessary for this argument.

~~~mermaid
flowchart TD
  A["Appendices A and B · pair and triple estimates"] --> B["§§2–7 · direction comparison"]
  B --> C["§§8–11 · actual polynomial-height subset"]
  C --> D["§§12–24 · structured part and common-time first moment"]
  C --> E["§§25–29 · subpower coefficients"]
  D --> F["§30 · weighted triple extraction"]
  E --> F
  F --> G["§§31–32 · array and exceptional columns"]
  G --> I["§37 · four rows, then five"]
  H["§§33–36 · projections, divisibility and rank"] --> I
  C --> J["§38 · contradiction proving Theorem 1.2"]
  F --> J
  I --> J
~~~

The diagram shows the flow of the proof by contradiction. For instance, the exclusion in §37 is independently stated for weighted triples. The arrow from §30 indicates how this input is supplied. A [TikZ diagram](figures/proof-dependency-graph/main.tex) is printed in the monograph. The [historical graph](figures/proof-dependency-graph/README.md) records uses in earlier work, including alternative arguments.

### 1. Obtain an actual bounded-height subtable

Negation gives increasingly large $N$ with $`G_N(V)\to0`$ and $`P_{2.856}(V)=o(N^2)`$. Each of these two errors can be made smaller than the same prescribed number after normalizing the second by $`N^2`$. This is how one absolute constant can be used twice.

[Theorem 11.1 and Corollary 11.2](proofs/main-theorem/10-representative.tex), p. 93, supply actual subsets, on a subsequence, that are still near covers, have height at most $`N^C`$ after common division, and are minimal under proportional deletion. The proof starts with the direction comparison in §§2–7, then uses weighted integer relations, sparse avoidance and transfer in §§8–10. The map on time associated to common division preserves Haar measure. Every pair still comes from the original table and has its original reduced height. The small pair count survives. There is no upper bound on the input speeds.

[Reviews of supporting studies](verification/independent-audits/00-supporting-studies/audit.md) · [Direction](verification/independent-audits/01-direction/audit.md) · [Extraction](verification/independent-audits/02-height-extraction/audit.md)

### 2. Turn small avoidance into simultaneous triples

[Proposition 30.1](proofs/main-theorem/29-common-time-triples.tex), p. 248, uses the polynomial height, minimality, near coverage and sparse pair count together. Sections 12–24 transfer a retained first moment against a structured background. At each common rational centre one retains the least speed **before** changing radii. This operation is specific to that estimate. A first moment against an event does not give independence of all hit indicators. Sections 25–29 control the contribution of subpower coefficients.

After taking a subsequence, there is one full-support primitive relation $h$ per selected ordered triple of distinct speeds. All three pair heights are at least $`N^{2.856}`$ and $`N^\kappa\le\lVert h\rVert_\infty\le10^5N`$ for fixed $`\kappa\gt 0`$. Nonnegative weights have integrated total at least $1/8000$. At each time, fixing any two positions and speeds leaves completion weight at most $9$. On the support there are three distinct rational centres, three simultaneous hits, and both exact relations

```math
h\cdot(v_1,v_2,v_3)=0,\qquad h\cdot(m_1,m_2,m_3)=0
```

for the nearest integers at that time. A relation on the speeds alone would be insufficient.

[Structured moment](verification/independent-audits/03-structured-moment/audit.md) · [Common time](verification/independent-audits/04-common-time/audit.md) · [Extraction](verification/independent-audits/05-triple-extraction/audit.md) · [Independent scalar check](verification/independent-audits/06-scalar-check/audit.md)

### 3. Exclude the resulting mass

[Theorem 37.1](proofs/main-theorem/36-forcing-equations.tex), p. 293, only needs **one** pair per triple of height at least $`N^{2.856-o(1)}`$, coefficient norm at most $`N^{1+o(1)}`$, and pointwise completion bound $`N^{o(1)}`$, along with the lower norm bound, polynomial height and simultaneous conditions. The conclusion excludes even integrated mass $`N^{-o(1)}`$. These requirements follow from the previous step.

Sections 31–32 recover original column labels and control exceptional choices. Sections 33–36 bound projections, account for the rank lost on a hypersurface and exclude the relevant equations on at most four coordinates. Section 37 uses two separate selections.

| Selection | Separate degree caps | Homogeneous degree | Monomial count | Role |
| --- | --- | ---: | ---: | --- |
| Four rows | $(1000,1000,600,600)$ | 1600 | 289,201,801 | Forces $`\lambda\lt 3/1000`$ for the remaining exponent class. |
| Five rows, chosen afresh | $(16,16,8,8,8)$ | 28 | 9,753 | Forces an equation whose lower divisibility bound exceeds the derivative bound. |

Here $`\lVert h\rVert_\infty=N^{1-\lambda+o(1)}`$ in the selected class. On the second selection, with the notation of §37, the lower bound for $`(J_F-\gamma)/M`$ is $614632/510000$ and the upper bound is $6/5$. Their difference is $`329/63750\gt 0`$. The upper bound uses the actual rational root, a nonzero derivative in a selected coordinate, and columns in the specified common projective classes. The lower bound uses the complete allowed section after accounting for multiples of the equation. The same equation and the same labels are needed on both sides.

[Weighted graph](verification/independent-audits/07-weighted-graph/audit.md) · [Four rows](verification/independent-audits/08-four-rows/audit.md) · [Five rows](verification/independent-audits/09-five-rows/audit.md) · [Arithmetic audit](verification/independent-audits/13-arithmetic/audit.md) · [Exact calculations](verification/computational-certificates/determinants/)

## Independent branches

- The [arithmetic report](papers/arithmetic-methods.pdf) explains local content, root specialization and the limits of external comparisons. The conditional spectral extension has no arrow into Theorem 1.2.
- The [discrepancy report](open-problems/residual-discrepancy.pdf) explicitly recalls the upstream results it needs. Failure of H supplies a minimal configuration. Its signed endpoint conclusions are necessary conditions. No cancellation conjecture enters the proof above.
- The [sampling paper](papers/sparse-sampling.pdf) starts with a deletion hypothesis and uses elementary probability, interpolation and a Fourier estimate. The second theorem adds sparsity of the cross pairs. Application to a failure of H imports the extracted configuration. The sampling theorems themselves do not assume the pair-height theorem.
- Main-paper §39 describes the earlier bounds with their original assumptions. Section 40 explains verification and limitations. Neither is a prerequisite for §38. Appendix A starts on p. 316 and Appendix B on p. 325.

[Complete source map](proofs/main-theorem/README.md) · [Machine-readable interfaces](data/core-results.json) · [Scope review](verification/independent-audits/12-scopes/audit.md)

