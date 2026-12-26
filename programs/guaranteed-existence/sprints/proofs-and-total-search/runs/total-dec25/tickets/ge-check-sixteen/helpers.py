"""Truth-table audit of the split channel and the final substitution.
A lifted word may be translated to zero by flipping the corresponding
parity positions. Also check all nonzero words directly.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product


def binary(n):
    return product((0, 1), repeat=n)


def output(actual, word, direction):
    # direction also supplies the pad in the length-two case
    n = len(word)
    if n == 2:
        return actual+(direction,)
    mismatch = [j for j in range(n) if actual[j] != word[j]]
    if mismatch:
        index = mismatch[-1] if direction else mismatch[0]
        chosen = min(max(index, 1), n-2)
    else:
        chosen = 1
    return actual+tuple(int(j < chosen) for j in range(1, n-2))


def sources(word):
    n = len(word)
    if n == 2:
        for pad in range(2):
            yield {0: word[0], 1: word[1], 2: pad}
        return
    groups = [(0, 1)] + [(i,) for i in range(2, n-2)] + [(n-2, n-1)]
    for j, group in enumerate(groups):
        mask = {i: word[i] for i in group}
        if j > 0:
            mask[n+j-1] = 1
        if j < len(groups)-1:
            mask[n+j] = 0
        assert len(mask) == 3
        yield mask


def check_words(r):
    n = 2*r
    local = worst = 0
    lower = F(1)
    for word in binary(n):
        cells = list(sources(word))
        for x in binary(r):
            law = Counter()
            for seed in binary(n):
                if tuple(seed[2*j] ^ seed[2*j+1] for j in range(r)) != x:
                    continue
                for direction in range(2):
                    out = output(seed, word, direction)
                    failures = [j for j, c in enumerate(cells)
                                if all(out[k] == b for k, b in c.items())]
                    assert len(failures) == (seed == word)
                    assert r == 1 or not failures or failures == [0]
                    law[out] += 1
                    local += 1
            scale = 2**(r+1)
            assert sum(law.values()) == scale
            for i in range(len(next(iter(law)))):
                one = sum(w for a, w in law.items() if a[i])
                assert scale <= 4*min(one, scale-one)
                lower = min(lower, F(min(one, scale-one), scale))
            worst = max(worst, max(law.values()))
    print("raw width", r, "joint outcomes tested", local, "least bit probability", lower,
          "largest atom", F(worst, scale))


def copies():
    clauses = [(1, 3, -4), (3, 4, -5), (4, 5, -6),
               (4, 5, 6), (1, -3, -6), (1, -3, 6)]
    # Test the six enforcer clauses with t in position 1 (position 2 unused).
    for t, a, b, c, d in binary(5):
        x = (None, t, None, a, b, c, d)
        valid = all(any(x[abs(i)] == (i > 0) for i in clause) for clause in clauses)
        assert not valid or t
        if min(t, a, b, c, d):
            assert valid
    for previous, leaf, relay in binary(3):
        same = previous == leaf == relay
        assert same == (previous <= leaf <= relay <= previous)
    # Width 12 panel. One repeated coordinate, a switch and a pad,
    # plus enforcer and filling constants. Compare all ternary masks
    # with their values after substitution on all representative inputs.
    names = (0, 0, 0, 1, 1, 2, 3, 4, None, None, None, None)
    table = [(x, tuple(1 if j is None else x[j] for j in names)) for x in binary(5)]
    hits = Counter()
    # Store sets of compatible rows as binary incidence vectors.
    full = (1 << len(table))-1
    lookups = [[sum(1 << i for i, (_, y) in enumerate(table) if y[j] == b)
                for b in (0, 1)]+[full] for j in range(len(names))]
    for test in product(range(3), repeat=len(names)):
        original = full
        reduced = {}
        empty = False
        for j, b in enumerate(test):
            original &= lookups[j][b]
            if b == 2:
                continue
            v = names[j]
            if v is None:
                empty |= not b
            else:
                empty |= reduced.setdefault(v, b) != b
        if empty:
            assert not original
            hits[-1] += 1
        else:
            assert original == sum(1 << i for i, (x, _) in enumerate(table)
                                   if all(x[j] == b for j, b in reduced.items()))
            hits[len(reduced)] += 1
    print("collapse counts by surviving width (-1 for conflict)", sorted(hits.items()))
    assert sum(hits.values()) == 3**len(names)


if __name__ == "__main__":
    for width in range(1, 5):
        check_words(width)
    copies()
