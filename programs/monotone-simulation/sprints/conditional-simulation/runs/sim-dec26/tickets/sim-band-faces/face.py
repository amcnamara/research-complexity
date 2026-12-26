"""Finite controls for the attained-key and padding arguments in face.md."""
from itertools import combinations, product


def ranks(keys):
    r, previous = 0, 0
    for key in keys:
        r += previous > key[1]
        yield r
        previous = key[1]


def subsequences():
    # Each row is absent, present only on the source, or retained as well.
    # Both answers may occur on the same address.
    universe = list(product(range(5), range(2)))
    count = tight = tails = 0
    for pattern in product(range(3), repeat=len(universe)):
        keys = [row for row, state in zip(universe, pattern) if state]
        face = [row for row, state in zip(universe, pattern) if state == 2]
        if not face or len(set(y for _, y in face)) < 2:
            continue
        rank = dict(zip(keys, ranks(keys)))
        m = 1 + max(rank.values())
        j = 1 + max(ranks(face))
        p = min(rank[row] for row in face if row[1])
        q = max(rank[row] for row in face if not row[1])
        for low in range(p+1):
            for high in range(max(low, q), m):
                assert j + low + (m-1-high) <= m
                tight += j == high-low+1
                tails += rank[face[0]] < low or rank[face[-1]] > high
                count += 1
    return count, tight, tails


def padding():
    count = savings = 0
    for a, c, e, b in combinations(range(10), 4):
        # Remove strictness of the four inequalities.
        c, e, b = c-1, e-2, b-3
        for up, down in product(range(6), repeat=2):
            lo = 13
            width = b-a+1 + max(0, down-c+a) + max(0, up-b+e)
            for d in range(1, 20):
                offsets = [z for z in range(lo+d) if lo <= z+a and z+b < lo+d
                           and lo+down <= z+c and z+e+up < lo+d]
                assert bool(offsets) == (width <= d)
                if offsets:
                    z = lo-a+max(0, down-c+a)
                    assert z == offsets[0]
                    assert all(lo <= z+g+j-i < lo+d for g in (c, e)
                               for i in (0, down) for j in (0, up))
                    savings += d < b-a+1+up+down
                count += 1
    return count, savings


def native():
    # The minimum yes and maximum no overlap. Test their exact endpoints.
    checked = 0
    for v in (5, 6):
        k = (v+1)//2
        edges = list(combinations(range(v), 2))
        q = len(edges)
        masks = [sum(1 << edges.index(pair) for pair in combinations(c, 2))
                 for c in combinations(range(v), k)]
        possible = [set() for _ in range(q+1)]
        for word in range(1 << q):
            possible[word.bit_count()].add(any(word & mask == mask for mask in masks))
            checked += 1
        first = k*(k-1)//2
        s, r = divmod(v, k-1)
        last = q - ((k-1)*s*(s-1)//2+r*s)
        for g, answers in enumerate(possible):
            assert (True in answers) == (g >= first)
            assert (False in answers) == (g <= last)
    return checked


if __name__ == "__main__":
    print("key bounds, equalities, cases with external tail", subsequences())
    print("padding tests, savings over full boxes", padding())
    print("native graphs", native())
