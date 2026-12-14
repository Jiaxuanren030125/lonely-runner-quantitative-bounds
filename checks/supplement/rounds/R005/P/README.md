# Finite prime tests for study P1

The runner checks the quartic case and performs the even and triadic prime tests up to 100,000,000. The divisor hypotheses and the arguments outside the computed ranges appear in P1.

For the complete `supplement` suite, run the following command from the repository root with Python assertions enabled.

```sh
python -B -X utf8 checks/run.py supplement --jobs 4
```

See the [reproduction guide](../../../../../README.md) for prerequisites and the scope of each check.
