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

270 tests pass through physical recovery.
Next, implement `inverse_encode` in `src/steane/circuits.py`. Run
`python -m pytest -q tests/test_inverse_encode.py`, then `python -m pytest -q`.

Create a `random.Random(42)` generator once and reuse it across trials.
`steane.noise.sample_error(p, rng)` independently draws I, X, Y, Z with
probabilities 1-p, p/3, p/3, p/3 on each data qubit. Keep the sampled
pattern for verification. Recovery should only use measured syndromes.

Mathematical qubit 1 maps to tuple index 0 and Qiskit qubit 0. Qiskit
prints basis labels with qubit 0 on the right. With one classical register
and qubit i measured into bit i, reverse a displayed measurement string
to read it in our tuple order. Leave this preparation circuit unmeasured.
