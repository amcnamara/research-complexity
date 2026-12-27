"""Check the two inclusions in (15) separately, including at holes."""
from collections import Counter
from itertools import product
from axes import samples

DATA = range(3)
EMPTY = 3
TUPLES = list(product(DATA, repeat=2))
WORDS = list(product(range(4), repeat=2))


def individual():
    for table in product((0, 1, None), repeat=3):
        zeros = [i for i in DATA if table[i] == 0]
        if zeros:
            yield table, zeros[0]


def subsets(word):
    yield word
    current = word
    while current:
        current = (current-1) & word
        yield current


def verify_pairs(counts):
    for pair in product(individual(), repeat=2):
        tables, defaults = zip(*pair)
        required = {x for x in TUPLES if all(t[d] == 0 for t, d in zip(tables, x))}
        occupied_positive = lambda x: any(
            d != EMPTY and t[d] == 1 for t, d in zip(tables, x))
        contains = [(x, y) for x, y in product(WORDS, repeat=2) if occupied_positive(x)
                    and all(a == EMPTY or a == b for a, b in zip(x, y))]

        def decode(x):
            return tuple(u if a == EMPTY else a for a, u in zip(x, defaults))

        actual_neg = [x for x in WORDS if all(d == EMPTY or t[d] == 0
                      for t, d in zip(tables, x))]
        bad_above = {decode(y) for _, y in contains}
        for mask in range(512):
            joint = {x for i, x in enumerate(TUPLES) if (mask >> i) & 1}
            cover = required <= joint
            exclude = not any(occupied_positive(x) for x in joint)
            assert cover == all(decode(z) in joint for z in actual_neg)
            assert exclude == (not (joint & bad_above))
            if cover and exclude:
                for i in (0, 1):
                    for x in DATA:
                        v = list(defaults)
                        v[i] = x
                        assert tables[i][x] is None or tables[i][x] == (tuple(v) not in joint)
                counts["valid"] += 1
            if cover and not exclude and all(
                    any(t[d] is None for t, d in zip(tables, x)) or x in required
                    for x in joint):
                counts["promised_only"] += 1
            counts["joint_tables"] += 1


def verify_axis(bank, counts):
    r, a, d = bank.r, bank.a, bank.d
    if not d:
        return
    anchor, live = 0, set(range(r))
    for step in range(r//2+1):
        delta, i, x = max(bank.options(anchor, live))
        if (step == 0 and delta <= a) or anchor.bit_count()+delta >= a+d:
            return
        if step != r//2:
            anchor |= bank.single[i, x]
            live.remove(i)
    projected = []
    for i in sorted(live):
        signs = set()
        for x in (0, 2):
            signs.update(subsets(bank.single[i, x] & ~anchor))
        projected.append(sorted(signs))
    for negative in product(*projected):
        upper = anchor
        for value in negative:
            upper |= value
        assert not (upper & 3)
        counts["products"] += 1
    # Enumerate all data, including sets never attained on this block.
    small = [t for t in subsets(bank.full ^ anchor) if t.bit_count() <= delta]
    for labels in product(small, repeat=len(live)):
        word = anchor
        for label in labels:
            word |= label
        # The two answer positions characterize existence of a short proof
        # for these banks. Use the full circuit on high complements.
        right = (bank.gate(bank.full ^ word, True) if word.bit_count() > a+d
                 else not (word & 3))
        assert not right or all(not ((anchor | v) & 3) for v in labels)
        counts["joint_labels"] += 1


if __name__ == "__main__":
    assert __debug__
    c = Counter()
    verify_pairs(c)
    for item in samples():
        verify_axis(item, c)
    print(dict(c))
