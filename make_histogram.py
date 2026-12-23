"""Save the GHZ measurement histogram as a PNG file.

Run:
    .venv/Scripts/python.exe make_histogram.py
"""

import matplotlib

matplotlib.use("Agg")  # no window; write a file instead

import matplotlib.pyplot as plt
from qiskit.visualization import plot_histogram

from ghz import build_ghz, AerSimulator, transpile

qc = build_ghz(3)
counts = AerSimulator().run(transpile(qc, AerSimulator()), shots=1024).result().get_counts()

figure = plot_histogram(counts, title="GHZ state, 3 qubits (1024 shots)")
figure.savefig("ghz_histogram.png", dpi=120, bbox_inches="tight")
plt.close(figure)
print("Saved ghz_histogram.png")
print("Counts:", dict(sorted(counts.items())))
