"""Finite checks of the interfaces used by translation.md and split.md."""
from collections import Counter
from itertools import combinations, product
from random import Random


def read_values():
    """A crossing may recur with some of the same names as an earlier visit."""
    count = 0
    for names in product(range(3), repeat=5):
        for bits in product(range(2), repeat=5):
            # One proof cut after each of the first four tests.
            active = [set(names[:t]) & set(names[t:]) for t in range(6)]
            assert max(map(len, active)) <= len(set.union(*active))
            assignments = {}
            good = True
            for i, j in enumerate(names):
                if j in active[i]:
                    good &= assignments[j] == bits[i]
                if j in active[i+1]:
                    if j in assignments:
                        good &= assignments[j] == bits[i]
                    assignments[j] = bits[i]
            assert good == all(len({v for j, v in zip(names, bits) if j == x}) <= 1
                               for x in set(names))
            count += 1
    print("chronological occurrences and alias choices", count)


def histories():
    # A pair of blank tracks with one head each, choices 0/1 write 00/11
    # and move both heads right. Both must use the same instruction.
    def pair(old, new, choice):
        return all(i+1 < len(row) and j == i+1 and
                   row[:i] + (choice,) + row[i+1:] == nxt
                   for (i, row), (j, nxt) in zip(old, new))

    blank = ((0, (0, 0)),)*2
    right = ((1, (1, 0)),)*2
    assert pair(blank, right, 1)
    assert not pair(right, ((2, (1, 1)),)*2, 1)  # final movement
    assert not pair(blank, ((1, (1, 1)),)*2, 1)  # unscanned change
    mixed = (right[0], (1, (0, 0)))
    assert not any(pair(blank, mixed, v) for v in (0, 1))
    assert all(any(pair([a], [b], v) for v in (0, 1)) for a, b in zip(blank, mixed))
    # At time zero there is a single row and no edge.
    assert all(p == 0 and not any(s) for p, s in blank)
    for t in range(10001):
        length = (t+2)**20
        row = 5 * (3 * ((t+1).bit_length())**3 + 1)
        assert (t+1)*row <= length and row <= (length+1).bit_length()**3
    print("two-track pair controls and row lengths", t+1)


def tables():
    # Two indices, two chunks, one variable per chunk.
    eligible = wrong = 0
    for x, y in product(product(range(4), repeat=2), repeat=2):
        ok = loose = False
        for a, b, p, q in product(range(2), repeat=4):
            holds = all(index != i or data == ((value >> j) & 1)
                        for j, (index, data) in enumerate(((a, p), (b, q)))
                        for side in (x, y) for i, value in enumerate(side))
            ok |= holds and a == b
            loose |= holds
        assert ok == any(u == v for u, v in zip(x, y))
        eligible += 1
        wrong += loose and not ok
    assert wrong > 0
    print("table pairs, spurious agreements without linked indices", eligible, wrong)


def restore(S, r, K, c):
    assert len(S) * 2**c >= K**r and c <= r-2
    free = set(range(r))
    while True:
        for j in sorted(free):
            a, n = Counter(x[j] for x in S).most_common(1)[0]
            if n*K > 2*len(S):
                S = [x for x in S if x[j] == a]
                free.remove(j)
                f = r-len(free)
                assert f <= c and len(S)*2**(c-f) >= K**(r-f)
                break
        else:
            break
    # For each right representative use its matching left projection.
    per = [{x[j] for x in S} for j in range(r)]
    quiet = [x for x in S if all((v ^ 1) not in per[j] for j, v in enumerate(x))]
    assert len(quiet) <= (K//2)**len(free) and 4*len(quiet) <= len(S)
    freq = [Counter(x[j] for x in S) for j in range(r)]
    for y in S:
        assert sum(cnt[v ^ 1] for cnt, v in zip(freq, y))*K <= 2*r*len(S)
    return r-len(free)


def density():
    # Every subset with at least half the words at r=3, K=2.
    small = list(product(range(2), repeat=3))
    count = 0
    for n in range(4, len(small)+1):
        for S in combinations(small, n):
            restore(S, 3, 2, 1)
            count += 1
    rng = Random(117)
    universe = list(product(range(8), repeat=4))
    for _ in range(20):
        assert restore(rng.sample(universe, 1024), 4, 8, 2) == 0
        count += 1
    # Make the first and second restrictions strictly profitable.
    biased = [(0, 0, j, k, a, b) for j, k, a, b in product(range(4), repeat=4)]
    # Probability one at two coordinates, with four bits of deficiency.
    assert restore(biased, 6, 4, 4) == 2
    print("shifted families including two successive restrictions", count+1)


if __name__ == "__main__":
    read_values()
    histories()
    tables()
    density()
