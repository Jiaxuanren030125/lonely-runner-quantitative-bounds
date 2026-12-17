# Mathematical reviews

These reports record checks by separate AI reviewers within the project. Each addresses a specific mathematical interface. Read the scope and assumptions in the report before relying on the finding. The synthesis and later corrections are in [Verification status](../../VERIFICATION_STATUS.md).

The accompanying programs exercise finite consequences of the arguments. Their absence for some reports is intentional. A theorem about every sufficiently large set requires an argument with the stated quantifiers.

| Scope | Supplement |
| --- | --- |
| [00 · Proof audit of the two supporting studies](00-supporting-studies/audit.md) | Written argument |
| [01 · Mathematical audit of the comparison with one direction](01-direction/audit.md) | Written argument |
| [02 · From near coverage to an actual subfamily of polynomial height](02-height-extraction/audit.md) | [check_foundations.py](02-height-extraction/check_foundations.py) |
| [03 · Audit of the structural reduction and the folded first moment](03-structured-moment/audit.md) | Written argument |
| [04 · Common-time comparison and energy decomposition](04-common-time/audit.md) | [check_arithmetic.py](04-common-time/check_arithmetic.py) |
| [05 · Audit of the subpower coefficient estimates and extraction of weighted triples](05-triple-extraction/audit.md) | [check_extraction.py](05-triple-extraction/check_extraction.py) |
| [06 · Audit of the reduction from a near cover to weighted triples](06-scalar-check/audit.md) | Written argument |
| [07 · Audit of the passage from weighted triples to common columns](07-weighted-graph/audit.md) | [check_graph.py](07-weighted-graph/check_graph.py) |
| [08 · Independent audit of the four-coordinate exclusion](08-four-rows/audit.md) | [check_four.py](08-four-rows/check_four.py) |
| [09 · Audit of the five-row determinant argument](09-five-rows/audit.md) | [check_audit.py](09-five-rows/check_audit.py) · [check_quotient_examples.py](09-five-rows/check_quotient_examples.py) |
| [10 · Independent mathematical audit of the endpoint discrepancy](10-discrepancy/audit.md) | [check_residual_audit.py](10-discrepancy/check_residual_audit.py) |
| [11 · Independent mathematical audit of sparse sampling](11-sampling/audit.md) | [check_sampling_audit.py](11-sampling/check_sampling_audit.py) |
| [12 · Audit of the historical bounds and open questions](12-scopes/audit.md) | Written argument |
| [13 · Arithmetic methods and the reduced pair-height bound](13-arithmetic/audit.md) | [check_independent.py](13-arithmetic/check_independent.py) |
| [14 · Mathematical audit of Arithmetic and Analytic Tools for Sets of Integer Speeds](14-auxiliary/audit.md) | Written argument |
| [15 · Independent check of the translated progression bound](15-translation/audit.md) | Written argument |
| [16 · Scope and consistency of the research summary](16-summary/audit.md) | Written argument |

See also the [external theorem audit](../../references/external-inputs.md), the [source comparison](../../references/arithmetic-sources.md), the [stress tests](../counterexamples/audit.md) and the [component checks](../component-notes/README.md). Section numbers in reviews that refer to a standalone source can differ from the integrated monograph. The [proof guide](../../PROOF_DEPENDENCIES.md) identifies the matching components.
