# Verification status

**Research edition 2.0 · 17 December 2026 UTC**  
**The general Lonely Runner Conjecture and the half-table assertion H remain open in this project.**

The principal claim is a **written research proof with internal AI-assisted review**. Separate agents examined overlapping parts of the argument and tried to falsify the interfaces. They were part of the same project. Internal review can miss a shared error. No result here is represented as externally peer-reviewed, accepted for publication or checked in Lean. Formal results from other projects have their own scopes.

[Proof guide](PROOF_DEPENDENCIES.md) · [17 internal reports](verification/independent-audits/README.md) · [Reproduction](REPRODUCIBILITY.md) · [Evidence register](data/evidence-register.md)

## Supplement 2 · 26 December 2026 UTC

The [reading order and handoff](RESEARCH_HANDOFF.md) distinguish the height result using (J) and (G), the return-list comparison and the open estimate. The [guide, p. 7](supplements/research-update.tex#L339-L385) identifies which arguments to recheck. The 17 reports for the base edition predate this supplement. Verification of an external theorem cannot certify its application to these speeds. The [lattice-union example](supplements/returns/union-example.tex) leaves the near-cover question open.

## Supplement 1 · 26 December 2026 UTC

[Review by argument](supplements/half-cuts/REVIEW.md) · [Counterexample scopes](supplements/half-cuts/REVIEW.md#counterexamples-and-exclusions) · [Supplement reproduction](REPRODUCIBILITY.md#supplement-1)

The [new paper](supplements/half-cuts/half-cuts.pdf) gives a necessary condition on the sequences extracted from a putative failure of H. The derivations underwent separate internal checks under the stated inputs. The sign in Question 4.3 remains unproved. Example 7.3 refutes a squared-tail inference for genuine integer speeds. Example 8.2 removes the equal-spacing requirement on fast returns. Neither provides a counterexample to H or LRC.

All five finite replays passed. The 34 supplement pages were rendered and visually examined. A separate build reproduced the text on every page. The issued PDF has 145 resolved internal link annotations with all fonts embedded. The [supplement manifest](supplements/half-cuts/SHA256SUMS.txt) is separate from the eight-document inventory below.

## Findings by claim in the base edition

| Claim | Status in this edition | Review boundary |
| --- | --- | --- |
| Whole-table pair height below $`N^{2.856}`$ | Theorem 1.2 with proof in §§2–38 and supporting appendices. The assembled inputs pass the internal reviews. | Absolute but ineffective constants. External mathematical inputs remain necessary. Neither a linear cutoff nor a designated half follows. |
| Polynomial-height extraction | Theorem 11.1 and Corollary 11.2. Written proof with [independent check](verification/independent-audits/02-height-extraction/audit.md). | The subset has a common scaling. Subsets retain the original radius denominator. No initial speed cap is assumed. |
| First moment and simultaneous triples | Written proofs, with [dynamical](verification/independent-audits/04-common-time/audit.md), [structural](verification/independent-audits/03-structured-moment/audit.md) and [triple](verification/independent-audits/05-triple-extraction/audit.md) checks. | A first moment with a structured background does not yield general statistical independence. The [separate scalar argument](verification/independent-audits/06-scalar-check/audit.md) is an additional check. |
| Four and five rows | [Array](verification/independent-audits/07-weighted-graph/audit.md), [four-row](verification/independent-audits/08-four-rows/audit.md) and [five-row](verification/independent-audits/09-five-rows/audit.md) reconstructions plus exact arithmetic. | The bounds apply to original labels and allow a fresh selection. The arithmetic checks alone do not prove the geometry. |
| First-order information | The [arithmetic review](verification/independent-audits/13-arithmetic/audit.md) supports the rational-root and quotient arguments under the specified conditions. | The additional spectral application remains conditional. No ABC, Family 385 theorem or D1 enters the proof of Theorem 1.2. |
| Endpoint discrepancy | The [independent report](verification/independent-audits/10-discrepancy/audit.md) supports the necessary conditions, with the structural inputs stated there. | The simultaneous $o(N)$ estimate for one suitable cut, and the related power saving for a random block, are both open. |
| Sparse sampling | [Theorems 1.1 and 1.2](papers/sparse-sampling.pdf) and counting corollary checked in a [separate review](verification/independent-audits/11-sampling/audit.md). | The marking may use the whole table, and the second result assumes cross-pair sparsity. A list-size bound permits arbitrarily large entries. |
| Earlier work and comparisons | [Historical review](verification/independent-audits/12-scopes/audit.md), [auxiliary tools](verification/independent-audits/14-auxiliary/audit.md), [literature](references/literature-review.md). | Originality has not been established. Other manuscripts report improvements on several earlier distance bounds. Their external claims and formal checks are recorded separately. |

## Corrections and adversarial checks

1. **Projective class.** A preliminary statement in the arithmetic report omitted a hypothesis present in the main proof. Lemma 9.1 and Proposition 10.1 now specify the common projective class at the primes dividing $q$. A root in another class can violate the divisibility claim. The report includes an example and the revised statements were checked again.
2. **Shared interpolation point.** A probability good for one polynomial need not be good for the whole batch. Lemma 3.2 of the sampling paper now uses $`m=\lceil 8r\log(80/u)\rceil`$ with the common threshold $u$. The [audit](verification/independent-audits/11-sampling/audit.md) explains the failed inference and the repaired step.
3. **Counting generators.** In the two-generator statement discussed in §39.3, a translation counts toward the total. The earlier formulation could have been read as permitting a third independent generator. The [scope review](verification/independent-audits/12-scopes/audit.md) also separates complement sizes, energy alternatives and conditional exponents.
4. **Counting columns.** In the final five-row selection one must exclude an equation on four of the five coordinates at the smaller column count available there. The [four-row report](verification/independent-audits/08-four-rows/audit.md) checks this point explicitly. It would be invalid to import the larger count from the first selection.
5. **Small denominators.** With $N=n=4$, the actual speeds $`\{1,53,54,55\}`$ give $`G_4=P_{2.856}=0`$. This refutes extending the whole-table result to every $`N\ge4`$. The original distance question for these speeds has denominator five. The [stress test](verification/counterexamples/audit.md) and [translation audit](verification/independent-audits/15-translation/audit.md) report their distinct scopes.
6. **Exposure and sign.** A four-speed example in the [historical sampling suite](verification/historical/sampling/README.md) reverses a sign after independent thinning. It rules out a sign-preservation shortcut. The perturbed sampling theorem gives a statement about the magnitude and uses a different experiment.

## Finite computation, typesetting and history

- The [current replay](verification/README.md) matched the expected output of 31 programs. All 29 selected historical checks passed. The 590,502 tested inputs in the stress search have precisely specified finite domains. They cannot establish a theorem for unrestricted large $N$.
- The seven [first-edition suites](REPRODUCIBILITY.md#first-edition-and-archived-studies) were also rerun separately with `checks/run.py all --jobs 3`. All seven passed their finite checks, including the height calculations. This additional replay does not establish the new asymptotic theorem.
- All eight new PDFs were compiled from LaTeX, rendered and visually examined page by page across the review team, including reinspection of changed pages. Rebuilding from a separate source copy gave identical extracted text on all 510 pages. The check found 2,348 resolved internal PDF links and 154 external link annotations. The [inventory](verification/pdf-inventory.json) gives page counts, per-document link counts, embedded font counts and checksums. The external count is a count of annotations, not a claim about permanent web availability.
- The [catalogue](THEOREM_INDEX.md) covers all 483 numbered results and 54 selected companions. Links, field consistency, graph order and the reproducibility of the public extracts were checked. These 537 records include refutations, bounded computations, questions, conditional arguments and different versions of related claims. This release does not assert a fresh line-by-line proof of every historical entry.
- External theorem hypotheses are traced in the [input audit](references/external-inputs.md). The [arithmetic sources](references/arithmetic-sources.md) identify the versions used. The project has not independently rebuilt external proof developments or certified every outside manuscript.

## What would most benefit from outside review

The most delicate links are the passage from finite tests to a common-time retained moment, the count of actual columns after the auxiliary modulus is removed, and the use of the same equation in both local and archimedean bounds. A discrepancy at these links would require reassessing the whole-table claim. For a smaller independent review, start with the short sampling paper.

