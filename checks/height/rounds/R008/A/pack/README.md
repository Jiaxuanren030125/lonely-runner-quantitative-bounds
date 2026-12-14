# Sixty-two packing certificates for study H

Each compressed JSON record is indexed by the total runner count. The integer verifier in the parent directory checks these witnesses. A separate implementation in the Q directory checks both this batch and the twelve refined instances.

For the complete `height` suite, run the following command from the repository root with Python assertions enabled.

```sh
python -B -X utf8 checks/run.py height --jobs 4
```

See the [reproduction guide](../../../../../../README.md) for prerequisites and the scope of each check.
