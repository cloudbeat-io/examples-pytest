# Running from CloudBeat paltform

## Dependencies

When executed from the CloudBeat platform, dependencies are installed automatically based on the files present in the project root:

| Files Present | Install Command |
|---|---|
| Both `pyproject.toml` & `requirements.txt` | `python -m pip install . -r requirements.txt` |
| Only `pyproject.toml` | `python -m pip install .` |
| Only `requirements.txt` | `python -m pip install -r requirements.txt` |

> **Note:** If both files exist, dependencies from both sources will be merged. Make sure they don't conflict with each other.

# Running locally

## Installation
```
python -m venv env && env\scripts\activate
pip install -r requirements.txt
```

## Running Tests

### run all tests
```
pytest
```

### run all tests in parallel
```
pytest -n 2
```

### run a single test set
```
pytest -v -s tests/test_login.py
```
