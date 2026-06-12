# Python CLI Validator Tool

A simple, extensible command-line tool that runs modular checks on a target string and reports pass/fail results.

## Project Structure

```
├── main.py          # CLI entry point
├── checks/          # Modular check plugins
│   ├── __init__.py
│   ├── not_empty.py
│   ├── min_length.py
│   └── no_spaces.py
├── tests/           # Test suite
│   ├── test_checks.py
│   └── test_main.py
├── requirements.txt
├── PRD.md
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Run all checks
python main.py --target hello

# Run specific checks
python main.py --target hello --checks not_empty,min_length

# Short flags
python main.py -t "myvalue" -c all
```

## Example Output

```
Running 3 check(s) on: 'hello'

  ✔  [not_empty] Target is not empty.
  ✔  [min_length] Length OK (5 chars).
  ✔  [no_spaces] No spaces found.

Results: 3/3 passed
```

## Adding a New Check

1. Create `checks/my_check.py`
2. Define `NAME = "my_check"` and `run(target: str) -> dict`
3. Return `{"name": NAME, "passed": bool, "message": str}`

```python
NAME = "my_check"

def run(target: str) -> dict:
    passed = target.startswith("hello")
    return {
        "name": NAME,
        "passed": passed,
        "message": "Starts with 'hello'." if passed else "Does not start with 'hello'.",
    }
```

It will be auto-discovered when using `--checks all`.

## Running Tests

```bash
pytest tests/
```

## Exit Codes

| Code | Meaning |
|------|---------|
| `0`  | All checks passed |
| `1`  | One or more checks failed |
