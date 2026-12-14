# Reproduce the finite computations

Run from the root of the repository or extracted [source release](../Ren-Lonely-Runner-LaTeX-and-Checks.zip). Keep Python assertions enabled.

```sh
python -B -X utf8 checks/run.py dispersed
python -B -X utf8 checks/run.py spectrum
python -B -X utf8 checks/run.py all --jobs 4
```

The first two commands use the Python standard library. The full run also requires a C11 compiler with 128-bit integer support and CaDiCaL capable of textual LRAT output. See the [main guide](../README.md) for dependencies, the seven suite names and the results checked. The nested round names preserve the relative paths used by the original programs. A directory containing a transcript or certificate should be read with its verifier and the relevant proof.

These programs check finite inputs. The [research report](../Ren-Lonely-Runner-Report.pdf) separates those computations from the reductions and external mathematical inputs.
