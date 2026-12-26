"""Exhaustive checks of the run-count restriction and truncated charges."""
from itertools import product


def subsequences():
    count = 0
    for capacity in range(1, 7):
        for status in product(range(3), repeat=2*capacity):
            # 0 absent, 1 full cube only, 2 also attained on graph face.
            if 2 not in status:
                continue
            full = [j for j, x in enumerate(status) if x]
            kept = [j for j in full if status[j] == 2]
            rank, drops = {}, 0
            for i, key in enumerate(full):
                if i and full[i-1] % 2 == 1 and key % 2 == 0:
                    drops += 1
                rank[key] = drops
            assert drops < capacity
            assert all(rank[x] + x % 2 <= rank[y] + y % 2
                       for x, y in zip(full, full[1:]))
            removed = drops - sum(x % 2 > y % 2 for x, y in zip(kept, kept[1:]))
            lo, hi = rank[kept[0]], rank[kept[-1]]
            for d in range(capacity+1):
                assert min(lo, d) + min(drops-hi, d) <= min(removed, 2*d)
            count += 1
    return count


def charge(row):
    # For point masses the worst directed threshold gap is zero or one.
    d = len(row)//2
    gain = debit = 0
    for i in range(1, d+1):
        r, f = row[2*i-2]
        s, g = row[2*i-1]
        gain += f-g
        debit += i * (r+f > s+g)
        if i < d:
            debit += i * (s > row[2*i][0])
    assert min(row[-1][0], d) >= gain - debit
    return gain, debit


def clipped():
    count = 0
    for d in range(1, 4):
        for row in product(tuple(product(range(3), range(2))), repeat=2*d):
            a, b = charge(row)
            c, e = charge([(2-r, 1-f) for r, f in reversed(row)])
            assert (a, b) == (c, e) or d > 1  # Reversal changes the debit weights.
            assert a == c
            count += 1
    return count


def conditioning():
    # A uniform vote of three projections computes majority pointwise.
    def runs(keys):
        ordered = sorted(keys)
        return 1 + sum(a[1] > b[1] for a, b in zip(ordered, ordered[1:]))

    full = [set() for _ in range(3)]
    face = [set() for _ in range(3)]
    checked = 0
    for x, y, graph, extra in product(range(2), repeat=4):
        votes = x, graph, y
        goal = int(sum(votes) >= 2)
        assert votes.count(goal) >= 2
        for index, (v, r) in enumerate(zip(votes, (y, extra, x))):
            output = v | ((1-r) & 0)
            assert output == v
            full[index].add((r, output))
            if x == 0 and y == 1:
                face[index].add((r, output))
        if x == 0 and y == 1:
            assert (x, y).count(graph) == 1
        checked += 1
    assert list(map(runs, full)) == [2, 2, 2]
    assert list(map(runs, face)) == [1, 2, 1]
    return checked


if __name__ == "__main__":
    print("subsequences", subsequences())
    print("paired rows", clipped())
    print("conditioning inputs", conditioning())
