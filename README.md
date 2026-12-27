# Arithmetic structure and height bounds in the Lonely Runner Conjecture

**Jiaxuan Ren** · University of California, Santa Barbara · Independent research · Research edition 2.0

**The general Lonely Runner Conjecture remains open in this project.** This edition studies which arithmetic patterns must occur if the intervals of bad times cover almost the entire circle. Its principal result limits reduced ratios of actual speeds. The written arguments have undergone internal, AI-assisted review. External peer review and formal verification are outstanding.

[**Research handoff and reading order**](RESEARCH_HANDOFF.md) · [Copy in English](RESEARCH_HANDOFF.md#english) · [Copy in Chinese](RESEARCH_HANDOFF.md#chinese) · [Open estimate, pp. 3–5](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/102d601f16685a45da2506a31eb2802794bfc272/supplements/research-update.tex#L121-L283)

**Supplement 2 · 26 December 2026 · LaTeX sources.** The [height paper](supplements/height/height.tex) gives a whole-table cutoff of $N^{2.16}$ using the relative logarithmic Jacobian inequality (J) and Dirichlet nonvanishing (G) in addition to earlier inputs. The [return-list theorem](supplements/returns/returns.tex) and [prime reduction](supplements/returns/prime-reduction.tex) do not use (J) or (G). The [seven-page guide](supplements/research-update.tex) asks how often a third runner returns at the same time as a specified pair. The [proposed upper bound of 0.0126](RESEARCH_HANDOFF.md#the-open-estimate) is open.

**Base edition 2.0 · exponent 2.856.** [**Four-page research summary**](research-summary/Jiaxuan_Ren_LRC_Research_Summary.pdf) · [**Full paper and proofs**](papers/main-paper.pdf) · [Proof guide](PROOF_DEPENDENCIES.md) · [Open problem](OPEN_PROBLEMS.md) · [Verification](VERIFICATION_STATUS.md)

**26 December 2026 · [Supplement 1](supplements/half-cuts/README.md)** — [Random Halves and Simultaneous Returns (PDF)](supplements/half-cuts/half-cuts.pdf). On a sequence extracted from a hypothetical failure of the half-table assertion H, one random ordering forces positive excess hits for every near-half prefix with exponentially small exceptional probability. The reverse estimate is open. [What the counterexamples refute](supplements/half-cuts/REVIEW.md#counterexamples-and-exclusions) · [Reproduce the checks](supplements/half-cuts/README.md#reproduce)

## The baseline in the original paper

Take $n$ distinct positive integer speeds $V$ relative to a stationary observer. Starting from the same point of the unit circle, can they all be at distance at least $1/(n+1)$ from the observer at a common time? Write $`\lVert x\rVert`$ for distance to the nearest integer.

For a separate integer parameter $`N\ge n`$, define

```math
G_N(V)=\mathrm{meas}\{t\in[0,1)\mid \lVert vt\rVert\gt 1/N\text{ for every }v\in V\},
\qquad L(u,v)=\frac{\max(u,v)}{\gcd(u,v)}.
```

**Theorem 1.2 in the manuscript.** There exist absolute constants $`c\gt 0`$ and $`N_0`$ such that for every integer $`N\ge N_0`$ and every such $V$ with $`n\le N`$,

```math
G_N(V)\lt c\quad\Longrightarrow\quad
\#\{(u,v)\in V^2\mid u\ne v,\ L(u,v)\lt N^{2.856}\}\ge cN^2.
```

Pairs are ordered. The original speeds may be arbitrarily large and may have a common divisor. The proof gives no effective value for $c$ or $`N_0`$. A counterexample at sufficiently large $n$ would have to obey this restriction with $N=n+1$.

The gain from $2.93832$ to $2.856$ reduces the pair-height cutoff by a factor $`N^{0.08232}`$ for the whole table. It gives no direct improvement to the universal lower bound on the distance. For example, $`V=\{1,\ldots,N-1\}`$ has $`G_N(V)=0`$ and still meets the conjectured bound at $`t=1/N`$.

## Read the research

| Question | Document | Pages | Source |
| --- | --- | ---: | --- |
| What are the result and the outstanding issue? | [Research summary](research-summary/Jiaxuan_Ren_LRC_Research_Summary.pdf) | 4 | [TeX](research-summary/Jiaxuan_Ren_LRC_Research_Summary.tex) |
| Where is the full proof? | [Arithmetic structure and height bounds](papers/main-paper.pdf) | 342 | [TeX](papers/main-paper.tex) · [Sections](proofs/main-theorem/) |
| What came from arithmetic tensor geometry? | [First-order information and joint estimates](papers/arithmetic-methods.pdf) | 30 | [TeX](papers/arithmetic-methods.tex) |
| What can one sparse sample tell us? | [Sparse sampling of minimal near covers](papers/sparse-sampling.pdf) | 8 | [TeX](papers/sparse-sampling.tex) |
| What happens on the holes of the complementary rows? | [Random halves and simultaneous returns](supplements/half-cuts/half-cuts.pdf) | 34 | [TeX](supplements/half-cuts/half-cuts.tex) · [Review](supplements/half-cuts/REVIEW.md) |
| Which tools work independently? | [Auxiliary arithmetic and analytic tools](papers/auxiliary-tools.pdf) | 27 | [TeX](papers/auxiliary-tools.tex) |
| Which signed estimate would suffice? | [A residual discrepancy problem](open-problems/residual-discrepancy.pdf) | 58 | [TeX](open-problems/residual-discrepancy.tex) |
| Where do the known approaches lose information? | [Current bottlenecks](open-problems/current-bottlenecks.pdf) | 27 | [TeX](open-problems/current-bottlenecks.tex) |
| What was automated and how was it checked? | [AI-assisted mathematical research](methodology/multi-agent-research.pdf) | 14 | [TeX](methodology/multi-agent-research.tex) |

For a first reading of the base edition, start with pp. 5–8 of the main paper. Read the assembly of the proof on pp. 299–300, then examine the three inputs in §§11, 30 and 37. The exact constants, intermediate assumptions and relevant sources are in the [proof guide](PROOF_DEPENDENCIES.md).

## How the arithmetic argument works

OpenAI's [Family 385 manuscripts](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676) suggested asking what first-order arithmetic information survives a loss of rank. Here the points are rational and come from the speeds themselves. Evaluating the quotient after removing a primitive linear factor gives a nonzero integer at a simple root. It bounds the same local divisibility that the determinant argument forces from below.

![Dashed arrow from conceptual inspiration at left, solid implications from classical polynomial division and determinant estimates to a joint bound with four rows followed by five](figures/arithmetic-method-transfer/route.png)

The dashed arrow records inspiration. The proof uses no Family 385 theorem, ABC inequality or conjectural Vojta estimate. It does use substantial results on sets of integers, homogeneous dynamics and uniformity. See the [technical comparison](papers/arithmetic-methods.pdf), [version and page checks](references/arithmetic-sources.md), [external inputs](EXTERNAL_DEPENDENCIES.md) and [TikZ source](figures/arithmetic-method-transfer/route.tex).

## Earlier approaches to the half-table and sampling problems

**Random halves.** At half size, the expected excess over the cuts is determined up to $O(1/N)$ by a signed average over actual integer returns. After removing nearby ratios separately for each probe, an upper estimate for the remaining simultaneous hits would suffice to rule out failure of H. Its sign is unknown. The integer example refutes a raw Fourier multiplicity bound. The positive excess for every half in the interval example uses fast returns with unrestricted spacing. Neither refutes H or the conjecture. [Open estimate](supplements/half-cuts/README.md#the-missing-estimate) · [Proof and scopes](supplements/half-cuts/REVIEW.md)

**Actual endpoints.** Can the same positive density of pairs be forced inside every prescribed half at height $KN$? Failure would force a signed bias of order $N$ on a finite list of tests at actual endpoints of time intervals. One suitable cut with simultaneous $o(N)$ bounds on this list, along a subsequence of each candidate sequence, would contradict that conclusion. The relevant Fourier multipliers are already between $dN$ and $CN$. Controlling those multipliers leaves the speed ratios undetermined. [Exact question](OPEN_PROBLEMS.md) · [Reduction](open-problems/residual-discrepancy.pdf)

**Sparse sampling.** In a minimal near cover, a suitably marked part of a random sample of vanishing density limits all but $o(N)$ speeds to a list of size $`N^{1+o(1)}`$. The marking may depend on the whole table. Under an additional cross-pair sparsity hypothesis, a second statement forces simultaneous correlations after removing nearby partners separately for each probe. The adaptive choice of the marking is a central issue in any proposed cancellation estimate. [Short proof](papers/sparse-sampling.pdf)

## Check or continue the work

- [Research handoff](RESEARCH_HANDOFF.md) · [Notation](NOTATION.md) · [Bottlenecks](CURRENT_BOTTLENECKS.md) · [Counterexamples and failed approaches](FAILED_APPROACHES.md)
- [Theorem index](THEOREM_INDEX.md) · [Core statements](data/core-results.json) · [Historical data](data/README.md) · [Graph of 537 records](figures/proof-dependency-graph/README.md)
- [Internal reviews](verification/independent-audits/README.md) · [Counterexample tests](verification/counterexamples/audit.md) · [Finite checks](verification/README.md) · [Reproduction instructions](REPRODUCIBILITY.md)
- [Literature review and comparisons](references/literature-review.md) · [Related AI mathematics](references/ai-mathematics.md) · [Bibliography](references/bibliography.bib)
- [Edition changes](CHANGELOG.md) · [File inventory](RELEASE_FILES.md) · [SHA-256](SHA256SUMS-v2.txt)

Use CPython 3.11 or later with assertions enabled for the base catalogue and finite checks through Supplement 1. [Supplement 2 has separate source and compilation instructions](REPRODUCIBILITY.md#supplement-2).

~~~sh
python -I -B -X utf8 verification/replay.py current
python -I -B -X utf8 data/check_catalogue.py
python -I -B -X utf8 supplements/half-cuts/verify.py
~~~

## Previous edition, citation and acknowledgements

The [first edition and its build and verification instructions](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/README.md) remain available, including the [collected studies](Lonely-Runner-Black-and-White.pdf) and [original check suites](checks/README.md). Several early numerical distance bounds have been matched or exceeded in other manuscripts. We make no current record claim.

Please cite Jiaxuan Ren, *Arithmetic Structure and Height Bounds in the Lonely Runner Conjecture*, research edition 2.0, 2026, and give the paper name, theorem or section and Git revision used. [BibTeX](CITATION.bib) · [Citation metadata](CITATION.cff). The existing [license text](LICENSE.md) identifies the first edition. This update adds no new licensing terms.

The author thanks the researchers who made their papers, proofs and computational material available. OpenAI models and multiple AI agents contributed extensively to discovery, derivations, criticism, programming and writing. The [case study](methodology/multi-agent-research.pdf) describes that work and its limitations. This is independent research. No funding, review or endorsement by UCSB or OpenAI is implied.

