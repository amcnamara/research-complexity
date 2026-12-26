"""Check the shared deletion recurrence independently on finite truth tables."""
from itertools import product
from span import masses, tables


def subsets(mask):
    x = mask
    while True:
        yield x
        if not x:
            return
        x = (x-1) & mask


def test(weights, a, d, val, f, counts):
    r = len(weights)
    end = (1 << r)-1
    high = a+d
    actual = {}
    states = [s for s in range(end, -1, -1) if val[s] <= d]
    counts["rules"] += 1
    counts["states"] += len(states)
    for s in states:
        rest = end ^ s
        k = rest.bit_count()
        positions = [1 << i for i in range(r) if rest >> i & 1]
        actual[s] = {}
        for x in subsets(rest):
            bit = bool(f >> x & 1) or val[x]+val[s] > high
            left = [0]
            right = [0]
            for j, p in enumerate(positions):
                left.append(left[-1]+val[x & p])
                right.append(right[-1]+val[x & positions[k-j-1]])
            z = 0
            for j, p in enumerate(positions):
                if val[s | p] > d:
                    cost = left[j]+right[k-j-1]
                    assert cost == val[x & ~p]
                    reply = cost > high - val[s | p]
                    assert reply == (bool(f >> (x & ~p) & 1) or cost+val[s | p] > high)
                    counts["terminal"] += 1
                else:
                    reply = actual[s | p][x & ~p]
                    counts["child"] += 1
                if reply:
                    z |= p
            assert ((rest ^ x) & ~z == 0) if bit else (x & z == 0)
            total = x.bit_count()+z.bit_count()
            actual[s][x] = total > k or (total == k and bit)
            assert actual[s][x] == bit
            counts["ties"] += total == k
            counts["words"] += 1
    assert all(actual[0][x] == bool(f >> x & 1) for x in range(end+1))


def run():
    counts = dict.fromkeys(("rules", "states", "words", "ties", "terminal", "child"), 0)
    for r in range(5):
        family = tables(r)
        vectors = (product((0, 2, 3, 5), repeat=r) if r < 4 else
                   [(2, 3, 5, 7), (1, 1, 1, 1), (0, 0, 9, 10), (1, 2, 2**200, 2**255)])
        for weights in vectors:
            val = masses(r, weights)
            for d in sorted({0, 1, 2, 3, 5, 7, 10, sum(weights)}):
                for a in sorted({v + j for v in val for j in (-d, -1, 0, 1)}):
                    required = sum(1 << x for x, v in enumerate(val) if v > a+d)
                    forbidden = sum(1 << x for x, v in enumerate(val) if v < a)
                    for f in family:
                        if not (f & forbidden or required & ~f):
                            test(weights, a, d, val, f, counts)
    assert min(counts.values()) > 0
    return counts


if __name__ == "__main__":
    print(run())
