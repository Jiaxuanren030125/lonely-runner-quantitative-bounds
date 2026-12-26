# Research handoff

**Edition 2.0 with Supplement 1 · 26 December 2026 UTC · Jiaxuan Ren**

The general Lonely Runner Conjecture is unresolved in this project. The latest work asks how the actual simultaneous returns of several rows affect the excess on holes of the complementary table. [Read the new result and open estimate](supplements/half-cuts/README.md).

## Choose an entry point

| Goal | First reading | Independent check |
| --- | --- | --- |
| Understand the question quickly | [Four-page summary](research-summary/Jiaxuan_Ren_LRC_Research_Summary.pdf) | [Scope check](verification/independent-audits/16-summary/audit.md) |
| Check the new necessary condition | [Supplement 1](supplements/half-cuts/half-cuts.pdf), pp. 1–8 | [Review and exclusions](supplements/half-cuts/REVIEW.md) and [five exact checks](supplements/half-cuts/verify.py) |
| Check the central structural result | [Monograph](papers/main-paper.pdf), pp. 5–8 and 299–300, then [three proof inputs](PROOF_DEPENDENCIES.md) | [Review directory](verification/independent-audits/README.md) and [external hypotheses](references/external-inputs.md) |
| Review a short independent result | [Sparse sampling](papers/sparse-sampling.pdf), Theorems 1.1 and 1.2 | [Interpolation and sampling audit](verification/independent-audits/11-sampling/audit.md) |
| Work on the main remaining problem | [Endpoint tests](OPEN_PROBLEMS.md) and [full paper](open-problems/residual-discrepancy.pdf), §§1, 11, 12, 15 | [Endpoint audit](verification/independent-audits/10-discrepancy/audit.md) |
| Examine an arithmetic argument | [First-order information](papers/arithmetic-methods.pdf), §§9–13 | [Source audit](references/arithmetic-sources.md) and [arithmetic check](verification/independent-audits/13-arithmetic/audit.md) |
| Find a prior construction | [History](THEOREM_INDEX.md), [evidence register](data/evidence-register.md) and [counterexamples](FAILED_APPROACHES.md) | [Literature comparisons](references/literature-review.md) |

## What a successor should test first

The most direct new target is [Question 4.3](supplements/half-cuts/README.md#the-missing-estimate). Start with the fixed sampling fraction determined by the extracted residual group. Compute the joint hits using the same actual return label and displacement for every row, retain their full multiplicities and subtract the time mean. Control the sign after deleting the nearby ratios separately for each probe. The two additional hits need not be at different centres. An estimate for raw frequency multiplicities alone cannot be assumed, as [Example 7.3](supplements/half-cuts/REVIEW.md#integer-speeds-and-large-raw-multiplicity) shows.

### Other approaches in the base edition

An economical first project is to rederive the sampling argument from its deletion hypothesis. The same interpolation parameter must work for an entire batch. Then ask whether the necessary simultaneous bias can be ruled out **for all markings of a single random sample** with positive probability. A saving for a predetermined marking, or for most markings, does not suffice.

For work directly on the residual obstruction, freeze the signed endpoint records before sampling any blockers. A fixed power saving for the first randomly perturbed block with probability bounded away from zero along a subsequence of each potential failure would contradict Theorem 15.3. This is a question about the original common times and the original integer labels. A successful estimate on a surrogate model needs a comparison preserving the sign and size of the statistic. The related whole-table sample uses a different probability space.

A useful outside review would concentrate on the transfer in §§12–24 and the simultaneous use of the original modulus and the auxiliary modulus in §§34–37 of the monograph. Keep the same columns when applying the upper and lower divisibility estimates. The independent reports document what was checked and where another theorem is used.

## Reading the archive

1. Use the [notation guide](NOTATION.md) to translate between the speed count and the radius denominator. The first edition's study H is a bounded-height study. The current assertion H is a different problem.
2. Start with [current interfaces](data/core-results.json). The [historical database](data/research-dependencies.json) contains all 483 numbered records and 54 selected companions through R019. A dependency can concern just one part of an older record. The data include 1,198 such directed uses. A heading in the archive is not a certification level.
3. Use [verification status](VERIFICATION_STATUS.md) and [reproduction instructions](REPRODUCIBILITY.md) before relying on a numerical bound. The [earlier edition](Lonely-Runner-Black-and-White.pdf) is preserved as published. The current papers specify the versions they use.
4. When reporting a change, identify the document, theorem, hypothesis, proof step and smallest examples you checked. State whether the issue changes the main conclusion or only a stronger suggested extension.

The programme can be changed freely. No part of the handoff presupposes that the determinant method or the proposed probabilistic approach will settle the conjecture.

