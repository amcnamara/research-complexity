"""Remote keys as ordinary linear data. Each x is Y on bits 0..2 and z on bit 3.
The physical truth tables have no complements. Set membership represents high flags.
The reference driver exhausts subsets of one good source and all single-row omissions
of a second. A third local map asserts both values at every key.
"""
from collections import Counter
from itertools import product

C = Counter()
allflags = frozenset(product(range(8), range(2)))
forms = (1, 2, 3)*2


def parity(y):
    return y.bit_count() % 2


def key(i, x, aux=True):
    z, y = divmod(x, 8)
    if i == 0:
        # Replace bit zero by z. On a parity fiber the three bits determine Y.
        return (y & 6) ^ (z if aux else 0)
    if i == 1:
        return ((y << 1) & 7 | (y >> 2)) ^ (5 if z and aux else 0)
    return 0  # Third new map deliberately collapses the fiber.


def deposit(i, rows, aux=True):
    return frozenset((key(i, x, aux), x & 1) for x in rows)


def majority(*tables):
    a, b, c = tables
    return a & b | a & c | b & c


def lookup(flags, i, y):
    return {value for k, value in flags if k == key(i, y)}


def reindex():
    for b in range(2):
        fiber = tuple(x for x in range(16) if parity(x) == b)
        targets = [y for y in fiber if y < 8]
        ref = [deposit(i, fiber) for i in range(3)]
        assert all(len({key(i, x) for x in fiber}) == len(fiber) for i in (0, 1))
        for omit in (None, *fiber):
            second = [x for x in fiber if x != omit]
            for mask in range(1 << len(fiber)):
                first = [x for l, x in enumerate(fiber) if (mask >> l) & 1]
                exact = first == second == list(fiber)
                out = []
                for i in range(3):
                    p = majority(deposit(i, first), deposit(i, second), allflags)
                    assert p <= ref[i] and (not exact or p == ref[i])
                    out.append(p)
                    C["projected"] += 1
                for y in targets:
                    answer = majority(*(lookup(out[i], i, y) for i in range(3)))
                    assert answer <= {y & 1} and (not exact or answer == {y & 1})
                    C["queried"] += 1
                    C["silent"] += not answer
        for y in targets:
            correct = {y & 1}
            wrong = majority(*(lookup(deposit(i, fiber, False), i, y) for i in range(3)))
            C["dropping F"] += bool(wrong - correct)
            wrong = majority(*(lookup(allflags | ref[i], i, y) for i in range(3)))
            C["early OR"] += bool(wrong - correct)
            # A lost matching slot supplies neither value even if the data survive.
            assert not majority(*(lookup(set(), i, y) for i in range(3)))


def dictionary(y):
    return sum(key(i, y) << (3*i) for i in range(3))


def read(group, missing, bad):
    symbols = [({0, 1} if j == bad else set() if (missing >> j) & 1
                else {parity(form & group)}) for j, form in enumerate(forms)]
    return {v for v in range(4)
            if sum(parity(v & form) in a for form, a in zip(forms, symbols)) >= 5}


def distribute():
    for y in range(8):
        word = dictionary(y)
        for v in range(8):
            assert word ^ dictionary(v) == dictionary(y ^ v)
        for missing, bad in product(range(64), range(6)):
            pieces = []
            for i in range(0, 9, 2):
                group = (word >> i) & 3
                got = read(group, missing, bad)
                assert got <= {group} and (missing or got == {group})
                pieces.append(got)
                C["groups"] += 1
            joined = {sum(a << (2*i) for i, a in enumerate(bits))
                      for bits in product(*pieces)}
            assert joined <= {word} and (missing or joined == {word})
            C["lost array"] += not joined


if __name__ == "__main__":
    reindex()
    distribute()
    assert C["dropping F"] == C["early OR"] == 8
    assert C["silent"] and C["lost array"]
    print(dict(C))
