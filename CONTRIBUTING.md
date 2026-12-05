# Contributing

- Standard library only.
- Every public function and method has a docstring that says what it returns or raises.
- Every module `inventory/<name>.py` has its tests in `tests/test_<name>.py`, covering
  the normal case, the edges (zero, exactly at a limit) and each error it raises.
- Names are spelled out: no single-letter or abbreviated names outside comprehensions.
- Money is integer cents, never floats.
