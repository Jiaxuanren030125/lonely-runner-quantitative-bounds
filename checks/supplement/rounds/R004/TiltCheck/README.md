# Interval verifier for study G2

This verifier checks the sibling TiltReview certificate over 18 ranges and 45,611 bands. Its smallest comparison margin is 22,696 units. The theorem also needs the analytic steps in G2.

For the complete `supplement` suite, run the following command from the repository root with Python assertions enabled.

```sh
python -B -X utf8 checks/run.py supplement --jobs 4
```

See the [reproduction guide](../../../../../README.md) for prerequisites and the scope of each check.
