# Reference logs for seven numerical suites

These are successful example runs. Some used a different worker count. The height log was captured from the ten-group replay directly. Runtime details such as the compiler hash may vary between systems.

To regenerate all seven groups, run the following command from the repository root with Python assertions enabled.

```sh
python -B -X utf8 checks/run.py all --jobs 4
```

See the [reproduction guide](../../README.md) for prerequisites and the scope of each check.
