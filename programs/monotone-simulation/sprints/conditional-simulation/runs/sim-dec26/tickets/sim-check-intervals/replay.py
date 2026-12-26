"""Exhaust the actual selector DAG with independent data inputs for the bands."""

from bisect import bisect_right
from functools import reduce
from itertools import combinations


class Circuit:
    """Wire 0 is false, 1 is true. Every further gate gets its own wire."""

    def __init__(self, inputs):
        self.base = inputs + 2
        self.gates = []

    def emit(self, op, *args):
        wire = self.base + len(self.gates)
        assert op in {"AND", "OR", "NOT"} and len(args) == (1 if op == "NOT" else 2)
        assert all(0 <= a < wire for a in args)
        self.gates.append((op, args))
        return wire

    def truth_tables(self):
        # Each bit position is a separate joint assignment of data and x.
        width = 1 << (self.base - 2)
        ones = (1 << width) - 1
        values = [0, ones]
        for i in range(self.base - 2):
            half_period = 1 << (1 << i)
            values.append((ones // (half_period + 1)) * half_period)
        for op, args in self.gates:
            a = values[args[0]]
            if op == "NOT":
                values.append(ones ^ a)
            elif op == "AND":
                values.append(a & values[args[1]])
            else:
                values.append(a | values[args[1]])
        return values


def compile_selector(n, starts):
    k = len(starts)
    # Low k bits encode arbitrary data. Remaining bits are original inputs.
    dag = Circuit(k + n)
    gate = dag.emit
    thresholds = [1] + [0] * n
    for i in range(1, n + 1):
        for j in range(i, 0, -1):
            use = gate("AND", i + k + 1, thresholds[j - 1])
            thresholds[j] = gate("OR", thresholds[j], use)
    assert len(dag.gates) == n * (n + 1)

    active = [thresholds[1]]
    digits = []
    for bit in reversed(range((k - 1).bit_length())):
        # Refine each live prefix into its even and (when present) odd child.
        stride = 1 << bit
        cuts = starts[stride::2 * stride]
        right = [gate("AND", active[i], thresholds[a]) for i, a in enumerate(cuts)]
        low = gate("NOT", reduce(lambda u, v: gate("OR", u, v), right))
        digits.append(low)
        refined = []
        for i, r in enumerate(right):
            refined.extend([gate("AND", active[i], low), r])
        active = refined + active[len(right):]
    assert len(active) == k
    assert len(dag.gates) == n * (n + 1) + 3 * (k - 1)

    terms = [gate("AND", a, i + 2) for i, a in enumerate(active)]
    output = reduce(lambda u, v: gate("OR", u, v), terms)
    assert len(dag.gates) == n * (n + 1) + 5 * k - 4
    assert sum(op == "NOT" for op, _ in dag.gates) == (k - 1).bit_length()
    return dag, digits, active, output


def check(n, starts):
    k = len(starts)
    dag, digits, active, output = compile_selector(n, starts)
    table = dag.truth_tables()
    # Independent oracle indexed by the raw Hamming weight and start list.
    lanes = 1 << k
    full = (1 << lanes) - 1
    data = [sum(((y >> i) & 1) << y for y in range(lanes)) for i in range(k)]
    for x in range(1 << n):
        def block(wire):
            return (table[wire] >> (x * lanes)) & full

        rank = bisect_right(starts, x.bit_count()) - 1
        assert block(output) == (0 if rank < 0 else data[rank]), (n, starts, x)
        for i, wire in enumerate(active):
            assert block(wire) == (full if rank == i else 0), (n, starts, x, i)
        for bit, wire in enumerate(reversed(digits)):
            # At zero the guard kills every branch, so all NOTs return true.
            assert block(wire) == (0 if (max(rank, 0) >> bit) & 1 else full)
    return 1 << (n + k)


def main():
    if not __debug__:
        raise SystemExit("run without -O")
    partitions = assignments = 0
    for n in range(1, 10):
        for k in range(1, n + 1):
            for tail in combinations(range(2, n + 1), k - 1):
                assignments += check(n, (1,) + tail)
                partitions += 1
    print(f"{partitions} partitions, {assignments} joint assignments, n = 1..9")


if __name__ == "__main__":
    main()
