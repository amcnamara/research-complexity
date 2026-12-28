"""Rank reduced records without enumerating words, paths or all subsets.

The only machine-specific operations are on individual rows and the static
test for missing successors. No reachability or acceptance test is used.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb
from random import Random

from payload import table, STAY, LEFT, RIGHT, atom_cost


def key(row):
    return row[0], tuple(t[0] for t in row[2])


def compatible(row, pair):
    src, reads = pair
    return row[1] == src and all(a != STAY or w == u
                                 for (_, w, a), u in zip(row[2], reads, strict=True))


def reduce_rows(rows, halt):
    current = {(s, t, tuple((u, 0 if t == halt else w, a) for u, w, a in cells))
               for s, t, cells in rows}
    while True:
        pairs = set(map(key, current))
        new = {v for v in current if v[1] == halt or
               any(compatible(v, pair) for pair in pairs)}
        if new == current:
            return current
        current = new


def project(rows, halt):
    pairs = sorted(set(map(key, rows)))
    records = set()
    for s, t, cells in rows:
        link = 0 if t == halt else next(i for i, pair in enumerate(pairs, 1)
                                       if compatible((s, t, cells), pair))
        body = tuple((u, 0 if a == STAY else w, a) for u, w, a in cells)
        records.add((s, link, body))
    assert len(records) == len(rows)
    return records


def restore(records, halt):
    pairs = sorted(set(map(key, records)))
    rows = set()
    for s, link, body in records:
        if link == 0:
            rows.add((s, halt, body))
        else:
            t, reads = pairs[link-1]
            cells = tuple((u, x if a == STAY else w, a)
                          for (u, w, a), x in zip(body, reads, strict=True))
            rows.add((s, t, cells))
    return rows


def weight(v):
    return v[0]+3+sum(map(atom_cost, v[2]))


def triples(w):
    for u in range(w-2):
        for a in range(3):
            v = w-3-u-a
            if v >= 0 and (a != STAY or v == 0):
                yield u, v, a


@cache
def ways(d, total):
    # d triples with the remaining amount assigned to the source index.
    if total < 3*d:
        return 0
    if not d:
        return 1
    return sum((2*(w-3)+1)*ways(d-1, total-w)
               for w in range(3, total-3*(d-1)+1))


def options(d, total):
    for w in range(3, total-3*(d-1)+1):
        group = ways(d-1, total-w)
        for cell in triples(w):
            yield cell, group


def row_rank(v, m):
    src, link, body = v
    total = weight(v)-3
    rank = 0
    for d, picked in zip(reversed(range(1, len(body)+1)), body, strict=True):
        for cell, group in options(d, total):
            if cell == picked:
                total -= atom_cost(cell)
                break
            rank += group
        else:
            raise AssertionError
    assert total == src
    return (m+1)*rank+link


def row_unrank(d, m, w, index):
    rank, link = divmod(index, m+1)
    body = []
    total = w-3
    for j in range(d, 0, -1):
        for cell, group in options(j, total):
            if rank < group:
                body.append(cell)
                total -= atom_cost(cell)
                break
            rank -= group
        else:
            raise AssertionError
    assert rank == 0
    return total, link, tuple(body)


def subset_rank(indices):
    return sum(comb(u, i) for i, u in enumerate(sorted(indices), 1))


def subset_unrank(size, count, index):
    result = []
    for i in range(count, 0, -1):
        low, high = i-1, size
        while low+1 < high:
            mid = (low+high)//2
            if comb(mid, i) <= index:
                low = mid
            else:
                high = mid
        result.append(low)
        index -= comb(low, i)
        size = low
    assert index == 0
    return result[::-1]


class Buckets:
    """Sets of m labelled projections on d tapes with exact sum of costs W."""
    def __init__(self, d, m, W):
        self.d, self.m, self.W = d, m, W
        self.low = 3+3*d
        self.high = W-(m-1)*self.low if m else self.low-1
        self.sizes = {w: (m+1)*ways(d, w-3) for w in range(self.low, self.high+1)}
        self.layers = {self.high+1: {(0, 0): 1}}
        for w in reversed(self.sizes):
            level = Counter()
            for (n, t), mass in self.layers[w+1].items():
                limit = min(self.sizes[w], m-n, (W-t)//w)
                for j in range(limit+1):
                    level[n+j, t+j*w] += comb(self.sizes[w], j)*mass
            self.layers[w] = level
        self.count = self.layers[self.low][m, W]

    def choices(self, w, n, t):
        for j in range(min(n, self.sizes[w], t//w)+1):
            tail = self.layers[w+1].get((n-j, t-w*j), 0)
            if tail:
                yield j, tail, comb(self.sizes[w], j)*tail

    def rank(self, records):
        grouped = defaultdict(list)
        for v in records:
            grouped[weight(v)].append(row_rank(v, self.m))
        idx = 0
        n, t = self.m, self.W
        for w in self.sizes:
            selected = grouped[w]
            for j, tail, mass in self.choices(w, n, t):
                if j == len(selected):
                    idx += subset_rank(selected)*tail
                    n, t = n-j, t-w*j
                    break
                idx += mass
            else:
                raise AssertionError
        assert n == t == 0 and idx < self.count
        return idx

    def unrank(self, idx):
        assert 0 <= idx < self.count
        result = set()
        n, t = self.m, self.W
        for w in self.sizes:
            for j, tail, mass in self.choices(w, n, t):
                if idx < mass:
                    group, idx = divmod(idx, tail)
                    for u in subset_unrank(self.sizes[w], j, group):
                        result.add(row_unrank(self.d, self.m, w, u))
                    n, t = n-j, t-w*j
                    break
                idx -= mass
            else:
                raise AssertionError
        assert n == t == idx == 0 and len(result) == self.m
        return result


def pack(q, d, alphabet, rows):
    raw = table(q, d, alphabet, rows)
    reduced = reduce_rows(rows, q-1)
    records = project(reduced, q-1)
    m, W = len(records), sum(map(weight, records))
    assert q+d+alphabet+4+W <= len(raw)
    family = Buckets(d, m, W)
    rank = family.rank(records)
    width = (family.count-1).bit_length()
    payload = format(rank, f"0{width}b") if width else ""
    assert len(payload) == width
    return (q, d, alphabet, m, W), payload


def unpack(meta, payload):
    q, d, alphabet, m, W = meta
    family = Buckets(d, m, W)
    assert len(payload) == (family.count-1).bit_length()
    records = family.unrank(int(payload or "0", 2))
    result = restore(records, q-1)
    table(q, d, alphabet, result)
    return result


def constants():
    def B(x):
        return x**3*(1+x)/(1-x)**2

    def F(x):
        return x**3*(1+x+x*x)/(1-x)**2

    a = Fraction(528, 1000)
    assert B(Fraction(527, 1000)) < 1 < B(a)
    assert Fraction(11, 4)*a**3/(1-a) < Fraction(86, 100)
    assert a*F(a)**3 < Fraction(90, 100)
    for f, lower in [(B, 52709828), (F, 51200848)]:
        assert f(Fraction(lower, 10**8)) < 1 < f(Fraction(lower+1, 10**8))
    print("root intervals and two strict slack inequalities checked")


def checks():
    constants()
    for w in range(3, 44):
        assert len(list(triples(w))) == 2*(w-3)+1
    sets = 0
    for n in range(11):
        for m in range(n+1):
            for v in combinations(range(n), m):
                assert subset_unrank(n, m, subset_rank(v)) == list(v)
                sets += 1
    print("small subsets checked", sets)
    # Exhaustive unordered pairs on one tape, including equal projections
    # with different successor indices.
    universe = set()
    pairs = 0
    for w in range(6, 12):
        universe.update((s, link, (cell,)) for s in range(w-5)
                        for cell in triples(w-3-s) for link in range(3))
    for W in range(12, 18):
        codes = {frozenset(v) for v in combinations(universe, 2)
                 if sum(map(weight, v)) == W}
        family = Buckets(1, 2, W)
        assert len(codes) == family.count
        for pair in codes:
            assert family.unrank(family.rank(pair)) == pair
        pairs += len(codes)
    print("two-record sets", pairs)
    # The stationary symbols are recovered from different linked reads.
    # A left move is retained verbatim, even if illegal at a specific head.
    special = [(0, 1, ((0, v, STAY),)) for v in (1, 2)]
    special += [(1, 3, ((v, 2, LEFT),)) for v in (1, 2)]
    # Broken successor chain. No acceptance search is needed for deletion.
    special += [(0, 2, ((0, 0, LEFT),)), (2, 2, ((0, 1, STAY),))]
    reduced = reduce_rows(special, 3)
    assert reduced == set(special[:2]+[(1, 3, ((v, 0, LEFT),)) for v in (1, 2)])
    meta, payload = pack(4, 1, 3, special)
    assert unpack(meta, payload) == reduced
    assert pack(4, 1, 3, special[::-1]+special[:2]) == (meta, payload)
    rng = Random(193)
    total = 0
    for q, d in product(range(1, 5), range(1, 4)):
        for _ in range(8):
            rows = []
            if q > 1:
                for _ in range(rng.randrange(1, 6)):
                    cells = tuple(tuple(rng.randrange(3) for _ in range(3)) for _ in range(d))
                    rows.append((rng.randrange(q-1), rng.randrange(q), cells))
            meta, payload = pack(q, d, 3, rows)
            assert unpack(meta, payload) == reduce_rows(rows, q-1)
            assert pack(q, d, 3, rows[::-1]) == (meta, payload)
            total += 1
    print("static table checks", total, "plus the successor and duplicate example")


if __name__ == "__main__":
    checks()
