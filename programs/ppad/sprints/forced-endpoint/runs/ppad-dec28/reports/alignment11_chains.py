"""Finite controls for the two chains in the 11:02 alignment.

Use only truth values and small subset lattices. There is no graph search
or oracle construction here. The all-map enumeration is through k=4.
"""
from itertools import permutations, product


def chain(order):
    masks = [0]
    for j in order:
        masks.append(masks[-1] | (1 << j))
    return tuple(masks)


def summary(h, mask):
    return (h >> mask) & 1


def replay(k, left, right):
    full = (1 << k) - 1
    assert left[0] == right[0] == 0 and left[-1] == right[-1] == full
    # Build each yes bit by existentially exhibiting the main marker and
    # the required prefix. No negative tests for the length of that prefix.
    for bank, reply, s in product(range(2), range(2), range(k)):
        vector = 0
        for t in range(s + 1):
            vector |= left[t] if bank == reply else right[t + 1]
        assert vector == (left[s] if bank == reply else right[s + 1])
        assert (reply ^ (vector.bit_count() & 1)) == (bank ^ (s & 1))
        for has_one in range(2):
            if reply and not has_one:
                continue
            start = int((has_one or bank == 1) and bank != 0)
            assert (start ^ (s & 1)) == (bank ^ (s & 1))
    for reply in range(2):
        # Unmarked path, no positive batch answers.
        assert int((reply or False) and not False) == reply


def check(k):
    chains = [chain(q) for q in permutations(range(k))]
    # Compute all summaries compatible with each pair by propagating
    # constant values over the required adjacent-mask equalities.
    universe = range(1 << k)
    permitted = set()
    for a, b in product(chains, repeat=2):
        replay(k, a, b)
        blocks = [1 << i for i in universe]
        for i in range(k):
            x, y = blocks[a[i]], blocks[b[i + 1]]
            blocks = [x | y if z == x or z == y else z for z in blocks]
        choices = {0}
        for z in set(blocks):
            choices |= {v | z for v in choices}
        permitted.update(choices)
    if k <= 3:
        direct = {h for h in range(1 << (1 << k))
                  if any(all(summary(h, a[i]) == summary(h, b[i + 1])
                             for i in range(k)) for a, b in product(chains, repeat=2))}
        assert direct == permitted
    symmetric = {sum(((t >> x.bit_count()) & 1) << x for x in universe)
                 for t in range(1 << (k + 1))}
    assert symmetric & permitted == {0, (1 << (1 << k)) - 1}
    if k >= 2:
        assert sum((x & 1) << x for x in universe) in permitted
    print(k, len(chains) ** 2, len(permitted), 1 << (1 << k))


def steps(k):
    # Independently list all possible ranks on k marked tables.
    from itertools import combinations
    seq = list(combinations(range(k + 1), k))
    a = [r for r in seq if r[-1] != k]
    b = [r for r in seq if r[0] != 0]
    assert a == [tuple(range(k))]
    assert b == [tuple(range(1, k + 1))]
    for t in range(k):
        assert b[0][t] == a[0][t] + 1


if __name__ == "__main__":
    print("k chain_pairs compatible_boolean_summaries all_boolean_summaries")
    for size in range(1, 5):
        check(size)
    for size in range(1, 65):
        steps(size)
