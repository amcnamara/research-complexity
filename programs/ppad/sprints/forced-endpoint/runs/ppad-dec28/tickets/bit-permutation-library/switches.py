"""Enumerate tiny three-stage switch configurations and their predicate lists."""
from itertools import permutations, product
from math import factorial


def scatter(word, order):
    out = [None]*len(order)
    for i, j in enumerate(order):
        out[j] = word[i]
    return tuple(out)


def blocks(word, stage, q):
    # Network with two outside switches and q two-port middle switches.
    if stage == 1:
        return [tuple(word[h::q]) for h in range(q)]
    return [tuple(word[:q]), tuple(word[q:])]


def run(word, setting, q):
    queries = []
    for stage, bank in enumerate(setting):
        start = blocks(word, stage, q)
        end = [scatter(packet, ordering) for packet, ordering in zip(start, bank)]
        if stage == 1:
            start_pairs = [start[i:i+q//2] for i in range(0, q, q//2)]
            end_pairs = [end[i:i+q//2] for i in range(0, q, q//2)]
            # Pair of ports per middle switch, grouped without exceeding q.
            for i, (a, b) in enumerate(zip(start_pairs, end_pairs)):
                queries.append((stage, i, tuple(a), tuple(b)))
            word = tuple(x for row in zip(*end) for x in row)
        else:
            queries.extend((stage, i, a, b) for i, (a, b) in enumerate(zip(start, end)))
            word = end[0]+end[1]
    return word, queries


def check(q):
    n = 2*q
    ports = tuple(range(n))
    outer = list(product(permutations(range(q)), repeat=2))
    center = list(product(permutations(range(2)), repeat=q))
    canonical = {}
    all_configs = {}
    for s in product(outer, center, outer):
        perm, _ = run(ports, s, q)
        canonical.setdefault(perm, s)
        all_configs.setdefault(perm, []).append(s)
    assert len(canonical) == factorial(n)
    # perm[j] is the input at output port j, i.e. the inverse array.
    outputs = list(canonical)
    table = {}
    words = list(product(range(2), repeat=n))
    for j, p in enumerate(outputs):
        for x in words:
            y, tests = run(x, canonical[p], q)
            assert y == tuple(x[i] for i in p)
            for test in tests:
                table[test] = table.get(test, 0) | (1 << j)
    assert len(table) <= 7 * (1 << (2*q))
    # A test involving an interior block may name a packet not observed
    # above only if no input produces it. Each stage here is bijective.
    full = (1 << len(outputs))-1
    checked = 0
    maximum = 0
    for x in words:
        covers = {}
        right = {}
        for j, p in enumerate(outputs):
            y, tests = run(x, canonical[p], q)
            right[y] = right.get(y, 0) | (1 << j)
            common = full
            for test in tests:
                common &= table[test]
            assert common >> j & 1
            covers[y] = covers.get(y, 0) | common
            if sum(x) == n//2:
                maximum = max(maximum, common.bit_count())
            checked += 1
        assert right == covers

    # Deliberately give each block an independent choice of routing.
    # Find a false positive even under balanced data.
    error = False
    for p in outputs:
        for x in words:
            if sum(x) != n//2:
                continue
            y, tests = run(x, canonical[p], q)
            for alt in outputs:
                if y == tuple(x[i] for i in alt):
                    continue
                # Check each requested transition directly on the block.
                def permits(t, cfg):
                    s, i, a, b = t
                    if s != 1:
                        return scatter(a, cfg[s][i]) == b
                    base = i*(q//2)
                    return tuple(scatter(packet, cfg[s][base+r])
                                 for r, packet in enumerate(a)) == b
                if all(any(permits(test, cfg) for cfg in all_configs[alt]) for test in tests):
                    error = True
                    print("inconsistent control (inverse array, input, claimed output):", alt, x, y)
                    break
            if error:
                break
        if error:
            break
    assert error
    print("radix, permutations, tests appearing, input pairs, largest balanced intersection:",
          q, len(outputs), len(table), checked, maximum)


if __name__ == "__main__":
    check(2)
    check(3)
