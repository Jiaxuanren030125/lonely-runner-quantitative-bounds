# C and Python row estimates for study G3

The replay compiles the C implementation with signed-overflow checks using the configured compiler. It supplies row estimates to the calculation in study G3.

For the complete `large` suite, run the following command from the repository root with Python assertions enabled.

```sh
python -B -X utf8 checks/run.py large --jobs 4
```

See the [reproduction guide](../../../../../README.md) for prerequisites and the scope of each check.
