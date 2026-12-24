# Recursive Steane decoder

This project models one Steane block in Qiskit and uses classical Pauli
decoding to study concatenation under independent depolarizing data noise.
For the mathematical derivations, numerical tables and report outline see
[the LaTeX handoff](LATEX_HANDOFF.md).

## Fresh setup in zsh

From this directory with Python 3.10 or newer, run

```zsh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[test,plots]'
```

In a new shell, only repeat the activation step.

## Reproduce the experiments

Run these commands from the project root. The scripts save results beside
their source. To skip interactive display use `export MPLBACKEND=Agg`.

```zsh
python -m pytest -q
python experiments/failure_curves.py
python experiments/threshold.py
python experiments/compare_sampling.py
python experiments/plot_sampling.py
python experiments/asymptotic.py
python experiments/complexity.py
```

## Conventions

Create a `random.Random(42)` generator once and reuse it across trials.
`steane.noise.sample_error(p, rng)` independently draws I, X, Y, Z with
probabilities 1-p, p/3, p/3, p/3 on each data qubit. Keep the sampled
pattern for verification. Recovery should only use measured syndromes.

Mathematical qubit 1 maps to tuple index 0 and Qiskit qubit 0. Qiskit
prints basis labels with qubit 0 on the right. With one classical register
and qubit i measured into bit i, reverse a displayed measurement string
to read it in our tuple order. Leave this preparation circuit unmeasured.

## Threshold experiment

Run `python experiments/threshold.py` to compare the one-level crossing
(8.10818962%) with the asymptotic threshold (9.68943590%). These values
assume independent depolarizing data errors and ideal recovery.

For either binary component the initial error rate is q = 2p/3. Disjoint
blocks remain independent. The 128 binary inputs give failure counts
(0, 0, 21, 7, 28, 0, 7, 1) in order of increasing weight. Weighting each
entry by q^w (1-q)^(7-w) gives the next component error rate q'.
In terms of bias t = 1 - 2q, this simplifies to t' = (7t^3 - 3t^7)/4.
The nontrivial positive fixed point satisfies 3t^4 + 3t^2 - 4 = 0.
Above this bias, the iteration increases to 1. Below it, positive biases
decrease to 0. The physical threshold follows from p = 3(1-t)/4.

The two components can be correlated. Their union has probability between
q and 2q by symmetry, so total failure tends to zero exactly when q does.
Use the full distribution to compute actual failure probabilities.

## Monte Carlo comparison

Run `python experiments/compare_sampling.py` for 10,000 trials per setting.
Then run `python experiments/plot_sampling.py` with the plots extra installed.
The CSV and PNG are saved beside the scripts. Each trial draws a fresh
physical pattern on 7^depth qubits and counts any nonidentity logical output.
Distinct seeds are recorded per setting. Both calculations use the same
single-block decoder, so this checks probability propagation and sampling.

The exact value lies inside 11 of 12 pointwise 95% Wilson intervals. At
5% noise and depth 1 the estimate was 3.83% versus 3.4361% predicted.
Pointwise intervals do not guarantee simultaneous coverage of all settings.

## Low-noise behavior

For fixed depth L, let d = 2^L. The smallest failing patterns use d leaves.
Each of the d−1 branching nodes selects two of its seven children. The
leaves must all have an X component or all have a Z component. Counting the
all-Y labeling once gives 21^(d−1) times (2^(d+1)−1) minimum failures.
Thus the leading term in the failure probability is A_L p^d with
A_L = (2·14^d − 7^d)/21. At L=1 this gives 49/3.

[asymptotic.py](experiments/asymptotic.py) evaluates 41 probabilities from
10⁻⁶ through 10⁻² per depth. Log–log fits on the lowest decade give slopes
1.00000, 1.99999, 3.99998, 7.99995 and 15.99991. See the
[data](experiments/asymptotic.csv) and [vector figure](experiments/asymptotic.pdf).

![Low-noise scaling and agreement with the leading term](experiments/asymptotic.png)

## Computational cost

For N = 7^L data qubits, one pattern visits (N−1)/6 seven-qubit blocks.
The decoder uses Θ(N) work and Θ(N) space including level strings. M
sequential Monte Carlo trials use Θ(MN) work and Θ(N) peak space.
The probability method computes a distribution for a specified noise model.
It builds the 16,384-entry table once and makes L updates with fixed work
per update, or Θ(log N) fixed-precision arithmetic after setup. It retains
the same table and a constant number of probabilities at every depth.

[complexity.py](experiments/complexity.py) reports median seconds per call
over seven batches. Vertical bars show the measured range. At p=0.10 the
log–log slopes were 1.027 for one pattern versus N, 1.020 for 32 trials
versus N and 1.010 versus M at depth 3. Table setup took 444 ms and the
cached calculation cost about 4.03 ms per additional level on this machine.
See the [timings](experiments/complexity.csv) and [vector figure](experiments/complexity.pdf).

![Runtime versus data qubits, Monte Carlo trials and depth](experiments/complexity.png)
