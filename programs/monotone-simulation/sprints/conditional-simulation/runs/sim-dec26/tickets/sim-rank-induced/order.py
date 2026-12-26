"""Test the order for an arbitrary pair map before adding degree filters.

For all inputs on up to six vertices, propagate every smaller tuple through
the Boolean cube, then merge results at each larger tuple. Thus a recorded
inclusion always has two actual nested graphs, even before taking closure.
"""
from itertools import combinations


def run(v):
    edges = list(combinations(range(v), 2))
    rest = range(2, v)
    bit = {e: 1 << i for i, e in enumerate(edges)}

    def observe(x):
        left = {u for u in rest if x & bit[0, u]}
        right = {u for u in rest if x & bit[1, u]}
        both = left & right
        inside = sum(bool(x & bit[u, w]) for u, w in combinations(sorted(both), 2))
        return (int(bool(x & bit[0, 1])), len(left), len(right),
                len(both), len(left | right), inside)

    records = [observe(x) for x in range(1 << len(edges))]
    keys = sorted(set(records))
    codes = {t: 1 << i for i, t in enumerate(keys)}
    lower = [codes[t] for t in records]
    for e in bit.values():
        for x in range(len(records)):
            if x & e:
                lower[x] |= lower[x ^ e]
    realized = dict.fromkeys(keys, 0)
    for t, data in zip(records, lower):
        realized[t] |= data
    hits, lost_union, lost_induced = 0, 0, 0
    for small in keys:
        for large in keys:
            actual = bool(codes[small] & realized[large])
            ordered = [x <= y for x, y in zip(small, large)]
            assert actual == all(ordered), (small, large)
            hits += actual
            lost_union += not actual and all(ordered[:4]+ordered[5:])
            lost_induced += not actual and all(ordered[:5])
    print(v, len(records), len(keys), hits, lost_union, lost_induced)


if __name__ == "__main__":
    for size in range(2, 7):
        run(size)
