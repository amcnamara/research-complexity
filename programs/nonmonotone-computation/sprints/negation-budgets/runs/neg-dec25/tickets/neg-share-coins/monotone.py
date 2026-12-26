"""Finite checks for the two-round monotone reader and its prefix tests."""
from itertools import product

from check_shared_negations_on_matching_products import pack
from graphic_nullity_gates_for_bipartite_matching_witnesses import GateList, sorted_counts


labels = list(range(13)) + [2*i % 13 for i in range(13)] + [0, 3]
pairs = list(zip(labels, labels[1:]))
assert len({frozenset(p) for p in pairs}) == len(pairs) == 27
assert all(i != j for i, j in pairs)
bits = 26*3 + 28


def reader(kept, default):
    """Ballot is majority of three. Its rank is its first input."""
    c = GateList(bits+13)
    address = list(range(bits, bits+13))
    selected = [address[i] for i in labels]
    many = sorted_counts(c, address)[0][2]
    y = [c.both(selected[e], 78+e) for e in range(28)]
    free = c.either(many, c.either(y[26], y[27]))

    def group(start):
        positions = range(start, start+13)
        enable = c.fold(14, (y[e] for e in positions), 0)
        r, b, d = [c.fold(14, (c.both(selected[e], 3*e+j) for e in positions), 0)
                   for j in range(3)]
        low = c.either(r, c.both(enable, c.both(b, d)))
        high = c.both(r, c.both(enable, c.either(b, d)))
        return r, [low, high]

    parts = [group(0), group(13)]
    even, _ = sorted_counts(c, [p[0] for p in parts])

    def odd(g):
        out = c.either(even[g+1], c.both(even[g], free))
        for i, (_, row) in enumerate(parts):
            for j, wire in enumerate(row):
                rest = [c.one, parts[1-i][0], c.zero][max(0, g-j)]
                out = c.either(out, c.both(wire, rest))
        return out

    cuts = [p for j in range(3) for p in (even[j], odd(j))]
    assert not c.inversions
    # The six original scores now describe one kept and one flat pair.
    f = [0] + [b if kept == i else default for i in range(2) for b in (1, 0)] + [1]
    assert all(x <= y for i, (x, y) in enumerate(zip(f, f[1:])) if i != 1+2*kept)
    score = [b + 2*(j >= 2+2*kept) for j, b in enumerate(f)]
    assert sorted(set(score)) == list(range(4)) and score == sorted(score)
    low, split, high = (cuts[score.index(j)] for j in range(1, 4))
    output = c.either(high, c.both(low, c.gate(1, (split,))))
    assert len(c.inversions) == 1
    return c, output, cuts


def on_path():
    library = [reader(i, b) for i, b in product(range(2), repeat=2)]
    addresses = pack(range(1 << 13), 13)
    mask = (1 << (1 << 13))-1
    many = mask ^ (1 + sum(1 << (1 << i) for i in range(13)))
    failed = 0
    for w, (i, j) in enumerate(pairs):
        live = [6 if e >= w else 1 for e in range(26)]  # yes or no majority
        x = [mask if n >> b & 1 else 0 for n in live for b in range(3)]
        x += [mask if e <= w+1 else 0 for e in range(28)]
        target = many | addresses[i] | addresses[j]
        missed = 0
        for c, out, cuts in library:
            v = c.evaluate(x+addresses, mask)
            assert all(v[b] & ~v[a] == 0 for a, b in zip(cuts, cuts[1:]))
            assert v[cuts[1]] ^ v[cuts[2]] ^ v[cuts[3]] ^ v[cuts[4]] ^ v[cuts[5]] == target
            error = v[out] ^ target
            assert not (missed & error)
            missed |= error
        failed += missed.bit_count()
    assert failed
    print('path points, addresses, trials, min hits, max gates',
          len(pairs), 1 << 13, len(library), 3, max(len(c.ops)-2 for c, _, _ in library))


def prefix_tests():
    # Ignore the two constant outputs. Pack the sixteen threshold comparisons
    # for rank + past coverage into a single bit mask.
    for word in range(1 << 13):
        for r in range(16):
            cuts = [(1 << (r+(word >> i & 1)))-1 for i in range(13)]
            seen = False
            thresholds = (1 << r)-1
            for i, j in pairs:
                old = thresholds
                thresholds |= cuts[i] & cuts[j]
                support = (1 << i) | (1 << j)
                seen |= word & support == support
                assert thresholds == (1 << (r+seen))-1
                if word == support:
                    assert thresholds.bit_count() == old.bit_count()+1
    print('candidate output words, ranks, prefix extensions', 1 << 13, 16, len(pairs))


if __name__ == '__main__':
    on_path()
    prefix_tests()
