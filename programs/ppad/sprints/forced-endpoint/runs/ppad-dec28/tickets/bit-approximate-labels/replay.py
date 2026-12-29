"""Exact small sums for the correction identity. The test knows all truth bits.

This enumerates tensor entries on synthetic tables with prescribed bad
coordinates. It performs no endpoint search on supplied instances.
"""

from functools import lru_cache
from itertools import combinations, product


def words(n):
    return product((0, 1), repeat=n)


def subsets(n, cap):
    return (frozenset(xs) for j in range(min(n, cap) + 1)
            for xs in combinations(range(n), j))


def corrupt(truth, changed):
    return tuple(b ^ int(i in changed) for i, b in enumerate(truth))


def coeff(read, want, selected):
    if any(a != b and i not in selected for i, (a, b) in enumerate(zip(read, want))):
        return 0
    return (-1)**sum(read[i] == want[i] for i in selected)


def expand(read, want, truth, cap):
    return sum(coeff(read, want, js)
               * all(truth[j] == 1-read[j] for j in js)
               for js in subsets(len(read), cap))


def one_level():
    count = 0
    for n in range(1, 6):
        for truth, want, read in product(words(n), repeat=3):
            bad = sum(a != b for a, b in zip(read, truth))
            assert expand(read, want, truth, bad) == int(truth == want)
            count += 1
    print("single-level triples", count)
    # Ignoring the sign produces 1+1 on this false entry.
    assert expand((1,), (1,), (0,), 1) == 0
    # Truncating below the actual error weight loses a true entry.
    assert expand((0, 1), (1, 0), (1, 0), 1) == 0


def multiple():
    # Endpoint types of 0 -> A, B -> C and D -> E, plus a cycle and isolates.
    arcs = [(0, 1), (2, 3), (4, 5), (6, 7), (7, 6), (8, 8)]
    weights = [sum(v == b for _, b in arcs)-sum(v == a for a, _ in arcs)
               for v in range(12)]
    assert weights == [-1, 1, -1, 1, -1, 1] + [0]*6
    patterns = (
        [{0}]*5,                      # permanently hidden bit
        [{j} for j in range(5)],      # no shared error position
        [{0, j} for j in range(5)],   # shared error plus changing errors
        [set()]*5,                    # exact labels
    )
    total = 0
    for bad in patterns:
        cap = max(map(len, bad))
        for truth, want in product(words(5), repeat=2):
            value = sum(w*expand(corrupt(truth, flip), want, truth, cap)
                        for w, flip in zip(weights[1:6], bad))
            assert value == int(want == truth)
            for q in (2, 3, 5):
                assert value % q == int(want == truth)
            total += 1
    print("signed endpoint tests", total)


def nested():
    # One fixed batch size and at most one error. Two real records may have
    # identical addresses. Nonselected slots use the known true dummy.
    t, b = 3, 2
    total = 0
    for table in words(2):
        dummy = (0, table[0])

        @lru_cache(None)
        def test(records):
            if len(records) < t:
                return int(all(table[u] == z for u, z in records))
            current = records[:t]
            tail = records[t:]
            truth = tuple(table[u] for u, _ in current)
            want = tuple(z for _, z in current)
            val = 0
            # The bad positions change with the whole current input.
            for weight, j in ((1, 0), (1, sum(truth) % t), (-1, t-1)):
                read = corrupt(truth, {j})
                for selected in subsets(t, 1):
                    c = weight * coeff(read, want, selected)
                    if not c:
                        continue
                    nxt = [(current[i][0], 1-read[i]) for i in sorted(selected)]
                    nxt.extend([dummy] * (b-len(nxt)))
                    val += c * test(tuple(nxt) + tail)
            return val

        for args in product(tuple(words(2)), repeat=6):
            assert test(args) == int(all(table[u] == z for u, z in args))
            total += 1
    print("nested exact entries", total)


if __name__ == "__main__":
    one_level()
    multiple()
    nested()
