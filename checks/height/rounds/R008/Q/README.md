# Second implementation of certificate checks for study H

These programs recompute budgets, costs and prime estimates. The packing verifier reads the two sets of compressed witnesses and checks them without importing the generating modules from the same round.

For the complete `height` suite, run the following command from the repository root with Python assertions enabled.

```sh
python -B -X utf8 checks/run.py height --jobs 4
```

See the [reproduction guide](../../../../../README.md) for prerequisites and the scope of each check.
