# Counting estimates and certificate readers for study H

This directory contains the arithmetic bounds and the readers for both sets of compressed integer certificates. The files in pack and after are inputs to the exact checks. The independent verifier is in the sibling Q directory.

For the complete `height` suite, run the following command from the repository root with Python assertions enabled.

```sh
python -B -X utf8 checks/run.py height --jobs 4
```

See the [reproduction guide](../../../../../README.md) for prerequisites and the scope of each check.
