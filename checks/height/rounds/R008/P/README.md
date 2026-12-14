# Ten-group height replay for study H

Run the suite from the repository root to repeat the finite part of the height theorem. It checks the logical proof traces and compares accelerated and plain trial division. The analytic tail invokes the prime estimate cited in study H.

For the complete `height` suite, run the following command from the repository root with Python assertions enabled.

```sh
python -B -X utf8 checks/run.py height --jobs 4
```

See the [reproduction guide](../../../../../README.md) for prerequisites and the scope of each check.
