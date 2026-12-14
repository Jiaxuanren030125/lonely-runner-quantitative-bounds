# Quantitative Bounds and Local Spectra for the Lonely Runner Problem

**Jiaxuan Ren** · Research report · Version 1.1 · Black-and-white edition · December 2026

[**Download LaTeX**](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/releases/download/v1.1/Lonely-Runner-Black-and-White.tex) · [**Read the PDF**](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/releases/download/v1.1/Lonely-Runner-Black-and-White.pdf) · [Checksums](SHA256SUMS.txt)

The report and 22 studies are collected in a single 399-page volume. Both diagrams and all bibliographies are included in the editable source. The tables of contents on pages 12 and 182 link to each study. Version 1.1 changes the presentation only. [Version 1.0](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/releases/tag/v1.0) preserves the separate volumes, programs and certificates.

## Introduction

How large a separation can one guarantee between a stationary runner and all the others at the same time? Take $n$ distinct positive integer speeds $V$ and count the stationary runner in $N=n+1$. Everyone starts together. For distance to the nearest integer $\lVert x\rVert$, define

$$
M(V)=\max_{t\in\mathbb R/\mathbb Z}\min_{v\in V}\lVert vt\rVert,\qquad
U=\frac{\max V}{\gcd(V)}.
$$

The conjectured inequality is $M(V)\ge 1/N$. **The general conjecture remains unresolved in this work.** The collection gives quantitative results, conditional reductions and local classifications. The 22 studies include earlier and later arguments with substantial overlap.

**The author extends special thanks to ChatGPT 6.3.** OpenAI Codex contributed extensively to mathematical arguments, programming, drafting and internal review. This material has not undergone external peer review or formal proof verification. Independent replays check specified finite parts.

## Main results and prior work

| Study | Contribution proposed here | Comparison and limits |
| --- | --- | --- |
| [H](papers/height.tex) | For every $N\ge 2$, the conjectured distance holds if $20000U\le 40001N$. | Uses residue and doubling ideas from [Silver](https://doi.org/10.5281/zenodo.24822932), folding and counting ideas from [Dumitru–Nacu](https://hexagonmath.org/2612.01658v1), and explicit estimates from [Bennett et al.](https://doi.org/10.1215/ijm/1552442669). [Wu–Peng](https://doi.org/10.5281/zenodo.25114713) already obtain an explicit positive increment for large populations. |
| [G1](papers/paired-gap.tex) | For every $n\ge 2$, the proportion of times at which *all* distances exceed $0.504/n$ is greater than $10^{-18}$. | Paired sampling, a conditional divisibility argument and certified arithmetic build on a line of work including [Tao](https://arxiv.org/abs/1701.02048v4), [Green–Walker](https://arxiv.org/abs/2012.02078v2), [Hu–Jing](https://arxiv.org/abs/2610.23790v1) and [Uyar](https://doi.org/10.5281/zenodo.24852175). G3 requires $n\ge\exp(\exp(1000))$ for $0.508/n$. |
| [D](papers/dispersed.tex) | The $0.75847/n$ estimate concerns sufficiently large sets with a suitable sparse-pair hypothesis. The mixed third-moment obstruction allows an excluded group of size at most one fifth of the auxiliary scale. | The quantitative pair condition differs from [Su](https://aixiv.online/abs/2612.03227) and [Uyar](https://doi.org/10.5281/zenodo.24852175). Section 6 gives the separate conditional statement involving $0.757145$ in the presence of a background component. |
| [R](papers/rank.tex) | For the specified complete ternary sections, cancellation on repeated supports leads to the sharp rank-five Fourier ratio $26$ without a support or determinant cutoff. | See [Yi et al.](https://arxiv.org/abs/2610.40694v3), [Allikvere](https://doi.org/10.5281/zenodo.23304361) and the [rank-four](https://github.com/jerryckim16/Math-Research/blob/a79c4cd829f799ff162aeb5685860d2fbba4ee9c/notes/lonely-runner/bound-rank4-exclusion.md) and [rank-five](https://github.com/jerryckim16/Math-Research/blob/a79c4cd829f799ff162aeb5685860d2fbba4ee9c/notes/lonely-runner/bound-rank5.md) notes of jerryckim16. Some low-rank tables and equality examples have precedents. |
| [L1–L6](papers/local-spectrum.tex) | Close to a dilated initial progression, the papers bound missing entries, study simultaneous changes, classify local extrema and prove a law on entire nonstandard spectral records. Its total variation error has order $X^{-1+o(1)}$ in the exponent. | [Goddyn–Wong](https://doi.org/10.5281/zenodo.8275490) study accelerations. A single high replacement formula is due to [Silver](https://doi.org/10.5281/zenodo.24662550). See also [Fan–Sun](https://doi.org/10.37236/13840). The random parameter is the population up to $X$. The hypothesis on the speed set is essential. |

The report and the introductions of the studies distinguish cited results, adaptations, direct consequences and proposed contributions. The comparison is necessarily incomplete and does not establish exclusive priority. Each study has its own numbering and states its assumptions. B uses a lower-dimensional hypothesis. T requires additional relations and resonance conditions. P1–P3 concern specific divisibility regimes.

## Reading guide

Start with the 11-page report. The page ranges below count the contents page of each volume as page 1. Click a study title to open its editable source.

### Volume I · Bounds, divisibility and relations

| Code | PDF pages | Study |
| --- | --- | --- |
| H | 2–15 | [The lonely runner bound up to height 2.00005 N for every N](papers/height.tex) |
| G1 | 16–38 | [A uniform lower bound for the lonely runner problem](papers/paired-gap.tex) |
| G2 | 39–62 | [A uniform measure bound for the lonely runner problem](papers/universal-gap.tex) |
| G3 | 63–79 | [Endpoint sums and a 0.508 bound for large sets of lonely runner speeds](papers/large.tex) |
| D | 80–89 | [Triple dilation and dispersed speeds in the lonely runner problem](papers/dispersed.tex) |
| B | 90–118 | [A conditional subexponential height bound for lonely runners](papers/subexponential-height.tex) |
| P1 | 119–128 | [Prime divisibility and the lonely runner problem](papers/prime-split.tex) |
| P2 | 129–138 | [Conditional avoidance for two blocks of runner speeds](papers/conditional-avoidance.tex) |
| P3 | 139–149 | [Missing residues and the distribution of runner speeds](papers/missing-residues.tex) |
| R | 150–162 | [Sharp Fourier ratios for ternary sections of ranks three, four and five](papers/rank.tex) |
| T | 163–170 | [Four disjoint triples and a central relation in the lonely runner problem](papers/triangle-forest.tex) |

### Volume II · Additive structure and local spectra

| Code | PDF pages | Study |
| --- | --- | --- |
| S1 | 2–23 | [Lonely runners and small sumsets](papers/small-sumsets.tex) |
| S2 | 24–44 | [Lonely runners in affine progressions](papers/affine-progressions.tex) |
| S3 | 45–56 | [Choosing a primitive direction in a random plane lattice](papers/primitive-directions.tex) |
| S4 | 57–65 | [Overlap of homogeneous Bohr sets at small scales](papers/bohr-overlap.tex) |
| S5 | 66–83 | [Large coefficients in central triples of integer characters](papers/central-triples.tex) |
| L1 | 84–95 | [Sharp local stability for the lonely runner problem](papers/local-stability.tex) |
| L2 | 96–126 | [Local stability and sharp measure bounds for the lonely runner problem](papers/local-measure.tex) |
| L3 | 127–143 | [Speed sets with small positive measure near a dilated initial progression](papers/gap-classification.tex) |
| L4 | 144–176 | [Exact local extrema for the lonely runner problem](papers/exact-extrema.tex) |
| L5 | 177–201 | [Single replacements in the lonely runner problem](papers/single-replacement.tex) |
| L6 | 202–218 | [A logarithmic bound and a limit law for local lonely runner spectra](papers/local-spectrum.tex) |

## Compile the black-and-white edition

Download [the single LaTeX file](Lonely-Runner-Black-and-White.tex) and run

```sh
tectonic --untrusted Lonely-Runner-Black-and-White.tex
```

Alternatively, run XeLaTeX until the cross-references settle. Use a TeX distribution with TeX Gyre Pagella and Heros. No separate figures or bibliography files are needed. The published PDF includes additional Unicode mappings for searching and copying mathematical symbols.

## Reproduce the original separate volumes (v1.0)

[Report](Ren-Lonely-Runner-Report.pdf) · [Volume I](Ren-Lonely-Runner-Volume-I.pdf) · [Volume II](Ren-Lonely-Runner-Volume-II.pdf) · [LaTeX sources and checks](Ren-Lonely-Runner-LaTeX-and-Checks.zip)

The repository contains the full articles in [papers/](papers/) and the [verification suites](checks/). For the checksummed archival version, extract [the source archive](Ren-Lonely-Runner-LaTeX-and-Checks.zip), open the `lonely-runner-v1` directory and run the commands there. The internal SHA-256 manifest covers every other file inside the archive. The two citation files and this guide include repository information in the GitHub edition. Run the checksum command inside the extracted archive. Additional files created during compilation are ignored.

```sh
python -B verify.py
tectonic --untrusted report.tex
```

The report is self-contained LaTeX. It includes its bibliography. `references.bib` supplies the same 26 entries for reuse. Each study has its own additional references. To build the report and the two volumes with bookmarks and checked cross-references, install Tectonic and use Python 3.10 or newer. The reference build used Tectonic 0.17.0 and pypdf 6.21.4.

```sh
python -m pip install pypdf==6.21.4
python -B build.py --jobs 3
```

The output goes in `build/`. Tectonic needs access to its TeX bundle on first use. Add `--offline` once the bundle is cached. Each file in `papers/` can also be typeset separately. The two accompanying vector figures are included. `papers/figures.py` can regenerate them with ReportLab. Build timestamps may change the PDF bytes.

## Reproduce the computations

Use Python 3.10 or newer with assertions enabled. The reference runs used Python 3.12.5. The first two suites need only the standard library. The full run requires a C11 compiler with 128-bit integer support and a CaDiCaL build providing textual LRAT output. We used Clang and CaDiCaL 2.1.2. Set `CC` and `CADICAL` to the respective executable paths if necessary. On Windows, the scripts also recognize the toolchain described in study H. No proof assistant is required.

```sh
python -B -X utf8 checks/run.py dispersed
python -B -X utf8 checks/run.py spectrum
python -B -X utf8 checks/run.py all --jobs 4
```

Replace `all` by a single suite name to run only that group. The checks compile C programs locally where needed. For a quick check, start with `dispersed` and `spectrum`. Full scans can take substantially longer. The numerical checks and typesetting are independent.

| Suite | Reference computation |
| --- | --- |
| `dispersed` | D, exact arithmetic for the dilation estimate, moment bound and conditional branch, plus a separate implementation. |
| `spectrum` | L6, 1,968 sample patterns and 37,714 exact threshold comparisons. This tests finite formulas. The asymptotic proof is in the text. |
| `gap` | G1, 19 ranges and 62,410 bands. The minimum comparison margin is 10,269 units of $10^{-9}$. |
| `large` | G3, regenerate the price transcript, compare its tokens and check the partition with 2,564 terminal cells. |
| `rank` | R, check the rank-three enumeration, rerun 174,085,991 rank-five last-row trials, compare the transcript and check the equality kernels. Counts include equivalent presentations. |
| `supplement` | G2, T, P1 and L5. Includes the 45,611-band check, rational inequalities, prime loops up to $10^8$ and the local finite cases. |
| `height` | H, ten groups with integer scans, proof-trace verification and two trial-division implementations. A solver exit code alone is insufficient. |

The `checks/reference/` directory records successful runs. Worker counts, ordering, compiler and executable hashes may vary. The height log records the direct ten-group replay. The height source manifest retains its nine computational entries. Three documentation comments were updated. Historical comments referring to `shells.md`, `single.md` and `triadic.md` describe derivations now covered by G1, G3, L5 and P1. The corresponding internal notes are unnecessary for the checks.

The replays do not prove the reduction to the finite cases. External mathematical inputs retain the status described in each study. Neither external Lean projects nor earlier large modular sieves are bundled or claimed to have been independently reconstructed.

## Citation and licenses

Ren, Jiaxuan (2026). *Quantitative Bounds and Local Spectra for the Lonely Runner Problem*. Research report, version 1.1 (black-and-white edition). [GitHub](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/releases/tag/v1.1).

Use [CITATION.bib](CITATION.bib) or [CITATION.cff](CITATION.cff). For a specific claim, add the study code and theorem or section number, and cite the relevant original sources directly. See [references.bib](references.bib) and the bibliography of each study.

Original text, figures, data and certificates are available under CC BY 4.0. Original Python and C code is available under the MIT License. See [LICENSE.md](LICENSE.md).
