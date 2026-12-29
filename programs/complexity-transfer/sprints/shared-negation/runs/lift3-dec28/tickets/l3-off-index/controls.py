"""Independent small Boolean controls for raw transport. Python 3, no packages."""
from collections import Counter
from functools import lru_cache
from itertools import product
from random import Random

stats = Counter()


def support(x):
    return [i for i in range(x.bit_length()) if x >> i & 1]


def bit(x, i):
    return (x >> i) & 1


# Cycle edge j joins j to j+1. Each vertex reads incoming, outgoing.
def pair(z, j, n):
    return bit(z, (j-1) % n) + 2*bit(z, j)


def parity(x):
    return x.bit_count() % 2


def hull(x):
    return 15 if x.bit_count() >= 3 else x


def dirs(x):
    return {a ^ b for a, b in product(support(x), repeat=2)} | {0}


def rank(x):
    return len(dirs(x)).bit_length()-1


def feasible(rows, vertices):
    n = len(rows)
    return any(all(bit(rows[i], pair(z, i, n)) for i in vertices)
               for z in range(1 << n))


def negative(rows):
    # Fixed singleton charge. Enumerate actual two-entry tables, including offsets.
    n = len(rows)
    for slope, offset in product(range(1 << n), repeat=2):
        if all(all(parity(pair(slope, i, n) & t) ^ parity(pair(offset, i, n))
                   == (i == 0) for t in support(row))
               for i, row in enumerate(rows)):
            return True
    return False


@lru_cache(None)
def pivot(rows, j, b):
    """Eliminate exterior columns of augmented equations, b first on active."""
    n = len(rows)
    rhs = 2*n
    system = [(1 << (2*i+1)) | (1 << (2*((i+1) % n))) for i in range(n)]
    for i, row in enumerate(rows):
        if i == j:
            continue
        for normal in (1, 2, 3):
            values = {parity(t & normal) for t in support(row)}
            if len(values) == 1:
                system.append((normal << (2*i)) | (values.pop() << rhs))
    order = [k for k in range(rhs) if k//2 != j] + [2*j+b, 2*j+1-b, rhs]
    pivots = {}
    for x in system:
        for k in order:
            if bit(x, k):
                if k in pivots:
                    x ^= pivots[k]
                else:
                    pivots[k] = x
                    break
    return 2*j+b in pivots, rhs in pivots


def free(rows, j, b):
    n = len(rows)
    return any(pair(z, j, n) == 1 << b and
               all(pair(z, i, n) in dirs(row) for i, row in enumerate(rows) if i != j)
               for z in range(1 << n))


def zero(rows):
    r = sum(map(rank, rows))
    return tuple(x if any(r > rank(rows[j]) for j in range(3) if j != i) else 0
                 for i, x in enumerate(rows))


def one(rows):
    r = sum(map(rank, rows))
    result = []
    for i, x in enumerate(rows):
        value = 15
        for k in (0, 1):
            j = (i+2*k-1) % 3
            e = r - rank(rows[j])
            direction = 1 << k in dirs(x)
            value &= ((15 if direction and e >= 1 else 0) | (x if e > 1 else 0))
        result.append(value)
    return tuple(result)


def shift(rows, a, g):
    """Positive unused output above the certified window is set high."""
    r = sum(map(rank, rows))
    result = []
    states = []
    for p, x in enumerate(rows):
        value = 15
        for j in range(3):
            if j == p:
                continue
            e = r - rank(rows[j])
            for b in (0, 1):
                direction = free(rows, j, b)
                for t in (1, 2):
                    h = a-t
                    if h >= 4:
                        continue
                    test = e >= h and (direction or e > h+g+1)
                    rail = (15 if test else 0) | (x if e > h else 0)
                    states.append(rail)
                    if e == h and all(rows):
                        assert rail == (0 if pivot(rows, j, b)[0] else 15)
                    if rank(rows[j]) < t:
                        value &= rail
        result.append(value)
    return tuple(result), states


def le(u, v):
    return all((x | y) == y for x, y in zip(u, v))


def triangle():
    params = [(a, g) for a in range(3, 6) for g in range(7-a)]
    seen = {}
    for rows in product(range(16), repeat=3):
        rank_sum = sum(map(rank, rows))
        pos = feasible(rows, range(3))
        neg = negative(rows)
        assert not (pos and neg)
        assert feasible(tuple(map(hull, rows)), range(3)) == (not neg)
        stats["coherent" if pos else "negative" if neg else "gap"] += 1
        if not all(rows):
            assert neg
        else:
            if rank_sum:
                assert zero(rows) == rows
                stats["exact_zero_index"] += 1
            for j, b in product(range(3), range(2)):
                occupied, contradiction = pivot(rows, j, b)
                assert occupied != free(rows, j, b)
                if contradiction:
                    stats["inconsistent_pivots"] += 1
                e = rank_sum - rank(rows[j])
                if e == 0:
                    assert occupied
                    stats["zero_matches"] += 1
                if e == 1:
                    mate = (j+2*b-1) % 3
                    assert occupied != (1 << (1-b) in dirs(rows[mate]))
                    stats["one_matches"] += 1
            if rank_sum >= 4:
                filled = one(rows)
                assert filled == tuple(15 if rank(x) == 2 else x for x in rows)
                assert sum(map(rank, filled)) == rank_sum
                assert le(rows, filled) and (not neg or negative(filled))
                stats["one_decodes"] += 1
                stats["strict_fill"] += rows != filled
        for a, g in params:
            data, signs = shift(rows, a, g)
            if all(rows) and a <= rank_sum <= a+g:
                assert le(rows, data)
                if neg:
                    assert rows == data
                    stats["negative_exact"] += 1
                stats["interval_words"] += 1
            seen[rows, a, g] = (data, signs)
    for (rows, a, g), (data, signs) in seen.items():
        for i, row in enumerate(rows):
            for j in support(15 ^ row):
                nxt = rows[:i] + (row | (1 << j),) + rows[i+1:]
                larger, more = seen[nxt, a, g]
                assert le(signs, more) and le(data, larger)
                stats["monotone_steps"] += 1


def low():
    n = 8
    budget = 2
    size = (2+1)*budget
    test_sets = [frozenset((i+k) % n for k in range(length))
                 for i in range(n) for length in range(1, size+1)]
    rng = Random(71203)
    for _ in range(1000):
        z = rng.randrange(1 << n)
        rows = [1 << pair(z, i, n) for i in range(n)]
        if rng.randrange(2):
            j = rng.randrange(n)
            rows[j] = 1 << (pair(z, j, n) ^ 1)
        for j in rng.sample(range(n), budget):
            rows[j] |= 1 << rng.randrange(4)
        assert sum(map(rank, rows)) <= budget
        ok = {c: feasible(rows, c) for c in test_sets}
        bits = [all(v for c, v in ok.items() if j not in c) for j in range(size+1)]
        for j, v in enumerate(bits):
            if sum(rank(rows[i]) for i in range(n) if i != j) == 0:
                assert v == feasible(rows, set(range(n)) - {j})
        answer = feasible(rows, range(n))
        assert all(bits) == answer
        stats["small_yes" if answer else "small_no"] += 1


if __name__ == "__main__":
    triangle()
    low()
    print(dict(stats))
