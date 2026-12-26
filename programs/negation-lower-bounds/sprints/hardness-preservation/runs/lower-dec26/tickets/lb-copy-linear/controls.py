"""Exhaust the rank, saturation and cut steps on small circuits."""

from itertools import combinations, product


def check_ranks():
    tested = pinned = ties = 0
    # Two gates, three inputs, both constants. Wires may be repeated.
    for a, b, x in product(range(5), range(5), range(2)):
        for c, d, y in product(range(6), range(6), range(2)):
            edges = [(a, b, x), (c, d, y)]
            for colors in product(range(1, 4), repeat=3):
                tested += 1
                colors = colors + (0, 4)
                src = list(range(5))
                touched = set()
                for i, j, use_or in edges:
                    a0, a1 = src[i], src[j]
                    if colors[a0] == colors[a1] and a0 != a1:
                        assert a0 < 3 and a1 < 3
                        touched.update((a0, a1))
                    right = colors[a0] < colors[a1] if use_or else colors[a0] > colors[a1]
                    src.append(a1 if right else a0)
                ties += bool(touched)
                for r in range(1, 4):
                    free = [i for i in range(3) if colors[i] == r and i not in touched]
                    for word in product((0, 1), repeat=len(free)):
                        z = [int(v > r) for v in colors]
                        for i, bit in zip(free, word):
                            z[i] = bit
                        for i, j, use_or in edges:
                            z.append(z[i] | z[j] if use_or else z[i] & z[j])
                            assert z[-1] == z[src[len(z)-1]]
                        pinned += 1
    print("ranked DAGs, with a distinct-source tie, completions", tested, ties, pinned)


def selector(gates, data, guards):
    # Inputs 0,1,2 are sites, input 3 is constant zero.
    a = v = 3

    def emit(i, j, use_or):
        gates.append((i, j, use_or))
        return 11 + len(gates) - 1

    for z, c in zip(data, guards, strict=True):
        overflow = emit(a, c, False)
        left = emit(v, overflow, True)
        picked = emit(c, z, False)
        v = emit(left, picked, True)
        a = emit(a, c, True)
    return v


def check_cuts():
    gates = []
    shared = selector(gates, (0, 1, 2), (4, 5, 6))
    out = selector(gates, (0, shared, 1, 2), (7, 8, 9, 10))
    # Bit-sliced truth tables on the three sites.
    table = tuple(sum(1 << i for i in range(8) if (i >> j) & 1) for j in range(3))
    zero, one = 0, 255
    permitted = {zero, one, *table}

    def evaluate(word, forced):
        z = list(table) + [zero] + [one if c else zero for c in word]
        for i, j, use_or in gates:
            value = z[i] | z[j] if use_or else z[i] & z[j]
            z.append(forced.get(len(z), value))
        return z

    transmitted = restored = uncovered = 0
    for word in product(range(2), repeat=7):
        values = evaluate(word, {})
        assert set(values) <= permitted
        if values[out] not in table:
            continue
        transmitted += 1
        site = table.index(values[out])
        # Try every two internal gates, including nested cuts.
        for cuts in combinations(range(11, len(values)), 2):
            fixed = {g: one if values[g] & 128 else zero for g in cuts}
            after = evaluate(word, fixed)[out]
            assert values[out] | after == after
            # Verify every word on which these cut values already hold.
            stable = one
            for g in cuts:
                stable &= ~(fixed[g] ^ values[g])
            assert (values[out] ^ after) & stable == 0
            restored += 1
            if stable & (1 << (7 ^ (1 << site))):
                assert values[out] == after
                uncovered += 1
    print("transmitting settings, cut pairs, uncovered", transmitted, restored, uncovered)


if __name__ == "__main__":
    check_ranks()
    check_cuts()
