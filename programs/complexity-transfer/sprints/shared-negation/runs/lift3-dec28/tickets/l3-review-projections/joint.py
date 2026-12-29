"""Count a concrete toy network. Bit x of each wire is its value on raw word x.
Only the functions both, either and invert create gates. All loops and
indices used by the network are independent of the input word.
"""
from collections import Counter
from functools import cache, reduce

from ports import P, regions, table, verts

W = 3
M = 1 + P//W
K = (M-1).bit_length()
ALL = (1 << (1 << P))-1
raw = tuple(ALL // ((1 << (1 << j))+1) << (1 << j) for j in range(P))
count = Counter()


def both(a, b):
    count['AND'] += 1
    return a & b


def either(a, b):
    count['OR'] += 1
    return a | b


def invert(a):
    count['NOT'] += 1
    return ALL ^ a


def thresholds(xs):
    prev = [ALL]
    for x in xs:
        prev = [ALL] + [either(b, both(a, x)) for a, b in zip(prev, prev[1:]+[0])]
    return prev


def select():
    cuts = thresholds(raw)
    active = [ALL]
    for j in reversed(range(K)):
        up = 0
        for i, on in enumerate(active):
            boundary = W*((2*i+1) << j)
            up = either(up, both(on, cuts[boundary] if boundary <= P else 0))
        down = invert(up)
        active = [both(on, a) for on in active for a in (down, up)]
    assert not any(active[M:])
    return active[:M]


@cache
def guards(deleted):
    # For the alternative implementation, intervals are global even
    # deep in the recursion. Only local positions can be deleted.
    cuts = thresholds(raw[i] for i in range(P) if not deleted >> i & 1)
    return tuple(reduce(either, (both(on, cuts[j*W+r]) for j, on in enumerate(flags)
                                 if j*W+r < len(cuts)), 0) for r in range(W+1))


def pack(bs):
    return int.from_bytes(bytes(sum(int(bs[z+i]) << i for i in range(8))
                                for z in range(0, len(bs), 8)), 'little')


def compile_test(w, v):
    ids, answers = table(w, v)
    m = len(ids)
    # Use minimal true sets for the small example only. Include both
    # x OR (NOT x) and x AND (NOT x) to stress erroneous literal rails.
    yes = [[i for i in range(m) if b >> i & 1] for b, truth in enumerate(answers)
           if truth and all(not answers[b ^ (1 << j)] for j in range(m) if b >> j & 1)]

    @cache
    def gate(r, deleted):
        cut = guards(deleted)
        if r == 0:
            return cut[0]
        pos = [0 if deleted >> j & 1 else raw[j] for j in ids]
        neg = [gate(r-1, deleted | (1 << j)) for j in ids]
        value = reduce(either, (reduce(both, (pos[i] for i in mask), ALL) for mask in yes), 0)
        for p, n in zip(pos, neg):
            value = either(both(value, either(p, n)), both(p, n))
        return either(cut[r], both(cut[0], value))

    result = gate(W, 0)
    # Consecutive path vertices occupy consecutive input positions.
    assert ids == tuple(range(ids[0], ids[0]+m))
    oracle = pack([answers[(x >> ids[0]) % (1 << m)] for x in range(1 << P)])
    assert result == oracle
    gate.cache_clear()
    return result


if __name__ == '__main__':
    flags = select()
    for j, flag in enumerate(flags):
        assert flag == pack([x.bit_count()//W == j for x in range(1 << P)])
    plus = reduce(both, (compile_test(w, None) for w in regions))
    minus = reduce(both, (reduce(either, (compile_test(w, v) for w in regions if v in w))
                          for v in verts))
    assert minus & ~plus == 0
    assert count['NOT'] == K
    print('words', 1 << P, 'width', W, 'intervals', M, 'shared counts', guards.cache_info().currsize)
    print('accept totals', plus.bit_count(), minus.bit_count(), 'physical gates', dict(count))
