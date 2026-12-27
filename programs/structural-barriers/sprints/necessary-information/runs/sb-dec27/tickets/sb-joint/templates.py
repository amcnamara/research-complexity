"""Reproduce the local residue and test the common outside prices."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

# Six edges on four vertices with a second copy of the last edge.
edges = [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 1), (0, 1)]
C = set(range(7))
stars = [{i for i, e in enumerate(edges) if v in e} for v in range(4)]
H, L, R, N = (set(range(i, j)) for i, j in [(7,11), (11,15), (15,19), (19,32)])
parts = H, L, R, N
O = H | L | R | N
selected = set(range(4))
for group, number in zip(parts, (2, 2, 2, 5)):
    selected.update(sorted(group)[:number])
price = [F(29, 6*edges.count(e)) for e in edges] + [5]*4 + [3]*4 + [4]*17


class Wheel:
    """Consecutive occurrences in each part, separately by selection bit."""
    def __init__(self):
        self.pointer = Counter()

    def row(self, inside, counts, hits):
        result = set(inside)
        for part, total, hits_here in zip(parts, counts, hits):
            for places, k in [(part & selected, hits_here),
                              (part - selected, total - hits_here)]:
                slots = tuple(sorted(places))
                assert 0 <= k <= len(slots)
                for _ in range(k):
                    result.add(slots[self.pointer[slots] % len(slots)])
                    self.pointer[slots] += 1
        return result


def loads(block, universe=range(32)):
    return [sum(i in row for row in block) for i in universe]


def certificate():
    wheel = Wheel()
    rows = []
    for j in range(75):
        f = 1 + (j >= 54)
        r = 3 if j < 32 else 0
        h = 1 if f == 2 else j % 2
        l = f-h
        g = 1 + j % 2 if r else 0
        total = 3 + (j < 39)
        rows.append(wheel.row(C, (f, f, r, 8-2*f-r), (h, l, g, total-h-l-g)))
    assert loads(rows, O) == [24]*25
    assert all(len(r) == 15 and C <= r for r in rows)
    assert sum(len(r & selected) - 7 for r in rows) == 39
    return rows


def template(block):
    if block:
        length, width = 774, 366
        p1, p2, p3, a, b, hh, ll, rr, extra = 132, 111, 48, 306, 102, 525, 321, 534, 33
        rows = certificate()
    else:
        length, width = 148, 70
        p1, p2, p3, a, b, hh, ll, rr, extra = 34, 18, 16, 58, 18, 106, 66, 106, 14
        rows = []
    wheel = Wheel()
    for multiplicity, inside, counts, hits in [
        (p1, C, (1,1,0,6), (0,0,0,3)),
        (p2, C, (2,2,0,4), (1,1,0,1)),
        (p3, C, (2,2,3,1), (1,1,1,0)),
        (b, set(), (0,3,3,10), (0,2,1,4)),
    ]:
        rows.extend(wheel.row(inside, counts, hits) for _ in range(multiplicity))
    for i in range(a):
        h, l, r = [1 + (i < amount-a) for amount in (hh, ll, rr)]
        s = 7 + (i < extra) - h - l - r
        rows.append(wheel.row(set(), (3,2,3,7), (h,l,r,s)))
    if not block:
        rows.extend(wheel.row(star, (1,2,1,8), (0,1,0,4)) for star in stars)
    assert len(rows) == length and loads(rows) == [width]*32
    assert min(map(len, rows)) == 15
    for row in rows:
        assert len(row & selected) >= 7
        cost = sum(price[i] for i in row)
        if row & C in (C, set()):
            assert cost == 61 and len(row & R) % 3 == 0
        else:
            assert not block and row & C in stars and cost == F(123, 2)
            assert len(row & R) == 1
    signatures = Counter(tuple(i in r for r in rows) for i in range(32))
    print("Template", length, "width", width, "multiplicities",
          dict(Counter(signatures.values())))
    if block:
        assert signatures[tuple(0 in r for r in rows)] == 7
        assert sum(n > 5 for n in signatures.values()) == 1
    return rows


def tests():
    assert len(selected) == 15 and sum(price) == 129 and min(price) > 2
    assert all(len(s & selected) == 2 for s in stars)
    assert all(3 <= len(s) <= 4 for s in stars)
    assert all(not s <= u and not u <= s for s, u in combinations(stars, 2))
    assert sum(1 for x in range(26) for a in range(8)
               if x+a >= 15 and 8*x+25*a >= 175 and x+2*a < 19) == 0
    counts = []
    for ns in product(range(5), repeat=4):
        if sum(ns) <= 4 and sum(ns) % 3 == 1:
            if len({ns[i] + ns[j] for i, j in edges}) == 1:
                counts.append(ns)
    assert counts == [(1, 1, 1, 1)]
    # Test independent three-coordinate covers on each 15-label choice.
    arcs = [[{i for i in range(15) if (s*i-j) % 15 < 7} for j in range(15)]
            for s in (1, 2, 4)]
    assert all(a & b & c for a, b, c in product(*arcs))
    base, block = template(False), template(True)
    for d in (0, 1, 2, 7):
        h, k = 148+774*d, 70+366*d
        assert 129*k-61*h == 2 and k % 3 == 1
        assert loads(base+block*d) == [k]*32
        assert (7*h+14)//15 <= k < F(19, 39)*h
    print("Star multiplicities", counts, "and 3375 separate cover tests passed.")


if __name__ == "__main__":
    tests()
