# Endpoint calculation and checker for study G3

The runner regenerates the arithmetic transcript and compares it with the archived values. A separate checker reconstructs the subdivision with 2,564 terminal cells. The bound at 0.508/n assumes n is at least exp(exp(1000)).

For the complete `large` suite, run the following command from the repository root with Python assertions enabled.

```sh
python -B -X utf8 checks/run.py large --jobs 4
```

See the [reproduction guide](../../../../../README.md) for prerequisites and the scope of each check.
