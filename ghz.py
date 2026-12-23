"""Project 1: First Quantum Circuit & GHZ State.

Builds an n-qubit GHZ state -- (|000...0> + |111...1>) / sqrt(2) -- draws the
circuit, simulates it, and prints the measurement counts.

Also builds the "Shared 3-Light Indicator": the same circuit with an X gate on
one qubit before measurement. The results then move to two mixed strings.

Run:
    python ghz.py                 # 3 qubits, 1024 shots, text drawing
    python ghz.py -n 4 --shots 2048
    python ghz.py --x 2           # flip qubit 2 (Shared 3-Light Indicator)
    python ghz.py --mpl           # matplotlib drawing (needs matplotlib)
"""

import argparse

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram


def build_ghz(n: int, flip_qubit: int | None = None) -> QuantumCircuit:
    """Return an n-qubit GHZ circuit with measurement on every qubit.

    If flip_qubit is set, an X gate flips that qubit before measurement.
    """
    qc = QuantumCircuit(n, n)

    # Step 1: put qubit 0 into an equal mix of 0 and 1.
    qc.h(0)
    qc.barrier()

    # Step 2: link every other qubit to qubit 0 so all values match.
    for target in range(1, n):
        qc.cx(0, target)

    # Optional: flip one qubit, as in the Shared 3-Light Indicator.
    if flip_qubit is not None:
        qc.x(flip_qubit)

    qc.barrier()

    # Step 3: record each qubit result into a classical bit.
    qc.measure(range(n), range(n))
    return qc


def expected_results(n: int, flip_qubit: int | None) -> set[str]:
    """Return the bit strings that an ideal simulator can produce.

    Qiskit writes the string as qubit n-1 first and qubit 0 last.
    """
    if flip_qubit is None:
        return {"0" * n, "1" * n}

    position = n - 1 - flip_qubit
    zeros = list("0" * n)
    zeros[position] = "1"
    ones = list("1" * n)
    ones[position] = "0"
    return {"".join(zeros), "".join(ones)}


def run(
    n: int,
    shots: int,
    use_mpl: bool,
    show_plot: bool,
    flip_qubit: int | None = None,
) -> dict:
    qc = build_ghz(n, flip_qubit)

    title = f"GHZ circuit with {n} qubits"
    if flip_qubit is not None:
        title += f" (X on qubit {flip_qubit})"
    print(f"\n=== {title} ===")
    print(qc.draw(output="mpl") if use_mpl else qc.draw(output="text"))

    simulator = AerSimulator()
    compiled = transpile(qc, simulator)
    counts = simulator.run(compiled, shots=shots).result().get_counts()

    # Sort so the printed order is stable.
    counts = dict(sorted(counts.items()))

    print(f"=== Measurement counts ({shots} shots) ===")
    for bits, count in counts.items():
        share = 100 * count / shots
        print(f"  {bits}: {count:5d}  ({share:5.1f}%)")

    expected = expected_results(n, flip_qubit)
    unexpected = [b for b in counts if b not in expected]
    if unexpected:
        print(f"Unexpected results: {unexpected}")
    else:
        missing = expected - set(counts)
        if missing:
            print(f"Missing expected results: {sorted(missing)}")
        else:
            print(f"OK: only {' and '.join(sorted(expected))} appeared.")

    if show_plot:
        plot_histogram(counts, title=title)
        import matplotlib.pyplot as plt

        plt.show()

    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description="Build and simulate a GHZ state.")
    parser.add_argument("-n", "--qubits", type=int, default=3, help="number of qubits (default 3)")
    parser.add_argument("--shots", type=int, default=1024, help="simulation shots (default 1024)")
    parser.add_argument("--mpl", action="store_true", help="draw the circuit with matplotlib")
    parser.add_argument("--plot", action="store_true", help="show a counts histogram")
    parser.add_argument(
        "--x",
        type=int,
        metavar="QUBIT",
        help="add an X gate on this qubit before measurement",
    )
    args = parser.parse_args()

    if args.qubits < 2:
        parser.error("use at least 2 qubits")
    if args.x is not None and not 0 <= args.x < args.qubits:
        parser.error(f"--x must be between 0 and {args.qubits - 1}")

    run(args.qubits, args.shots, args.mpl, args.plot, args.x)


if __name__ == "__main__":
    main()
