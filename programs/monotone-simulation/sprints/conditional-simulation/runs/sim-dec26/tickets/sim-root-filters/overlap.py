"""Finite circuit checks. The chain is an abstract increasing control."""
from collections import defaultdict
from itertools import product, combinations

from regions import I, Q, removed, d0, term


def essential_block():
    # In every genuine positive of this context the first d0 bits must be present.
    core = (1 << d0)-1
    assert I & core == core
    cases = 0
    for i, high in enumerate(term):
        assert not (high & ~Q[i])
        assert high & core == core ^ removed[i]
        assert high & core != core
        cases += 1
    print("actual first-block positive projection rejects", cases, "upper rows")


def chain():
    # A word picks two out of three positions in one of two clouds per block.
    length = 5
    configs = list(product(range(2), repeat=length))
    odd = [row for row in configs if sum(row) % 2 == 1]
    even = [row for row in configs if sum(row) % 2 == 0]
    assert all(any(all(low[i] == high[i] for i in scope) for low in odd)
               for high in even
               for scope in combinations(range(length), length-1))
    histories = set()
    projected, answers = 0, 0
    for row in configs:
        # For high configurations use all three omissions and both prefix bits.
        # At initialization each permitted label must occur in an actual odd row.
        entries = []
        for j, tag in enumerate(row):
            available = {(sum(low[:j]) % 2, omission, sum(low[:j+1]) % 2)
                         for low in odd if low[j] == tag for omission in range(3)}
            assert available
            entries.append(available)
            projected += len(available)
        # Positive gate arrays restricted to one fixed high input. Check that
        # the adjacent edges alone already propagate the two end conditions.
        sizes = []
        for _ in range(length+1):
            sizes.append(tuple(map(len, entries)))
            entries = [
                {e for e in layer
                 if (j == 0 or any(f[2] == e[0] for f in entries[j-1]))
                 and (j+1 == length or any(e[2] == f[0] for f in entries[j+1]))}
                for j, layer in enumerate(entries)]
        assert all(entries) == (row in odd)
        histories.add(tuple(sizes))
        answers += 1
    print("chain projections, answers, distinct sizes per round", projected, answers, len(histories))


def signed_slots():
    # One count-one observation in two bags sharing a coordinate.
    # Each linear map has a clash on some allowed data. A common good choice
    # exists for both lists on every input of at most three selected positions.
    rows = list(combinations(range(5), 2))
    domain = range(1 << 5)
    maps = []
    for i, j in rows:
        if (i, j) == (0, 4):
            continue
        values = list(range(4))
        values.insert(j, i)
        maps.append(tuple(values))
    compared = conflicts = good = 0
    for y in domain:
        if y.bit_count() > 3:
            continue
        lists = [[1 << i for i in range(5) if (y >> i) & 1 and i != j] for j in (0, 4)]
        tags = []
        for columns in maps:
            both, clash = [], False
            for offered in lists:
                bags = defaultdict(list)
                for word in offered:
                    bags[columns[word.bit_length()-1]].append(word)
                registers = []
                for members in bags.values():
                    ones = [any(w >> j & 1 for w in members) for j in range(5)]
                    zeros = [any(not (w >> j & 1) for w in members) for j in range(5)]
                    if len(members) > 1:
                        assert any(x and z for x, z in zip(ones, zeros))
                        conflicts += 1
                        clash = True
                    registers.append((ones, zeros))
                both.append(registers)
            eq = any(all(x and u or z and v for x, z, u, v in zip(a, b, c, d))
                     for a, b in both[0] for c, d in both[1])
            expected = bool(set(lists[0]) & set(lists[1]))
            assert eq or not expected
            if not clash:
                assert eq == expected
                good += 1
            tags.append((eq, clash))
            compared += 1
        assert any(not c for _, c in tags)
        assert all(b for b, _ in tags) == expected
    print("slot comparisons, mixed slots, good maps", compared, conflicts, good)


if __name__ == "__main__":
    essential_block()
    chain()
    signed_slots()
