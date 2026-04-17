# smoketest-greet

Throwaway repo for ST#11 — validates T2.1 (reviewer structured output).

A trivial Python module with a single function `greet(name)` that returns a greeting.

## API

```python
greet(name, *, formal=False)
```

| Argument | Default | Behavior |
|----------|---------|----------|
| `name`   | —       | Name to greet |
| `formal` | `False` | When `True`, returns `"Good day, {name}."` instead of `"Hello, {name}!"` |

Backwards-compatible: existing `greet(name)` calls are unchanged.

## Usage

```python
from greet import greet

greet("Ada")           # "Hello, Ada!"
greet("Ada", formal=True)  # "Good day, Ada."
```

## Enhancements completed

1. Added `formal=True` option — returns `"Good day, {name}."` (PR #1).
2. Unit tests covering both modes in `test_greet.py` (PR #2).
