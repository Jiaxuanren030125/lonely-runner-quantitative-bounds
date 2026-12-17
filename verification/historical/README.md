# Finite verification suite

These 29 self-contained Python programs check explicit inequalities, enumerate small configurations and reproduce examples from the arithmetic and sampling arguments. They cover selected calculations from R015 through R019. Each group has its own guide with formulas, exact ranges, seeds, exclusions and expected counts.

## Run the checks

Use CPython 3.11 or later. The reference run used CPython 3.12.5. Only the standard library is required. The suite runs offline without external data, paper downloads or installed project packages. From the directory containing this guide, run

~~~sh
python -I -B run.py
~~~

A complete successful run ends with `29/29 finite checks passed`. To inspect the tests, select a group, see the printed counts, or run an individual check, use

~~~sh
python -I -B run.py --list
python -I -B run.py upstream
python -I -B run.py historical --verbose
python -I -B run.py sampling
python -I -B run.py historical/cells.py --verbose
python -I -B sampling/probe_moments.py
~~~

The last command runs a standalone program without checking the manifest. The [runner](run.py) resolves paths relative to its own location. It starts a fresh isolated interpreter for every selected test, leaving bytecode caches disabled. Optimization flags that disable assertions are rejected. The exit status is nonzero on any failure.

## What each group checks

| Guide | Programs | Examples of checked quantities |
|---|---:|---|
| [Upstream estimates and earlier bounds](upstream/README.md) | 6 | Pair integrals, finite prime factors, a 129-cell Bernstein certificate, small nonzero determinants, resultants and unit groups. The exponents 2.9452, 2.93832 and 2.90718 use their own parameter sets. |
| [Historical four- and five-row arguments](historical/README.md) | 12 | Actual hit intervals, congruences, integer bases, four-row capacity limits, five-row section sizes and local polynomial models. The older unequal-width surface bounds are separated from the revised proof. |
| [Endpoint discrepancy and sparse sampling](sampling/README.md) | 11 | Endpoint ownership, lifted residues, blocker unions, interpolation, probe expectations and variances, elimination and translated grids. All inline examples used here are ordinary Python functions. |

Three short checks illustrate how to interpret the evidence.

* [Historical scalar certificate](upstream/historical_scalar.py) verifies a complete dyadic partition and 9,288 rational Bernstein coefficients. The resulting inequality holds throughout the stated cells. Its application to actual speeds has separate hypotheses.
* The [four-row comparison](historical/capacities.py) at 2.856 for widths $(1000,1000,600,600)$ is negative at the origin. At $`\lambda=.003`$ it becomes positive. The [five-row check](historical/slices.py) enumerates all 210,681 exponent tuples for widths $(16,16,8,8,8)$ and recovers $(R,T,B)=(9753,172620,62874)$ at degree 28.
* [Signed sampling](sampling/sparse.py) reproduces the reversal from a positive full value $1/732875$ to a negative mean $-5249/117260000$ under independent inclusion with probability $1/10$. The four speeds have a common qualifying time. The example concerns preservation of sign.

## Reproducibility and limits

The [manifest](manifest.json) records the expected SHA-256 digests of every selected Python source and its standard output. Before hashing, CRLF is replaced by LF and the final newline is retained. The runner checks each source before execution and its standard output after execution. Use `python -I -B run.py --integrity-only` to compare the source files alone. A digest mismatch indicates a difference from the reference run. The group guides and the assertions in each file give the mathematical checks.

All mathematical comparisons use integers or exact fractions except a supplementary sine comparison in [endpoints.py](sampling/endpoints.py). It first compares signed multiplicities at rational phases exactly. Seeded samples have a fixed population and a documented seed. Finite examples include cases where stronger claims fail.

For $n$ distinct positive integer speeds starting together, $N$ denotes the threshold denominator. A hit is closed at distance $`1/N`$, and strict avoidance requires every distance to exceed $`1/N`$. In the original conjecture $N=n+1$ and equality qualifies. Some programs test local identities outside the hypotheses of the asymptotic results. The scripts do not establish the extraction of speed tables, uniform error estimates, the pair-height theorem, a power saving for sparse sampling or the general Lonely Runner Conjecture.
