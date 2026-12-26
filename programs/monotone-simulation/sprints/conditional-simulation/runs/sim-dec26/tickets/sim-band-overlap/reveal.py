"""Two-edge moments and the conditional square calculation. No dependencies."""
from itertools import combinations, permutations, product


def graph(v):
    b = (v+1)//2
    edges = list(combinations(range(v), 2))
    q = len(edges)
    cliques = [sum(1 << edges.index(e) for e in combinations(c, 2))
               for c in combinations(range(v), b)]
    yes, no, changes = set(), set(), set()
    for order in permutations(range(v)):
        split = set(order[:b])
        y = sum(1 << j for j, (s, t) in enumerate(edges) if (s in split) == (t in split))
        a, c, d, e = order[0], order[1], order[b], order[b+1]
        delta = sum(1 << edges.index(tuple(sorted(edge)))
                    for edge in ((a, c), (d, e), (a, d), (c, e)))
        yes.add(y)
        no.add(y ^ delta)
        changes.add(delta)
    # Equal orbit multiplicities let us work on the distinct words.
    assert all(any(y & c == c for c in cliques) for y in yes)
    assert all(all(z & c != c for c in cliques) for z in no)
    assert {x.bit_count() for x in changes} == {4}
    cover = {sum((x >> j) & 1 for x in changes) for j in range(q)}
    assert len(cover) == 1 and q * next(iter(cover)) == 4 * len(changes)
    for i, j in product(range(q), repeat=2):
        both = (1 << i) | (1 << j)
        assert (sum(x & both == both for x in yes)*len(no)
                == sum(x & both == both for x in no)*len(yes))
    return len(yes), len(no), len(changes), q*q


def energy(table, fixed):
    """Scale conditional square means by 256. Two independent four-way draws."""
    if fixed == 0:
        return table.bit_count()**2
    if fixed == 3:
        return 16 * table.bit_count()
    groups = ([15 << (4*i) for i in range(4)] if fixed == 1 else
              [0x1111 << i for i in range(4)])
    return 4 * sum((table & mask).bit_count()**2 for mask in groups)


def output(mode, bit):
    return (0, 1, bit, 1-bit)[mode]


def possibilities(i):
    # Each map selects a constant, the bit, or its opposite raw rail
    # as a function of exactly the other pair.
    for modes in product(range(4), repeat=4):
        a = b = 0
        for index, words in enumerate(product(range(4), repeat=2)):
            f = modes[words[1-i]]
            a |= output(f, words[i] >> 1) << index
            b |= output(f, words[i] & 1) << index
        squares = [energy(b, j) for j in range(4)]
        assert squares == [energy(a, j) for j in range(4)]
        yield a, b, squares, sum(m >= 2 for m in modes)


def reveal():
    valid = comparisons = peak = 0
    for (a, b, x, r), (c, d, y, s) in product(possibilities(0), possibilities(1)):
        if b & ~c:
            continue
        valid += 1
        for delayed in range(4):
            start = 3 ^ delayed
            mid = start | 1
            first = x[mid] - x[start]
            second = y[3] - y[mid]
            assert first >= 0 and second >= 0 and x[mid] <= y[mid]
            assert first + second <= 256
            # If the other pair was already fixed, every varying
            # choice contributes one quarter in its four-way cell.
            if delayed == 1:
                assert first == r*16
            if delayed & 2:
                assert second == s*16
            peak = max(peak, first + second)
            comparisons += 1
    return valid, comparisons, peak


if __name__ == "__main__":
    for vertices in (6, 7, 8):
        print("v, yes, no, switches, ordered moments", vertices, *graph(vertices))
    print("legal rules, passes, peak gain / 256", *reveal())
