# Dependencies on other mathematical work

**Scope.** The main paper supplies the project-specific proofs, including the earlier overlap and triple estimates. Published results and results in research preprints are used as cited. An internal check of the statement and its applicability is distinct from an independent proof of an external source.

[Source statements, page numbers and checks of the hypotheses](references/external-inputs.md) · [Bibliography](references/bibliography.bib) · [Proof guide](PROOF_DEPENDENCIES.md)

## Supplement 2

The [height paper, §1](supplements/height/height.tex) states which earlier inputs are retained in the passage to unrestricted speeds. The [relative logarithmic Jacobian inequality (J)](supplements/height/height-jacobian.tex) from OpenAI Family 383 enters the range $b>35/16$. At $b=54/25$ the proof also uses [nonvanishing for Dirichlet functions (G)](supplements/height/character-sums.tex) from Family 384. The proof does not invoke ABC, BSD or a main theorem of Family 385. See [§25](supplements/height/height-transfer.tex) for the whole-table deduction and [§26](supplements/height/height-transfer-axis.tex) for a separate, additional hypothesis.

The [return-list paper](supplements/returns/returns.tex) uses prior project results and a bilinear estimate of Duke, Friedlander and Iwaniec. Neither that paper nor [prime reduction](supplements/returns/prime-reduction.tex) needs (J) or (G). Other supplementary papers state their own inputs. See the [guide, pp. 6–7](supplements/research-update.tex#L286-L385).

## Supplement 1

The [new proof chain](supplements/half-cuts/REVIEW.md#main-proof-chain) imports the extraction, retained first moment and shortening estimates of the endpoint paper. Appendix C also uses its selected-pair factorisation and Theorem 13.1, including the variance estimate of Koukoulopoulos, Maynard and Yang. The obstruction in Appendix B uses three earlier project statements as explicit inputs. The independent results on progression samples do not assume a failure of H. The supplement uses no new AI manuscript as a theorem.

## Where another result is needed

| Part of the argument | Input | What needs to be checked |
| --- | --- | --- |
| Main paper §§2–11 | The strict-measure consequence in §8 of [Hu and Jing](https://arxiv.org/abs/2610.23790v1), and the two earlier project arguments reproduced in Appendices A and B | A single time of large separation would not supply the uniform positive measure. Use distinct rows when invoking the triple estimate. |
| §§12–23 | Homogeneous dynamics, including Mozes–Shah, Einsiedler–Lindenstrauss and Ratner, and the primitive approximation estimate of Koukoulopoulos–Maynard–Yang | Check each limiting measure at fixed levels, the acting groups, the primitivity of the numerators and the size restrictions on the functions. |
| §§16–23 | Mal'cev coordinates, Green–Tao tools and the Green–Tao–Ziegler inverse theorem | Complexity is fixed before taking limits. The proof treats small-dimensional exceptional cases separately. |
| §§24–29 | Sumset estimates, the inverse theory of additive energy, Petridis and Green–Ruzsa | Extract with fixed parameters. The proofs include the additional steps to control integer representations and bounded-dimension boxes. |
| §§31–37 | Polynomial elimination and point counting, including the form of Slavov used in §35 | Verify good reduction of the variety, keep the lift test at each point and count actual column labels. A modular solution alone need not be an actual zero. |

The [detailed audit](references/external-inputs.md) gives the exact local labels and explains which estimates are proved in the article using methods of earlier authors. The [monograph](papers/main-paper.pdf) includes bibliographies at the places where results are used. The [reading review](references/literature-review.md) separates claims about universal distance, height, relations and restricted speed families.

## Methods considered and their limits

The [arithmetic source report](references/arithmetic-sources.md) identifies the versions, page locations and subsequent revision checks for four manuscripts from [OpenAI Family 385](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676) and three earlier sources. The main correspondence is a question about how one can retain first-order information when rank is lost. The project uses a primitive linear factor at an actual rational zero. Its estimates are proved directly using divisibility and determinants. It does not use a comparison theorem for a lifted algebraic point.

- The **whole-table exponent $2.856$** has no input from ABC, any Family 385 theorem or the additional Vojta-type hypothesis called D1 in the history. The substantial inputs in the table still apply.
- The **conditional narrow-interval estimate** in the arithmetic report inherits the hypotheses and the status of its spectral input. It has no role in the main contradiction.
- The historical whole-table route to an unspecified exponent below $5/2$ invokes D1. A separate unconditional argument treating selected structured backgrounds keeps explicit extra hypotheses. See the [scope audit](verification/independent-audits/12-scopes/audit.md).
- The **sampling theorems** have short elementary proofs under their stated assumptions. Applying them to failure of H requires the [residual extraction](open-problems/residual-discrepancy.pdf).
- The [AI mathematics survey](references/ai-mathematics.md) distinguishes statements, reported formal checks, external proofs, adaptations and attempts that did not produce an applicable bound. No external Lean verification transfers to this project.

These links identify other authors' work. Their papers and proof repositories are not bundled here. We have made no claim of priority from failure to locate an identical statement.

