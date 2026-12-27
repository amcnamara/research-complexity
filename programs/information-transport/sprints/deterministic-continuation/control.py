"""Exact small MCSP and integer checks for the late suffix control."""
from itertools import combinations_with_replacement


def tables(n, budget):
    length = 1 << n
    mask = (1 << length) - 1
    inputs = {sum(((x >> j) & 1) << x for x in range(length))
              for j in range(n)}
    available = frozenset(inputs | {0, mask})
    levels = [{available}]
    outputs = set(available)
    for depth in range(budget):
        nxt = set()
        for wires in levels[-1]:
            new = {mask ^ a for a in wires}
            for a, b in combinations_with_replacement(wires, 2):
                new.update((a & b, a | b))
            outputs.update(new)
            if depth + 1 < budget:
                nxt.update(wires | {v} for v in new - wires)
        levels.append(nxt)
    return outputs


def test():
    # Bit i is the output at address i. High bits are late.
    yes = tables(3, 3)
    rows = [{s for s in range(16) if (p | s << 4) in yes}
            for p in range(16)]
    assert any(a - b and b - a for a in rows for b in rows)
    print("Exact three-input tables at budget three", len(yes))
    # Use ceil(log2 S) for the numerator to keep this test integral.
    for n in (128, 192, 256):
        for s in (n*n, 2*n*n, 4*n*n):
            assert n*n <= s <= 1 << (n//8)
            length = 1 << (n//2)
            r = (16*s*(s-1).bit_length() + n - 1)//n
            wires = n + s + 2
            # comb(length, r) >= floor(length/r)**r.
            lower = ((length//r).bit_length() - 1) * r
            upper = wires.bit_length() + (3*wires*wires).bit_length() * s
            assert lower > upper
    print("Nine integer counting controls passed")


if __name__ == "__main__":
    test()
