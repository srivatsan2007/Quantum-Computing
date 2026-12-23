"""Save all figures for the project report as PNG files.

Creates:
    figures/circuit_3q.png
    figures/circuit_4q.png
    figures/circuit_3q_x1.png
    figures/hist_3q.png
    figures/hist_4q.png
    figures/hist_3q_x1.png

Run:
    .venv/Scripts/python.exe make_figures.py
"""

import os

import matplotlib

matplotlib.use("Agg")  # no window; write files instead

import matplotlib.pyplot as plt
from qiskit import transpile
from qiskit.visualization import plot_histogram
from qiskit_aer import AerSimulator

from ghz import build_ghz

OUT_DIR = "figures"
os.makedirs(OUT_DIR, exist_ok=True)

simulator = AerSimulator()

cases = [
    ("3q", 3, None, 1024),
    ("4q", 4, None, 1024),
    ("3q_x1", 3, 1, 1024),
]

for name, n, flip, shots in cases:
    qc = build_ghz(n, flip)

    fig = qc.draw(output="mpl")
    fig.savefig(f"{OUT_DIR}/circuit_{name}.png", dpi=120, bbox_inches="tight")
    plt.close(fig)

    counts = simulator.run(transpile(qc, simulator), shots=shots).result().get_counts()
    counts = dict(sorted(counts.items()))

    title = f"GHZ state, {n} qubits ({shots} shots)"
    if flip is not None:
        title = f"X gate on qubit {flip}, {n} qubits ({shots} shots)"

    hist = plot_histogram(counts, title=title)
    hist.savefig(f"{OUT_DIR}/hist_{name}.png", dpi=120, bbox_inches="tight")
    plt.close(hist)

    print(f"{name}: {counts}")

print(f"Saved figures to {OUT_DIR}/")
