# Verification material

[Status and limits](../VERIFICATION_STATUS.md) · [Build and replay guide](../REPRODUCIBILITY.md) · [Independent internal reviews](independent-audits/README.md) · [PDF inventory](pdf-inventory.json)

## Run and interpret the checks

From the repository root use

~~~sh
python -I -B -X utf8 verification/replay.py
~~~

The [runner](replay.py) checks LF-normalized SHA-256 hashes of the sources and the standard output of the **31 current programs**. It then runs the separate **29 historical checks**. The [manifest](certificate-manifest.json) lists the program, reference hashes, line count and exit status for each current check. The historical suite uses its [own specification](historical/README.md). These calculations are finite. Several check the same object by different methods.

| Directory | Count | Scope |
| --- | ---: | --- |
| [Foundation](computational-certificates/foundation/) | 7 | Small direction configurations, projection, transfer, frames, interfaces, weak coefficients and scalar inequalities. |
| [Determinants](computational-certificates/determinants/) | 7 | Degree sections, local indices, projections, quotient bounds, earlier comparisons and exact margins. |
| [Companion papers](computational-certificates/companions/) | 5 | Worked examples for arithmetic restrictions, exposure, signed test weights, bottlenecks and methods. |
| [Independent audit programs](independent-audits/README.md) | 10 | Specific checks attached to written mathematical reviews. |
| [Stress family](counterexamples/audit.md) | 2 | Exact small tables, strict endpoints, rotation model and the [translation calculation](counterexamples/rotation-addendum.md). |
| [Historical selection](historical/README.md) | 29 | Six upstream programs, twelve historical calculations and eleven sampling and endpoint programs. |

## A short route to the numerical comparison

~~~sh
python -I -B -X utf8 verification/replay.py --match check_force.py --verbose
python -I -B -X utf8 verification/replay.py --match 09-five-rows --verbose
python -I -B -X utf8 verification/replay.py --match whole_table_stress --verbose
~~~

The first calculation counts 9,753 monomials in the initial five-coordinate section, with totals 172,620 and 62,874 as defined in the proof. The independent programs check smaller sections, the quotient calculation and examples. Look for the positive difference $329/63750$ between the final lower and upper comparisons. These tests do not construct an enormous determinant. The argument that an evaluation determinant has the required divisibility is in §§34 and 37 of the [main paper](../papers/main-paper.pdf).

The stress program enumerates 590,502 inputs in its **specified finite universes**. The 19 simultaneous zeros of avoidance and qualifying pair count occur at denominators three and four. See the [domain and proof](counterexamples/audit.md) before extrapolating. No bound on the unknown asymptotic onset follows from absence of larger examples in the scan.

The [component notes](component-notes/README.md) distinguish checks during development from reviews carried out by other agents. Neither type constitutes external peer review. A program that reproduces an incorrect formula could pass a transcript comparison. The arguments reducing the mathematics to those formulas must be read separately.

