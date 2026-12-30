"""Exact small checks of the common-slot proof. No solver or dependencies."""
from itertools import combinations, product
from collections import defaultdict


def connected(family):
    seen = {family[0]}
    while True:
        bigger = seen | {b for b in family if any(b & a for a in seen)}
        if seen == bigger:
            return len(seen) == len(family)
        seen = bigger


def stars():
    labels = set(range(5))
    splits = [frozenset(t) for t in combinations(labels, 2)]
    # All choices of most significant bit for each of the ten splits.
    families = tests = 0
    for i in labels:
        assert connected([b for b in splits if i not in b])
        for j in labels-{i}:
            assert connected([b for b in splits if not b & {i,j}])
    for leaders in product(*[sorted(b) for b in splits]):
        lead = dict(zip(splits, leaders))
        families += 1
        for i in labels:
            free = [b for b in splits if i not in b]
            assert len({lead[b] for b in free}) >= 2
            for b in free:
                h = lead[b]
                for j in b-{h}:
                    other = next(t for t in free if j not in t and h in t)
                    # Column word with only j on outside i. Price h positively.
                    for t in (b, other):
                        def weight(k):
                            return 2 if lead[t] == k else int(k in t)
                        assert weight(j) + 1 <= weight(h)
                k = next(lead[t] for t in free if lead[t] != h)
                assert any(not t & {i,h,k} for t in splits)
                tests += 1
    print("code orders, leader checks", families, tests)


def pay():
    # One-coordinate unit differences. Verify the two disjointness tests
    # and a disjoint correction to a three-slot vector with a visible row.
    values = range(-2, 3)
    for x, y in product(values, repeat=2):
        assert ((abs(x+y) == abs(x)+abs(y) and abs(x-y) == abs(x)+abs(y))
                == (x*y == 0))
    count = 0
    for a in product(values, repeat=3):
        for d in product(values, repeat=3):
            if any(x*y for x,y in zip(a,d)):
                continue
            assert (sum(abs(x+y) for x,y in zip(a,d)) == sum(map(abs,a))) == (not any(d))
            count += 1
    print("correction tests", count)


def mixed():
    # Same points, different decompositions. Two words give C_5+C_5.
    n = 5
    coords = [(i,i) for i in range(n)] + list(combinations(range(n), 2))
    words = list(product(range(2), repeat=n))
    def point(x):
        return tuple(x[i]*x[j] for i,j in coords)
    points = [point(x) for x in words]
    edges, conflicts = set(), 0
    decomp = defaultdict(list)
    for i,j in product(range(len(words)), repeat=2):
        s = tuple(a+b for a,b in zip(points[i], points[j]))
        decomp[s].append((i,j))
    groups = defaultdict(set)
    for b in combinations(range(n), 2):
        J = [k for k,(i,j) in enumerate(coords) if i in b and j in b]
        for s, pairs in decomp.items():
            # If the words differ on b, both orientations witness (2)
            # via a primary uniquely selecting the second outside word.
            witness = [(i,j) for i,j in pairs if any(words[i][h]!=words[j][h] for h in b)]
            if witness:
                assert len(witness) >= 2
                if len({words[i] for i,j in witness}) >= 2:
                    edges.add(s)
                groups[b, tuple(s[k] for k in J)].add(s)
    for (b,total), group in groups.items():
        i,j = sorted(set(range(n))-set(b))[:2]
        # Correlation inequality x_ij <= x_i cut by the coordinate box.
        pair = coords.index((i,j))
        gap = max(s[pair] for s in group)-min(s[i] for s in group)
        assert gap == 2
        conflicts += 1
    print("distinct sums, swapped witnesses, boxes failing by two",
          len(decomp), len(edges), conflicts)


if __name__ == "__main__":
    stars()
    pay()
    mixed()
