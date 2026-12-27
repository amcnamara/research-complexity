"""Exact symbolic test of the edit implication for two ternary tables."""

from itertools import product


def run():
    # Table tuple A is two blocks of three bits; addresses are zero based.
    rows = list(product(range(3), repeat=2))
    patterns = [[((a >> x) & 1) | (((a >> (3+y)) & 1) << 1)
                 for x, y in rows] for a in range(64)]
    flats = [0, 7, 56, 63]
    edits = [(a, b) for a in range(64) for b in range(a)
             if (a ^ b) < 8 or (a ^ b) % 8 == 0]
    affine = {sum((d ^ ((a & m).bit_count() % 2)) << a for a in range(64))
              for m in range(64) for d in range(2)}
    totals = [0]*5
    for valid in range(1, 16):
        # Test all nonempty sets of admissible two-bit words, including
        # sets with no graphical interpretation.
        readable = [[(r, p) for r, p in enumerate(row) if (valid >> p) & 1]
                    for row in patterns]
        constraints = [(a, b, sum(1 << r for r, p in readable[a]
                                  if patterns[b][r] == p)) for a, b in edits]
        counters = [0]*5
        for selector in range(512):
            parent = list(range(64))

            def root(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            # Two rows of opposite colors reading unchanged, valid words
            # force equality of difference values at these two tuples.
            for a, b, mask in constraints:
                if mask & selector and mask & ~selector:
                    parent[root(a)] = root(b)
            parts = {}
            for a in range(64):
                parts[root(a)] = parts.get(root(a), 0) | (1 << a)
            # One free truth-table bit per part. Linear forms in these
            # bits are stored as masks, so this checks every solution.
            basis = [1 << root(a) for a in range(64)]
            c = int((selector & 0b100010001).bit_count() >= 2)
            need_more = False
            for a, choices in enumerate(readable):
                common = None
                for r, p in choices:
                    s = (selector >> r) & 1
                    bit = (s * basis[a]) ^ ((s ^ c) * basis[flats[p]])
                    if common is None:
                        common = bit
                    assert bit == common
                    assert bit ^ (s * basis[a]) == (s ^ c) * basis[flats[p]]
                    if bit != c * basis[a]:
                        need_more = True
            counters[0] += 1
            counters[1] += 2**len(parts)
            counters[2] += any(indicator not in affine for indicator in parts.values())
            counters[3] += need_more
            counters[4] += len(set(basis[a] for a in flats if valid >> patterns[a][0] & 1)) > 1
        totals = [t+c for t, c in zip(totals, counters)]
        if valid in (9, 15):
            print("valid mask", valid, counters)
    print("selector families, functions, nonlinear possible, swap fails, flat variation", totals)
    assert totals[0] == 15*512 and totals[3] > 0


def two_addresses():
    # Q contains both one-bit words. The two rows address different cells
    # and use different selectors. There is no nontrivial common edit.
    R = []
    for bits in [(0, 1), (1, 0)]:
        L = bits[0] & bits[1]
        pair = [x & (L ^ bits[x]) for x in range(2)]
        R.append(pair[0] ^ pair[1])
    assert R == [1, 0]
    print("two-address values of the joint sum", R)


def swaps():
    # Q = {00, 11}; the two special tuples force the selector to take
    # opposite values, though the table difference has value one on both.
    rows = list(product(range(3), repeat=2))
    def L(a):
        return int(a in (6, 1))
    outputs = {}
    for a in range(64):
        colors = {int(i == 0) for i, j in rows if (a >> i & 1) == (a >> (3+j) & 1)}
        if L(a):
            assert len(colors) == 1
        if colors:
            values = {s * L(a) for s in colors}
            assert len(values) == 1
            outputs[a] = values.pop()
    assert L(6) == L(1) == 1 and outputs[6] == 1 and outputs[1] == 0
    print("same difference, distinct required common entries", outputs[6], outputs[1])


if __name__ == "__main__":
    run()
    two_addresses()
    swaps()
