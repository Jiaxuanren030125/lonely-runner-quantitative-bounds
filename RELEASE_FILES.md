# Research edition 2.0 file inventory

**Supplement 2, 26 December 2026.** The [guide](supplements/research-update.tex), 40 [height sources](supplements/height/) and 24 [return sources](supplements/returns/) comprise 65 LaTeX files with 19 compilation entry points. See the [fixed tree](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/tree/102d601f16685a45da2506a31eb2802794bfc272/supplements), [source checks](REPRODUCIBILITY.md#supplement-2) and [research handoff](RESEARCH_HANDOFF.md). The 65 files are outside the base manifest.

**Supplement 1, 26 December 2026.** The [supplement directory](supplements/half-cuts/README.md) contains 22 files named in its [own manifest](supplements/half-cuts/SHA256SUMS.txt) and that manifest itself. It is additional to the original file list below. The base manifest reflects updated documentation. The [initial 2.0 inventory and checksums](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/tree/8d789ee11fa8f16db5ca26dd60f407477e5c295a) remain available.

## Base edition of 17 December 2026

This list covers **222 files** in the update. Of these, 219 are additions. The updated files are the landing page and the two citation records. All other files of the [previous revision](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/tree/1e0dd558a77ad718ff046ba786ff756b3c0e71a8) are preserved.

See the [SHA-256 manifest](SHA256SUMS-v2.txt) and [reproduction guide](REPRODUCIBILITY.md). The manifest covers this inventory and every listed file except itself. Each published PDF includes its own mathematical scope.

| Group | Files |
| --- | ---: |
| [Root](#root) | 17 |
| [data](#data) | 36 |
| [figures](#figures) | 13 |
| [methodology](#methodology) | 2 |
| [open-problems](#open-problems) | 4 |
| [papers](#papers) | 8 |
| [proofs](#proofs) | 40 |
| [references](#references) | 5 |
| [research-summary](#research-summary) | 2 |
| [typesetting](#typesetting) | 1 |
| [verification](#verification) | 94 |

## Root

- [CHANGELOG.md](CHANGELOG.md)
- [CITATION.bib](CITATION.bib)
- [CITATION.cff](CITATION.cff)
- [CURRENT_BOTTLENECKS.md](CURRENT_BOTTLENECKS.md)
- [EXTERNAL_DEPENDENCIES.md](EXTERNAL_DEPENDENCIES.md)
- [FAILED_APPROACHES.md](FAILED_APPROACHES.md)
- [NOTATION.md](NOTATION.md)
- [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md)
- [PROOF_DEPENDENCIES.md](PROOF_DEPENDENCIES.md)
- [README.md](README.md)
- [RELEASE_FILES.md](RELEASE_FILES.md)
- [REPRODUCIBILITY.md](REPRODUCIBILITY.md)
- [RESEARCH_HANDOFF.md](RESEARCH_HANDOFF.md)
- [SHA256SUMS-v2.txt](SHA256SUMS-v2.txt)
- [THEOREM_INDEX.md](THEOREM_INDEX.md)
- [VERIFICATION_STATUS.md](VERIFICATION_STATUS.md)
- [build_edition.py](build_edition.py)

## data

- [data/README.md](data/README.md)
- [data/catalogue/README.md](data/catalogue/README.md)
- [data/catalogue/r000-r003.md](data/catalogue/r000-r003.md)
- [data/catalogue/r004-a.md](data/catalogue/r004-a.md)
- [data/catalogue/r004-b.md](data/catalogue/r004-b.md)
- [data/catalogue/r004-c.md](data/catalogue/r004-c.md)
- [data/catalogue/r004-d.md](data/catalogue/r004-d.md)
- [data/catalogue/r004-e.md](data/catalogue/r004-e.md)
- [data/catalogue/r004-f.md](data/catalogue/r004-f.md)
- [data/catalogue/r004-g.md](data/catalogue/r004-g.md)
- [data/catalogue/r004-h.md](data/catalogue/r004-h.md)
- [data/catalogue/r005.md](data/catalogue/r005.md)
- [data/catalogue/r006.md](data/catalogue/r006.md)
- [data/catalogue/r007.md](data/catalogue/r007.md)
- [data/catalogue/r008-a.md](data/catalogue/r008-a.md)
- [data/catalogue/r008-b.md](data/catalogue/r008-b.md)
- [data/catalogue/r009.md](data/catalogue/r009.md)
- [data/catalogue/r010-plus.md](data/catalogue/r010-plus.md)
- [data/catalogue/r010.md](data/catalogue/r010.md)
- [data/catalogue/r011.md](data/catalogue/r011.md)
- [data/catalogue/r012.md](data/catalogue/r012.md)
- [data/catalogue/r013.md](data/catalogue/r013.md)
- [data/catalogue/r014.md](data/catalogue/r014.md)
- [data/catalogue/r015.md](data/catalogue/r015.md)
- [data/catalogue/r016-supplements.md](data/catalogue/r016-supplements.md)
- [data/catalogue/r016.md](data/catalogue/r016.md)
- [data/catalogue/r017.md](data/catalogue/r017.md)
- [data/catalogue/r018-supplement.md](data/catalogue/r018-supplement.md)
- [data/catalogue/r018.md](data/catalogue/r018.md)
- [data/catalogue/r019.md](data/catalogue/r019.md)
- [data/check_catalogue.py](data/check_catalogue.py)
- [data/core-results.json](data/core-results.json)
- [data/evidence-register.md](data/evidence-register.md)
- [data/historical-locators.csv](data/historical-locators.csv)
- [data/research-dependencies.json](data/research-dependencies.json)
- [data/theorem-index.csv](data/theorem-index.csv)

## figures

- [figures/arithmetic-method-transfer/four-five.tex](figures/arithmetic-method-transfer/four-five.tex)
- [figures/arithmetic-method-transfer/root.tex](figures/arithmetic-method-transfer/root.tex)
- [figures/arithmetic-method-transfer/route.png](figures/arithmetic-method-transfer/route.png)
- [figures/arithmetic-method-transfer/route.tex](figures/arithmetic-method-transfer/route.tex)
- [figures/exponent-progress/whole-table.tex](figures/exponent-progress/whole-table.tex)
- [figures/proof-dependency-graph/README.md](figures/proof-dependency-graph/README.md)
- [figures/proof-dependency-graph/explorer.html](figures/proof-dependency-graph/explorer.html)
- [figures/proof-dependency-graph/historical-uses.dot](figures/proof-dependency-graph/historical-uses.dot)
- [figures/proof-dependency-graph/main.tex](figures/proof-dependency-graph/main.tex)
- [figures/proof-dependency-graph/selected-paths.svg](figures/proof-dependency-graph/selected-paths.svg)
- [figures/remaining-obstructions/frequency.tex](figures/remaining-obstructions/frequency.tex)
- [figures/remaining-obstructions/roadmap.tex](figures/remaining-obstructions/roadmap.tex)
- [figures/remaining-obstructions/status.tex](figures/remaining-obstructions/status.tex)

## methodology

- [methodology/multi-agent-research.pdf](methodology/multi-agent-research.pdf)
- [methodology/multi-agent-research.tex](methodology/multi-agent-research.tex)

## open-problems

- [open-problems/current-bottlenecks.pdf](open-problems/current-bottlenecks.pdf)
- [open-problems/current-bottlenecks.tex](open-problems/current-bottlenecks.tex)
- [open-problems/residual-discrepancy.pdf](open-problems/residual-discrepancy.pdf)
- [open-problems/residual-discrepancy.tex](open-problems/residual-discrepancy.tex)

## papers

- [papers/arithmetic-methods.pdf](papers/arithmetic-methods.pdf)
- [papers/arithmetic-methods.tex](papers/arithmetic-methods.tex)
- [papers/auxiliary-tools.pdf](papers/auxiliary-tools.pdf)
- [papers/auxiliary-tools.tex](papers/auxiliary-tools.tex)
- [papers/main-paper.pdf](papers/main-paper.pdf)
- [papers/main-paper.tex](papers/main-paper.tex)
- [papers/sparse-sampling.pdf](papers/sparse-sampling.pdf)
- [papers/sparse-sampling.tex](papers/sparse-sampling.tex)

## proofs

- [proofs/auxiliary-lemmas/appendix-a.tex](proofs/auxiliary-lemmas/appendix-a.tex)
- [proofs/auxiliary-lemmas/appendix-b.tex](proofs/auxiliary-lemmas/appendix-b.tex)
- [proofs/main-theorem/01-direction-comparison.tex](proofs/main-theorem/01-direction-comparison.tex)
- [proofs/main-theorem/02-rational-approximation.tex](proofs/main-theorem/02-rational-approximation.tex)
- [proofs/main-theorem/03-rank-two-sieve.tex](proofs/main-theorem/03-rank-two-sieve.tex)
- [proofs/main-theorem/04-multiple-lifts.tex](proofs/main-theorem/04-multiple-lifts.tex)
- [proofs/main-theorem/05-periodic-projections.tex](proofs/main-theorem/05-periodic-projections.tex)
- [proofs/main-theorem/06-centered-progressions.tex](proofs/main-theorem/06-centered-progressions.tex)
- [proofs/main-theorem/07-integer-decoding.tex](proofs/main-theorem/07-integer-decoding.tex)
- [proofs/main-theorem/08-sparse-speeds.tex](proofs/main-theorem/08-sparse-speeds.tex)
- [proofs/main-theorem/09-polynomial-separation.tex](proofs/main-theorem/09-polynomial-separation.tex)
- [proofs/main-theorem/10-representative.tex](proofs/main-theorem/10-representative.tex)
- [proofs/main-theorem/11-pair-integrals.tex](proofs/main-theorem/11-pair-integrals.tex)
- [proofs/main-theorem/12-affine-lattices.tex](proofs/main-theorem/12-affine-lattices.tex)
- [proofs/main-theorem/13-rational-sampling.tex](proofs/main-theorem/13-rational-sampling.tex)
- [proofs/main-theorem/14-affine-recovery.tex](proofs/main-theorem/14-affine-recovery.tex)
- [proofs/main-theorem/15-remote-rows.tex](proofs/main-theorem/15-remote-rows.tex)
- [proofs/main-theorem/16-polynomial-averages.tex](proofs/main-theorem/16-polynomial-averages.tex)
- [proofs/main-theorem/17-retained-fibres.tex](proofs/main-theorem/17-retained-fibres.tex)
- [proofs/main-theorem/18-divided-times.tex](proofs/main-theorem/18-divided-times.tex)
- [proofs/main-theorem/19-gowers-slice.tex](proofs/main-theorem/19-gowers-slice.tex)
- [proofs/main-theorem/20-prime-determinants.tex](proofs/main-theorem/20-prime-determinants.tex)
- [proofs/main-theorem/21-vertical-strip.tex](proofs/main-theorem/21-vertical-strip.tex)
- [proofs/main-theorem/22-joint-transfer.tex](proofs/main-theorem/22-joint-transfer.tex)
- [proofs/main-theorem/23-energy-decomposition.tex](proofs/main-theorem/23-energy-decomposition.tex)
- [proofs/main-theorem/24-fixed-ratios.tex](proofs/main-theorem/24-fixed-ratios.tex)
- [proofs/main-theorem/25-rational-vectors.tex](proofs/main-theorem/25-rational-vectors.tex)
- [proofs/main-theorem/26-alternating-walks.tex](proofs/main-theorem/26-alternating-walks.tex)
- [proofs/main-theorem/27-large-logarithmic-part.tex](proofs/main-theorem/27-large-logarithmic-part.tex)
- [proofs/main-theorem/28-subpower-coefficients.tex](proofs/main-theorem/28-subpower-coefficients.tex)
- [proofs/main-theorem/29-common-time-triples.tex](proofs/main-theorem/29-common-time-triples.tex)
- [proofs/main-theorem/30-weighted-array.tex](proofs/main-theorem/30-weighted-array.tex)
- [proofs/main-theorem/31-quadratic-deletion.tex](proofs/main-theorem/31-quadratic-deletion.tex)
- [proofs/main-theorem/32-plane-projections.tex](proofs/main-theorem/32-plane-projections.tex)
- [proofs/main-theorem/33-quotient-determinants.tex](proofs/main-theorem/33-quotient-determinants.tex)
- [proofs/main-theorem/34-surface-count.tex](proofs/main-theorem/34-surface-count.tex)
- [proofs/main-theorem/35-four-coordinate-exclusion.tex](proofs/main-theorem/35-four-coordinate-exclusion.tex)
- [proofs/main-theorem/36-forcing-equations.tex](proofs/main-theorem/36-forcing-equations.tex)
- [proofs/main-theorem/37-quantitative-history.tex](proofs/main-theorem/37-quantitative-history.tex)
- [proofs/main-theorem/README.md](proofs/main-theorem/README.md)

## references

- [references/ai-mathematics.md](references/ai-mathematics.md)
- [references/arithmetic-sources.md](references/arithmetic-sources.md)
- [references/bibliography.bib](references/bibliography.bib)
- [references/external-inputs.md](references/external-inputs.md)
- [references/literature-review.md](references/literature-review.md)

## research-summary

- [research-summary/Jiaxuan_Ren_LRC_Research_Summary.pdf](research-summary/Jiaxuan_Ren_LRC_Research_Summary.pdf)
- [research-summary/Jiaxuan_Ren_LRC_Research_Summary.tex](research-summary/Jiaxuan_Ren_LRC_Research_Summary.tex)

## typesetting

- [typesetting/lrc-style.tex](typesetting/lrc-style.tex)

## verification

- [verification/README.md](verification/README.md)
- [verification/certificate-manifest.json](verification/certificate-manifest.json)
- [verification/check_release.py](verification/check_release.py)
- [verification/component-notes/README.md](verification/component-notes/README.md)
- [verification/component-notes/direction.md](verification/component-notes/direction.md)
- [verification/component-notes/transfer.md](verification/component-notes/transfer.md)
- [verification/computational-certificates/companions/case_checks.py](verification/computational-certificates/companions/case_checks.py)
- [verification/computational-certificates/companions/check_example.py](verification/computational-certificates/companions/check_example.py)
- [verification/computational-certificates/companions/check_obstacles.py](verification/computational-certificates/companions/check_obstacles.py)
- [verification/computational-certificates/companions/check_residual.py](verification/computational-certificates/companions/check_residual.py)
- [verification/computational-certificates/companions/check_tools.py](verification/computational-certificates/companions/check_tools.py)
- [verification/computational-certificates/determinants/budget.py](verification/computational-certificates/determinants/budget.py)
- [verification/computational-certificates/determinants/check.py](verification/computational-certificates/determinants/check.py)
- [verification/computational-certificates/determinants/check_arithmetic.py](verification/computational-certificates/determinants/check_arithmetic.py)
- [verification/computational-certificates/determinants/check_force.py](verification/computational-certificates/determinants/check_force.py)
- [verification/computational-certificates/determinants/check_history.py](verification/computational-certificates/determinants/check_history.py)
- [verification/computational-certificates/determinants/check_quad.py](verification/computational-certificates/determinants/check_quad.py)
- [verification/computational-certificates/determinants/check_quotient.py](verification/computational-certificates/determinants/check_quotient.py)
- [verification/computational-certificates/foundation/check_direction.py](verification/computational-certificates/foundation/check_direction.py)
- [verification/computational-certificates/foundation/check_frames.py](verification/computational-certificates/foundation/check_frames.py)
- [verification/computational-certificates/foundation/check_interfaces.py](verification/computational-certificates/foundation/check_interfaces.py)
- [verification/computational-certificates/foundation/check_projection.py](verification/computational-certificates/foundation/check_projection.py)
- [verification/computational-certificates/foundation/check_transfer.py](verification/computational-certificates/foundation/check_transfer.py)
- [verification/computational-certificates/foundation/check_weak.py](verification/computational-certificates/foundation/check_weak.py)
- [verification/computational-certificates/foundation/scalar.py](verification/computational-certificates/foundation/scalar.py)
- [verification/counterexamples/audit.md](verification/counterexamples/audit.md)
- [verification/counterexamples/rotation-addendum.md](verification/counterexamples/rotation-addendum.md)
- [verification/counterexamples/rotation_addendum.py](verification/counterexamples/rotation_addendum.py)
- [verification/counterexamples/whole_table_stress.py](verification/counterexamples/whole_table_stress.py)
- [verification/historical/README.md](verification/historical/README.md)
- [verification/historical/historical/README.md](verification/historical/historical/README.md)
- [verification/historical/historical/basis.py](verification/historical/historical/basis.py)
- [verification/historical/historical/capacities.py](verification/historical/historical/capacities.py)
- [verification/historical/historical/ceiling.py](verification/historical/historical/ceiling.py)
- [verification/historical/historical/cells.py](verification/historical/historical/cells.py)
- [verification/historical/historical/crt.py](verification/historical/historical/crt.py)
- [verification/historical/historical/cubics.py](verification/historical/historical/cubics.py)
- [verification/historical/historical/digits.py](verification/historical/historical/digits.py)
- [verification/historical/historical/kernel.py](verification/historical/historical/kernel.py)
- [verification/historical/historical/lattice.py](verification/historical/historical/lattice.py)
- [verification/historical/historical/quartics.py](verification/historical/historical/quartics.py)
- [verification/historical/historical/slices.py](verification/historical/historical/slices.py)
- [verification/historical/historical/surfaces.py](verification/historical/historical/surfaces.py)
- [verification/historical/manifest.json](verification/historical/manifest.json)
- [verification/historical/run.py](verification/historical/run.py)
- [verification/historical/sampling/README.md](verification/historical/sampling/README.md)
- [verification/historical/sampling/blockers.py](verification/historical/sampling/blockers.py)
- [verification/historical/sampling/elimination.py](verification/historical/sampling/elimination.py)
- [verification/historical/sampling/endpoints.py](verification/historical/sampling/endpoints.py)
- [verification/historical/sampling/fibres.py](verification/historical/sampling/fibres.py)
- [verification/historical/sampling/grids.py](verification/historical/sampling/grids.py)
- [verification/historical/sampling/interpolation.py](verification/historical/sampling/interpolation.py)
- [verification/historical/sampling/matching.py](verification/historical/sampling/matching.py)
- [verification/historical/sampling/odd_kernel.py](verification/historical/sampling/odd_kernel.py)
- [verification/historical/sampling/probe_moments.py](verification/historical/sampling/probe_moments.py)
- [verification/historical/sampling/sparse.py](verification/historical/sampling/sparse.py)
- [verification/historical/sampling/translation.py](verification/historical/sampling/translation.py)
- [verification/historical/upstream/README.md](verification/historical/upstream/README.md)
- [verification/historical/upstream/axis.py](verification/historical/upstream/axis.py)
- [verification/historical/upstream/centres.py](verification/historical/upstream/centres.py)
- [verification/historical/upstream/four_rows.py](verification/historical/upstream/four_rows.py)
- [verification/historical/upstream/historical_scalar.py](verification/historical/upstream/historical_scalar.py)
- [verification/historical/upstream/local_sieve.py](verification/historical/upstream/local_sieve.py)
- [verification/historical/upstream/resultant.py](verification/historical/upstream/resultant.py)
- [verification/independent-audits/00-supporting-studies/audit.md](verification/independent-audits/00-supporting-studies/audit.md)
- [verification/independent-audits/01-direction/audit.md](verification/independent-audits/01-direction/audit.md)
- [verification/independent-audits/02-height-extraction/audit.md](verification/independent-audits/02-height-extraction/audit.md)
- [verification/independent-audits/02-height-extraction/check_foundations.py](verification/independent-audits/02-height-extraction/check_foundations.py)
- [verification/independent-audits/03-structured-moment/audit.md](verification/independent-audits/03-structured-moment/audit.md)
- [verification/independent-audits/04-common-time/audit.md](verification/independent-audits/04-common-time/audit.md)
- [verification/independent-audits/04-common-time/check_arithmetic.py](verification/independent-audits/04-common-time/check_arithmetic.py)
- [verification/independent-audits/05-triple-extraction/audit.md](verification/independent-audits/05-triple-extraction/audit.md)
- [verification/independent-audits/05-triple-extraction/check_extraction.py](verification/independent-audits/05-triple-extraction/check_extraction.py)
- [verification/independent-audits/06-scalar-check/audit.md](verification/independent-audits/06-scalar-check/audit.md)
- [verification/independent-audits/07-weighted-graph/audit.md](verification/independent-audits/07-weighted-graph/audit.md)
- [verification/independent-audits/07-weighted-graph/check_graph.py](verification/independent-audits/07-weighted-graph/check_graph.py)
- [verification/independent-audits/08-four-rows/audit.md](verification/independent-audits/08-four-rows/audit.md)
- [verification/independent-audits/08-four-rows/check_four.py](verification/independent-audits/08-four-rows/check_four.py)
- [verification/independent-audits/09-five-rows/audit.md](verification/independent-audits/09-five-rows/audit.md)
- [verification/independent-audits/09-five-rows/check_audit.py](verification/independent-audits/09-five-rows/check_audit.py)
- [verification/independent-audits/09-five-rows/check_quotient_examples.py](verification/independent-audits/09-five-rows/check_quotient_examples.py)
- [verification/independent-audits/10-discrepancy/audit.md](verification/independent-audits/10-discrepancy/audit.md)
- [verification/independent-audits/10-discrepancy/check_residual_audit.py](verification/independent-audits/10-discrepancy/check_residual_audit.py)
- [verification/independent-audits/11-sampling/audit.md](verification/independent-audits/11-sampling/audit.md)
- [verification/independent-audits/11-sampling/check_sampling_audit.py](verification/independent-audits/11-sampling/check_sampling_audit.py)
- [verification/independent-audits/12-scopes/audit.md](verification/independent-audits/12-scopes/audit.md)
- [verification/independent-audits/13-arithmetic/audit.md](verification/independent-audits/13-arithmetic/audit.md)
- [verification/independent-audits/13-arithmetic/check_independent.py](verification/independent-audits/13-arithmetic/check_independent.py)
- [verification/independent-audits/14-auxiliary/audit.md](verification/independent-audits/14-auxiliary/audit.md)
- [verification/independent-audits/15-translation/audit.md](verification/independent-audits/15-translation/audit.md)
- [verification/independent-audits/16-summary/audit.md](verification/independent-audits/16-summary/audit.md)
- [verification/independent-audits/README.md](verification/independent-audits/README.md)
- [verification/pdf-inventory.json](verification/pdf-inventory.json)
- [verification/replay.py](verification/replay.py)
