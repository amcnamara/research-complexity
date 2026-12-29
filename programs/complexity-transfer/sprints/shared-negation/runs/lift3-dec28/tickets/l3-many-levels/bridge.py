"""Exact finite controls for switches.md. This tests coupling, not expansion."""
from collections import Counter
from itertools import permutations, product

# A block with m comparisons has m endpoint pairs. Its rank counts free
# endpoints. The changing tests below compress the m pairs into one group.
sizes = (1, 2, 2, 1, 1)
offset = [sum(sizes[:j]) for j in range(len(sizes))]
n = sum(sizes)
top = [(1 << (4*m)) - 1 for m in sizes]
d = 2 * max(sizes)
horizon = 2*d + 1
times = [0, 1, 1] + [2]*29 + [3, 3, 4]
# At each transition the earlier piece is active during growth of
# the later one. The later is active during release of the earlier.
T = len(times)
assert all(j in times for j in range(len(sizes)))


def block(m, rand, fixed):
    z, order, step = rand
    y = set() if fixed else set(order[:step+1])
    row = base = 0
    switches = []
    for i in range(m):
        shift = (z >> i) & 1
        bit = shift ^ (i in y)
        left = 1 << (4*i + bit)
        row |= left | (1 << (4*i+2+bit))
        base |= left | (1 << (4*i+2+shift))
        switches.append(1 << (4*i+2+(1-shift)))
    sweep = [base]
    for i in order:
        sweep.append(sweep[-1] | switches[i])
    assert row & ~sweep[step+1] == 0
    if fixed:
        assert row == sweep[0]
    return row, sweep[step+1], sweep[step], sweep


def join(words, q):
    return (sum(a << (4*o) for o, a in zip(offset, words))
            | (((1 << q)-1) << (4*n)))


def schedule(blocks):
    vals = [b[0] for b in blocks]
    vals[0] = blocks[0][1]
    ret = [tuple(vals)]
    actions = [(1, False), (0, True), (2, False), (1, True)]
    actions += [None]*(T-8)
    actions += [(3, False), (2, True), (4, False), (3, True)]
    for act in actions:
        if act is not None:
            j, full = act
            vals[j] = top[j] if full else blocks[j][1]
        ret.append(tuple(vals))
    return ret


def positive(word):
    return all((word >> (4*i)) & (word >> (4*i+2)) & 3 for i in range(n))


def rank(w):
    return w.bit_count() - 2*n


def score(w):
    # Redundant votes read neighboring pieces as well as padding.
    return (w.bit_count() + 2*(w & 0x404040400404).bit_count()) // 41


def comparable(w, v):
    return w & ~v == 0


def replace(vals, j, b):
    return vals[:j] + (b,) + vals[j+1:]


def edge(blocks, row, q):
    j = times[q]
    assert blocks[j][1] == row[j]
    return join(row, q), join(replace(row, j, blocks[j][2]), q)


def check(blocks):
    rows = schedule(blocks)
    words = [join(row, q) for q, row in enumerate(rows)]
    assert all(map(positive, words))
    changes = sum(score(x) != score(y) for x, y in zip(words, words[1:]))
    assert sum(score(words[q]) != score(words[q+horizon])
               for q in range(T+1-horizon)) <= horizon * changes
    result = Counter()
    last = 0
    previous = 0
    for q in range(T):
        x, neg = edge(blocks, rows[q], q)
        nex = words[q+1]
        assert comparable(x, nex) and not positive(neg)
        p = rank(nex) - rank(x)
        e = rank(x) - rank(neg)
        assert 1 <= p <= d+1 and 0 <= e <= d
        result["trials"] += 1
        if q+horizon > T or score(neg) != score(words[q+horizon]):
            continue
        hi = words[q+horizon]
        cp = join(rows[q], q+p)
        assert comparable(cp, hi)
        assert (rank(cp), score(cp)) == (rank(nex), score(nex))
        result["good"] += 1
        for t in range(p):
            u = join(rows[q], q+t)
            v = join(replace(rows[q], times[q], blocks[times[q]][2]), q+t+e)
            assert positive(u) and not positive(v)
            assert comparable(neg, v) and comparable(v, hi)
            assert rank(u) == rank(v) == rank(x)+t
            assert score(u) == score(v) == score(x)
            assert comparable(last, u) and comparable(u, cp)
            if previous and not comparable(previous, u):
                result["nonnested"] += 1
            previous = u
            result["pairs"] += 1
        last = nex
    return result


def main():
    tests = Counter()
    # At a given time compare the entire distribution of the pair of
    # raw words when just j or all of its parity use fixed experiments.
    one, many = Counter(), Counter()
    opts = [list(product(range(1 << m), permutations(range(m)), range(m)))
            for m in sizes]
    for seed in product(*opts):
        mov, fix = [[block(m, z, mode) for m, z in zip(sizes, seed)]
                    for mode in (False, True)]
        tests.update(check(mov))
        for j in range(len(sizes)):
            solo = list(mov)
            solo[j] = fix[j]
            rows = schedule(solo)
            for q, active in enumerate(times):
                if active == j:
                    one[q, edge(solo, rows[q], q)] += 1
        for parity in (0, 1):
            mixed = [fix[j] if j % 2 == parity else mov[j]
                     for j in range(len(sizes))]
            rows = schedule(mixed)
            prev = 0
            # Every possible sweep has endpoints comparable with every
            # later one for this parity. Check by taking their extremes.
            for j in range(parity, len(sizes), 2):
                current = []
                for q, active in enumerate(times):
                    if active == j:
                        many[q, edge(mixed, rows[q], q)] += 1
                        sweep = [join(replace(rows[q], j, w), q)
                                 for w in mixed[j][3]]
                        assert all(map(positive, sweep))
                        assert comparable(prev, sweep[0])
                        assert all(comparable(u, v) for u, v in zip(sweep, sweep[1:]))
                        current.append(sweep[-1])
                        tests["sweeps"] += 1
                prev = current[-1]
    assert one == many
    assert tests["nonnested"] and tests["pairs"] > tests["good"]
    print(dict(tests), "paired masses", len(one))


if __name__ == "__main__":
    main()
