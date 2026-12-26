"""Gate-level control for the two weight partitions, with free constants.

Bit w of a wire is its value at weight w on the chain 0^n, 10^(n-1), ... .
Template outputs are external wires. Count one circuit per template test,
including the full threshold table even when a particular wire goes unused.
"""

from dataclasses import dataclass


@dataclass
class Gates:
    ones: int
    binary: int = 0
    nots: int = 0

    def and2(self, a, b):
        self.binary += 1
        return a & b

    def or2(self, a, b):
        self.binary += 1
        return a | b

    def invert(self, wire):
        self.nots += 1
        return self.ones ^ wire

    def thresholds(self, wires):
        """Entry j is true when at least j wires are true, repetitions included."""
        row = [self.ones]
        for wire in wires:
            row.append(0)
            for j in range(len(row) - 1, 0, -1):
                row[j] = self.or2(row[j], self.and2(wire, row[j - 1]))
        return row


def select(n, d, first, inputs, t):
    """first=0 reserves weight n. The historical first=1 reserves weight 0."""
    g = Gates(inputs.ones, inputs.binary)
    starts = range(first, n + first, d)
    m = len(starts)
    cuts = [t[a] for a in starts[1:]]
    copies = []
    k = (m - 1).bit_length()
    for i in reversed(range(k)):
        count = g.thresholds(cuts + copies)
        bit = g.invert(count[m - (1 << i)])
        copies.extend([bit] * (1 << i))
    upper = g.thresholds(copies)
    masked_blocks = []
    for j, a in enumerate(starts):
        mask = g.and2(t[a], upper[m - 1 - j])
        assert upper[m - 1 - j] == (g.ones ^ t[starts[j + 1]] if j + 1 < m else g.ones)
        stop = min(a + d, n + 1)
        # The clamped selector can include n outside the last promise.
        promise = (1 << stop) - (1 << a)
        end = starts[j + 1] if j + 1 < m else n + 1
        assert mask == (1 << end) - (1 << a)
        assert mask & ~promise == (t[n] if first == 0 and j + 1 == m and n % d == 0 else 0)
        masked_blocks.append((mask, promise))
        high = 2 * n - a
        assert 0 <= high <= 3 * n
        assert 2 * n <= a + high and stop - 1 + high < 2 * n + d

    # At each weight test both extremes of every unconstrained wire.
    # Between them all patterns are covered since the final stage is positive.
    for endpoint in (0, g.ones):
        for target in (0, g.ones):
            if first:
                correct = target | endpoint
                correct = (correct & ~1) | (endpoint & 1)
            else:
                correct = (target & endpoint) | (t[n] & endpoint)
            for outside in (0, g.ones):
                check = Gates(g.ones, g.binary, g.nots)
                result = 0
                for mask, promise in masked_blocks:
                    answer = (correct & promise) | (outside & ~promise)
                    result = check.or2(result, check.and2(mask, answer))
                if first:
                    result = check.or2(endpoint, result)
                else:
                    result = check.and2(endpoint, check.or2(t[n], result))
                assert result == correct
                assert check.nots == k
                assert check.binary <= n*(n+1) + (k+1)*3*m*(3*m+1) + 3*m + 2
    return k


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    cases = 0
    max_k = 0
    for n in [*range(1, 65), 127, 128, 129]:
        g = Gates((1 << (n + 1)) - 1)
        t = g.thresholds([g.ones ^ ((1 << i) - 1) for i in range(1, n + 1)])
        for d in range(1, n + 1):
            for first in (0, 1):
                k = select(n, d, first, g, t)
                assert d * (1 << k) >= n
                assert k == 0 or d * (1 << (k - 1)) < n
                max_k = max(max_k, k)
                cases += 1
            # Hard cube control, including both ways to set the dummy inputs.
            for skip in (0, 1):
                free = 3 * ((d - 1 + 2 * skip) // 3)
                high = 2 * n - skip
                assert 0 <= high <= 4 * n - free
                for w in range(skip, free + 1 - skip):
                    assert 2 * n <= high + w < 2 * n + d
    print(f"{cases} partitions passed, maximum NOT count {max_k}")


if __name__ == "__main__":
    main()
