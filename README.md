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

## Progress

All 66 tests through logical_bit pass. Run them with
`python -m pytest -q tests/test_hamming.py tests/test_pauli.py tests/test_decoder.py`.

Next, implement `logical_pauli` in `src/steane/decoder.py`. Correct the X and Z
components independently, verify both residual syndromes vanish, and map the
two logical bits back to one Pauli. Run `python -m pytest -q tests/test_logical_pauli.py`.
