# Reproducing research edition 2.0

[Verification status](VERIFICATION_STATUS.md) · [Proof map](PROOF_DEPENDENCIES.md) · [Program guide](verification/README.md) · [File list](RELEASE_FILES.md)

## Obtain the material

~~~sh
git clone https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds.git
cd lonely-runner-quantitative-bounds
git rev-parse HEAD
python -I -B -X utf8 verification/check_release.py
python -I -B -X utf8 data/check_catalogue.py
~~~

Record the commit hash for any report. For a historical replay, check out the exact revision that was cited. The [edition manifest](SHA256SUMS-v2.txt) covers each file listed for edition 2.0 other than the manifest itself. The checker compares bytes and validates the PDF inventory. It ignores extra local and first-edition files. The catalogue check validates identifiers, edge endpoints, ordering, reversals, rendered records and graph data. It does not verify mathematical implications.

## Supplement 2

The [guide](supplements/research-update.tex) and the two source directories are pinned at [102d601](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/tree/102d601f16685a45da2506a31eb2802794bfc272/supplements). The base manifest does not cover those sources. In a Git checkout containing the pinned commit, the first command below lists 65 paths. The second exits successfully with no output when their tracked contents still match. The last command lists 19 entry points.

~~~sh
git ls-tree -r --name-only 102d601f16685a45da2506a31eb2802794bfc272 -- supplements/research-update.tex supplements/height supplements/returns
git diff --exit-code 102d601f16685a45da2506a31eb2802794bfc272 -- supplements/research-update.tex supplements/height supplements/returns
git grep -l -F '\documentclass' -- supplements/research-update.tex supplements/height supplements/returns
~~~

Compile from the directory of the selected entry point and keep all included files in place. With Tectonic and the required packages, the following commands build the guide and three proofs.

~~~sh
cd supplements
tectonic research-update.tex
cd returns
tectonic returns.tex
tectonic prime-reduction.tex
cd ../height
tectonic height.tex
cd ../..
~~~

For the open problem, read the [signed estimate](RESEARCH_HANDOFF.md#the-open-estimate) alongside the [return-list proposition](supplements/returns/returns.tex) and [four-product lemma](supplements/returns/excess.tex). Compilation and file comparisons check presentation and provenance only.

## Supplement 1

The [separate manifest](supplements/half-cuts/SHA256SUMS.txt) covers 22 files under `supplements/half-cuts/`, excluding itself. Run one of the following commands. The second also builds a fresh PDF and log under `build/half-cuts/` using Tectonic. The eight base PDFs and their builder are unchanged.

~~~sh
python -I -B -X utf8 supplements/half-cuts/verify.py
python -I -B -X utf8 supplements/half-cuts/verify.py --build
~~~

The checks use only the Python standard library. See [coverage and reference counts](supplements/half-cuts/REVIEW.md#exact-finite-checks). The published and rebuilt PDFs may differ in metadata and file identifiers. Compare the mathematical text and page images when checking a fresh build.

## Finite calculations for the base edition

Use CPython 3.11 or later. The reference run used CPython 3.12.5 with assertions enabled. These commands use the standard library and need no network connection.

~~~sh
python -I -B -X utf8 verification/replay.py --list
python -I -B -X utf8 verification/replay.py --jobs 3
~~~

The second command runs 31 current checks and then the 29 selected historical checks. To inspect the final exponent with a smaller subset, run

~~~sh
python -I -B -X utf8 verification/replay.py --match determinants --verbose
python -I -B -X utf8 verification/replay.py --match 09-five-rows --verbose
~~~

Expected results include 9,753 monomials in the initial five-variable calculation and the exact positive margin $329/63750$. See [what is certified](verification/README.md). To inspect earlier scripts separately, use `python -I -B -X utf8 verification/historical/run.py --list`. The historical suite has a [separate guide](verification/historical/README.md). If the standard output differs, inspect the program and the arithmetic before updating any reference output. The check normalizes CRLF to LF. Numerical libraries or a Python version can change text formatting.

## Build the eight PDFs

Use [Tectonic](https://tectonic-typesetting.github.io/) with the `-X compile` interface. The reference build used 0.17.0. Tectonic retrieves missing TeX packages and fonts on first use. It needs write access to its local cache and a temporary directory. The documents use LaTeX, TikZ, the [shared style](typesetting/lrc-style.tex) and bibliographies in the sources. They require neither shell escape nor a separate bibliography program.

~~~sh
tectonic --version
python -I -B -X utf8 build_edition.py summary sampling
python -I -B -X utf8 build_edition.py
~~~

The [builder](build_edition.py) works on a temporary copy. It collects new PDFs and final logs under `build/edition-2/`, keeping the published files unchanged. Pass `--out` with a separate directory to change the destination. Individual targets are `summary`, `main`, `arithmetic`, `sampling`, `tools`, `discrepancy`, `bottlenecks` and `methods`.

A successful run checks for unresolved or multiply defined references, missing characters and overfull boxes in the final logs. For review, compare the [page counts and hashes](verification/pdf-inventory.json). Build dates, fonts, package revisions and PDF identifiers can change the raw bytes. Compare text, displayed mathematics and references when that happens. For the issued PDFs use the release checksum command above.

The underlying diagram sources are in [figures](figures/). The PNG on the landing page is a standalone rendering of [the summary's TikZ diagram](figures/arithmetic-method-transfer/route.tex). The historical dependency viewer is separate. To use it, download the [self-contained HTML](figures/proof-dependency-graph/explorer.html) and open it locally. The [Markdown index](THEOREM_INDEX.md) also works without JavaScript.

## First edition and archived studies

The [first-edition guide](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/README.md) specifies the earlier build procedure and seven suites. For a direct replay from this repository, use

~~~sh
python -B -X utf8 checks/run.py dispersed
python -B -X utf8 checks/run.py spectrum
python -B -X utf8 checks/run.py all --jobs 3
~~~

The first two require only Python. The full run includes C11 programs with 128-bit integer support and CaDiCaL with textual LRAT output. See the original guide for the supported Windows toolchain and variables `CC` and `CADICAL`. The suite names are `dispersed`, `spectrum`, `gap`, `large`, `rank`, `supplement` and `height`. Their [original records](checks/reference/README.md) and [first-edition manifest](SHA256SUMS.txt) remain separate from the current certificate suite.

## Interpretation

A matched transcript verifies the specified finite calculation on its inputs. The passage from arbitrary speeds to those inputs belongs to the written proof. No script verifies a universal large-$`N`$ statement by exhaustive search. No proof assistant is required or claimed.

