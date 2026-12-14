# Ternary section computations for study R

The programs construct complete rational sections, including both signs and the zero word. The runner repeats the rank-five scan and compares the output with the reference transcript. Counts include equivalent presentations of a section.

For the complete `rank` suite, run the following command from the repository root with Python assertions enabled.

```sh
python -B -X utf8 checks/run.py rank --jobs 4
```

See the [reproduction guide](../../README.md) for prerequisites and the scope of each check.
