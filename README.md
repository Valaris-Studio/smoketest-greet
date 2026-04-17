# smoketest-greet

Throwaway repo for ST#11 — validates T2.1 (reviewer structured output).

A trivial Python module with a single function `greet(name, formal=False)` that returns a greeting.

## Usage

```python
from greet import greet

greet("Ada")              # "Hello, Ada!"
greet("Ada", formal=True) # "Good day, Ada."
```

## Running tests

```bash
pytest
```

Tests are in `test_greet.py` at the repo root and cover both informal (default) and formal modes.

## Completed enhancements

1. Added `formal=True` option — returns `"Good day, {name}."` instead of `"Hello, {name}!"` (backwards-compatible).
2. Added `test_greet.py` with pytest-style tests covering both modes.
