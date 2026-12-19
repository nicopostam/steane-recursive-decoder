# Recursive Steane decoder

Start with the binary parity checks for a seven-qubit block. Tuple positions
run from qubit 1 to qubit 7. Read syndrome bits from top to bottom.

## Fresh setup in zsh

From this directory with Python 3.10 or newer, run

```zsh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[test]'
```

In a new shell, only repeat the activation step.

## Session 1

The package imports and all 27 tests collect. No tests pass yet because
the three functions are stubs. Implement only syndrome in src/steane/hamming.py.
Start with qubit 5, then try all ten syndrome cases. The last command runs
the entire suite.

```zsh
python -m pytest -q 'tests/test_hamming.py::test_syndrome[q5]'
python -m pytest -q tests/test_hamming.py::test_syndrome
python -m pytest -q
```
