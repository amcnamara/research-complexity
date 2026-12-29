"""Check every allowed response including changes of witness.

A repeat may even vary here. This enlarges the set of tested paths.
The checks use only the finite abstract word model from thresholds.md.
"""
from functools import cache
from itertools import product


def words(k):
    return product((0, 1), repeat=k)


@cache
def block(x, u, v):
    histories = [()]
    for j, bit in enumerate(x):
        nxt = []
        for y in histories:
            z = next((b for a, b in zip(x, y) if a != b), bit)
            assert j == len(y)
            for reply in {u, v, z}:
                nxt.append(y + (reply,))
        histories = nxt
    for y in histories:
        assert x == y or y[-1] in {u, v}
    return histories


def check_blocks():
    count = 0
    for t in range(1, 9):
        for x in words(t):
            for u, v in words(2):
                count += len(block(x, u, v))
    return count


@cache
def short(x, u, v):
    # Summarize equivalent branches by first useful reply, or by prefix.
    possibilities = set()
    for answers in product(*[tuple(product({bit, u, v}, {1-bit, u, v})) for bit in x]):
        for bit, (h, k) in zip(x, answers):
            assert h != k or h in {u, v}
            assert h == k or u != v or bit == h
        for h, k in answers:
            if h == k:
                possibilities.add((h, None))
                break
        else:
            possibilities.add((None, tuple(h for h, k in answers)))
    return possibilities


def check_paths(d):
    # Later digits are arbitrary. Count only independent coordinates
    # fixed on the corresponding branch.
    a = d + 2
    limit = 4
    counts = [0, 0, 0]
    for x, b, c in product(words(a), words(2), words(2)):
        for (i, p), (j, r) in product(short(x[:2], b[0], c[0]),
                                      short(x[:2], b[0], 1 - c[0])):
            if i is None and j is None:
                assert x[:2] in {p, r}
                assert len({p, r}) * 2**(a - 2 - (d - 1)) <= limit
                counts[2] += 1
                continue
            first = i is not None
            for seq in block(x[:d+1], b[0], (1 - c[0]) if first else c[0]):
                y, z = (i, seq[-1]) if first else (seq[-1], j)
                chosen, other = (b, c) if y == z else (c, b)
                right = int(chosen[0] == y)
                exceptional = int(x[:d+1] == seq)
                assert right or exceptional
                for tail in block(other, 1 - exceptional, right):
                    match = int(other == tail)
                    for reply in ({1 - exceptional, right, 1 - match}
                                  if tail[-1] == 1 else {0}):
                        if reply:
                            assert right
                            size = 2**(a - 1 - (d - 1))
                        else:
                            assert match or exceptional
                            size = 2**(a-d-1) + 2**(a - 2 - (d - 1))
                        assert size <= limit
                        counts[reply] += 1
    assert min(counts) > 0
    return counts


def check_lengths():
    checked = 0
    for n in range(4, 4097):
        limit = n*n
        for a in (n, n - 1):
            d = a - (limit.bit_length() - 1)
            if d <= 0:
                continue
            assert d + 1 <= a
            bank = range(3, d + 2)
            assert len(bank) == d - 1 and bank.stop - 1 <= a
            assert 2**(a - d - 1) + 2**(a - d - 1) <= limit
            assert 2**(a - d) <= limit
            checked += 1
    return checked


if __name__ == "__main__":
    print("block histories", check_blocks())
    for d in (1, 2, 3):
        print("d", d, "exception, predicted, two-prefix branches", check_paths(d))
    print("length and budget cases", check_lengths())
