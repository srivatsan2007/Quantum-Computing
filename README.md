# Quantum Project 1: GHZ State

A small Python project that builds a GHZ state ((|000> + |111>) / sqrt(2)),
draws the circuit, simulates it, and prints the measurement counts.

This is the first step in quantum programming: create a circuit, make a
superposition, entangle qubits, measure, and read the results.

The project has two forms: a command-line script (`ghz.py`) and a step-by-step
notebook (`ghz_notebook.ipynb`) in the style of the Qiskit tutorial
*Circuit basics*.

## Set up

You need Python 3.10 or newer.

```bash
cd quantum-project
py -3 -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
```

On macOS or Linux, use `python3 -m venv .venv` and `.venv/bin/python`.

## Run the script

```bash
# Default: 3 qubits, 1024 shots, text circuit drawing
.venv/Scripts/python.exe ghz.py

# 4 qubits, 2048 shots
.venv/Scripts/python.exe ghz.py -n 4 --shots 2048

# Shared 3-Light Indicator: X gate on qubit 1
.venv/Scripts/python.exe ghz.py --x 1

# Show a counts histogram (needs matplotlib)
.venv/Scripts/python.exe ghz.py --plot

# Draw the circuit with matplotlib
.venv/Scripts/python.exe ghz.py --mpl --plot

# Save the histogram as a PNG file, no window
.venv/Scripts/python.exe make_histogram.py
```

## Run the notebook

The notebook `ghz_notebook.ipynb` builds the same circuit one step at a time.
It has 11 sections: setup, circuit, H gate, two CNOT gates, measurement,
simulation, histogram, result check, and the two mini-projects.

It is already executed, so you can read the outputs and pictures without
running it. To open and run it yourself:

```bash
.venv/Scripts/python.exe -m pip install jupyterlab
.venv/Scripts/python.exe -m jupyterlab ghz_notebook.ipynb
```

Press `Shift+Enter` on each cell to run it. To run the whole notebook from the
terminal:

```bash
.venv/Scripts/python.exe -m jupyter nbconvert --execute --inplace ghz_notebook.ipynb
```

## What the code does

1. `QuantumCircuit(n, n)` creates `n` qubits and `n` classical bits.
2. `qc.h(0)` puts qubit 0 into an equal mix of 0 and 1.
3. `qc.cx(0, target)` for each other qubit copies qubit 0 into that qubit.
   The qubits are now entangled.
4. `qc.measure(...)` records each qubit into a classical bit.
5. `AerSimulator` runs the circuit many times ("shots"). Each run gives one
   3-bit result.

## Expected output

For 3 qubits, only `000` and `111` appear, each about 50% of the shots.
Results like `010` or `101` do not appear on an ideal simulator.

## Key terms

- **Qubit**: a quantum unit that starts in state |0>.
- **Classical bit**: a normal 0 or 1 that stores one measurement result.
- **Hadamard gate (H)**: makes an equal mix of 0 and 1.
- **CNOT gate (CX)**: flips the target qubit when the control qubit is 1.
- **Shots**: the number of times the circuit is simulated.

## Next steps from the plan

### 1. Shared 3-Light Indicator (done)

Use `--x` to put an X gate on one qubit before measurement. One of the three
lights stays on for one result, and off for the other.

```bash
.venv/Scripts/python.exe ghz.py --x 1
```

Qiskit writes qubit 0 on the right of the string. So:

| X gate on | Counts |
|-----------|--------|
| qubit 1 (middle) | `010` and `101` |
| qubit 0 (right) | `001` and `110` |
| qubit 2 (left) | `011` and `100` |

### 2. 4-Qubit Sync Circuit (done)

Use `-n 4`. The results are only `0000` and `1111`.

```bash
.venv/Scripts/python.exe ghz.py -n 4 --shots 2048
```

### 3. Qiskit tutorial notebook (done)

`ghz_notebook.ipynb` follows the *Circuit basics* tutorial style: build, draw,
simulate, and explain each step.

## Challenges and Limitations

- **Little-endian bit ordering:** Qiskit prints classical bitstrings from right to left (qubit `0` on the right, qubit `n-1` on the left). When applying an `X` gate to a single qubit, mapping the flipped qubit index to its position in the printed string requires `n - 1 - flip_qubit`.
- **Ideal simulator (no noise):** `AerSimulator` runs without gate errors, readout errors, or decoherence. On real quantum hardware, unexpected bitstrings would appear with small probabilities alongside the ideal GHZ outcomes.
- **Shot-to-shot variation:** Because each measurement shot is random, finite shot counts (for example, 1024 shots) produce splits close to 50/50 rather than an exact half-and-half split.
- **Environment setup & plotting:** Matplotlib circuit drawing requires `pylatexenc`, and in headless environments figures must be saved with Matplotlib's `Agg` backend (handled by `make_figures.py` and `make_histogram.py`).

## Acknowledgements

- Qiskit documentation and tutorials: used to learn the gate names, the
  simulator calls, and the drawing functions. The notebook follows the style
  of the Qiskit tutorial *Circuit basics*.
- Qiskit, Qiskit Aer, Matplotlib and pylatexenc: open-source libraries used
  by this project. Their licences apply to those packages.
- No other person's code was copied.

## Reproduce the results

All results in this project come from fixed code and the default random seed
of the simulator. The counts change a little from run to run. The pattern
(only `000` and `111`, each near 50%) stays the same.
