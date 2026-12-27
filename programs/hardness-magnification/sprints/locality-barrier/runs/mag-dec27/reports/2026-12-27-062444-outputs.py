"""Finite checks for the fixed-output extension on a product of bucket choices.

Only old labels that vary on the product are needed. Each is identified by
the bit mask of the leaves below it. The empty choice in a bucket is zero.
Run with python3 -B. These checks use no MCSP oracle.
"""

from collections import Counter, defaultdict, deque
from itertools import product
from math import prod


def tree(start, size, depth, labels, left):
    """Return old activity and collect the old left children by depth."""
    if size == 1:
        root = 1 << start
    else:
        half = size // 2
        a = tree(start, half, depth + 1, labels, left)
        b = tree(start + half, size - half, depth + 1, labels, left)
        left[depth].append(a)
        root = a | b
    labels.append(root)
    return root


def assemble(sizes, groups):
    labels, outputs, choices = [], [], []
    start = 0
    for size in sizes:
        assert size >= groups
        choices.append([0] + [1 << j for j in range(start, start + size)])
        for j in range(groups):
            length = size // groups + (j < size % groups)
            left = defaultdict(list)
            root = tree(start, length, 0, labels, left)
            outputs.append([root])
            outputs.extend(left.values())
            start += length
    assert len(set(labels)) == len(labels)
    assert sum(map(len, outputs)) == start
    return labels, outputs, [sum(row) for row in product(*choices)]


def check_extensions(sizes, groups):
    """Implement OR outputs using balanced layers of fan-in at most arity."""
    labels, outputs, rows = assemble(sizes, groups)
    n = sum(sizes)
    assert len(rows) == prod(m + 1 for m in sizes)
    for arity in (2, 3, 4, 8, 16):
        gates, pins, signals = 0, 0, []
        for sources in outputs:
            assert all(v in labels for v in sources)
            queue = deque((v, 0) for v in sources)
            # Shorten only the first gate, then every remaining gate is full.
            while len(queue) > 1:
                count = 2 + (len(queue) - 2) % (arity - 1)
                gates += 1
                pins += count
                out, height = 0, 0
                for _ in range(count):
                    v, h = queue.popleft()
                    assert not (out & v)
                    out |= v
                    height = max(height, h + 1)
                queue.append((out, height))
            signal, height = queue[0]
            assert height == 0 or arity ** (height - 1) < len(sources) <= arity**height
            signals.append(signal)
        assert len(signals) + pins - gates == n
        assert gates == sum((len(a) + arity - 3) // (arity - 1) for a in outputs)
        if arity == 2:
            assert len(signals) + gates == n
        assert len({tuple(bool(v & x) for v in signals) for x in rows}) == len(rows)
    return len(rows)


def check_lists(sizes, groups):
    labels, _, rows = assemble(sizes, groups)
    codes = [sum(1 << j for j, v in enumerate(labels) if x & v) for x in rows]
    t, n = len(sizes), sum(sizes)
    for mask in range(1 << len(labels)):
        d = mask.bit_count()
        cells = Counter(c & mask for c in codes)
        assert len(cells) * t**t <= (t + d)**t
        if d < n:
            assert max(cells.values()) >= 2
        for ell in (1, 2, 4):
            successes = sum(min(ell, v) for v in cells.values())
            assert successes * t**t <= ell * (t + d)**t
    return 1 << len(labels)


if __name__ == "__main__":
    small = [(2, 3), (4, 4), (4, 5), (2, 2, 3)]
    print("fixed subsets", sum(check_lists(s, 2) for s in small))
    cases = [(s, 2) for s in small] + [
        ((m, m + 1), q) for q in range(2, 6) for m in range(q, 21)
    ] + [((127, 128), 2), ((257,), 3)]
    print("layouts", len(cases), "product words per arity",
          sum(check_extensions(s, q) for s, q in cases))
