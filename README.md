# Grade Calculator

A small Python project that assigns a letter grade based on marks.

## Grade scale

- 90–100: A
- 80–89: B
- 70–79: C
- 50–69: D
- Below 50: F

Marks outside 0–100 raise a `ValueError`.

## Run locally

```bash
pip install -r requirements.txt
flake8 .
pytest
```

## GitHub Actions

The workflow in `.github/workflows/python.yml` runs automatically on every push.
It installs the dependencies, checks code style with Flake8, and runs tests with
Pytest.
