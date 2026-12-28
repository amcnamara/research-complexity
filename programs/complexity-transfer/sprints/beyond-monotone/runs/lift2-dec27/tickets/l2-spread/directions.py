"""Small exact affine-row and coupling checks for directions.md."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


# Squared cycle, edges labelled by distinct unit masks.
V = 24
edges = [(i, (i+d) % V) for i in range(V) for d in (1, 2)]
edge = {frozenset(e): 1 << j for j, e in enumerate(edges)}
assert len(edge) == 2*V
inc = [sum(bit for e, bit in edge.items() if w in e) for w in range(V)]
assert all(s.bit_count() == 4 for s in inc)


def face(shift, gauge, pinned):
    def e(a, b):
        return edge[frozenset(((shift+a) % V, (shift+b) % V))]

    # All lists below use position masks in the ambient edge coordinates.
    rows = [(0,)]*V
    data = [(0,2), (1,2), (3,2), (5,7), (6,7), (8,7)]
    controls = data + [(4,2), (9,10)]
    rows[2] = (e(0,2) | e(1,2), e(4,2))
    rows[7] = (e(5,7) | e(6,7),)
    for a, lock in ((9,pinned), (13,not pinned)):
        x,y,z,t = e(a,a+1), e(a+1,a+2), e(a+1,a+3), e(a+2,a+3)
        rows[a+1] = (0, x|y, x|z, y|z) if lock else (0, x|y|z)
        rows[a+2] = (0, y|t)
        rows[a+3] = (0, z|t)
    # The second leaf stays fixed, balancing the number of directions.
    for a,b in controls:
        rows[a] = (0, e(a,b))
    translated = [None]*V
    for i,row in enumerate(rows):
        w = (shift+i) % V
        translated[w] = tuple(z ^ (gauge & inc[w]) for z in row)
    return translated, [(shift+a) % V for a,_ in controls]


def status(rows):
    # The detector is given no rotation, gauge or switch addresses.
    directions, units = [], []
    for w,row in enumerate(rows):
        assert all(x & ~inc[w] == 0 for x in row)
        pairs = {a ^ b for a,b in combinations(row, 2)}
        directions.extend(a for a in pairs if a.bit_count() >= 2)
        units.extend(a for a in pairs if a.bit_count() == 1)
    W = {0}
    for a in directions:
        W.update({x ^ a for x in W})
    return len(directions), sum(u not in W for u in units)


def check_words():
    words = stages = 0
    for shift, gauge in product(range(V), (0, 0x7563ACE4BE21, 0xFFFFFFFFFFFF)):
        for pinned in (False, True):
            rows, control = face(shift, gauge, pinned)
            # Check all assignments before imposing switch restrictions.
            # XOR zero in edge coordinates means agreement at both ends.
            # Separate the list choices into disjoint halves.
            ordinary = [row for w,row in enumerate(rows) if w not in control]
            compatible = set()
            for choices in product(*ordinary):
                syndrome = 0
                for a in choices:
                    syndrome ^= a
                compatible.add(syndrome)
            possible = set()
            for mask in range(256):
                syndrome = 0
                for j,w in enumerate(control):
                    syndrome ^= rows[w][(mask >> j) & 1]
                if syndrome in compatible:
                    possible.add(mask)
            for x in range(256):
                observed = list(rows)
                for j,w in enumerate(control):
                    if not (x >> j) & 1:
                        observed[w] = rows[w][:1]
                C,D = status(observed)
                assert C == 9
                assert D == (x & 127).bit_count() + pinned*(x >> 7)
                # Two copies of x1 AND x2, with a private third column.
                assert any(m & x == m for m in possible) == (
                    (x & 3 == 3 or bool(x & 64)) and x & 24 == 24)
                words += 1
            hit = []
            for i,x in enumerate((3+24+128, 5+24+64)):
                assert x.bit_count() == 5 and any(m & x == m for m in possible)
                observed = list(rows)
                for j,w in enumerate(control):
                    if not (x >> j) & 1:
                        observed[w] = rows[w][:1]
                hit.append(status(observed)[1])
                stages += 1
            assert hit == ([5,5] if pinned else [4,5])
    print("physical words", words, "aligned stages", stages)


def counts():
    pairs = bounds = 0
    R, L = 5, 5
    arrays = list(combinations_with_replacement(range(4), L))
    for x,y in product(arrays, repeat=2):
        delta = max(sum(a >= t for a in x)-sum(b >= t for b in y)
                    for t in range(5))
        shifted = y[delta:] + y[:delta]
        assert sum(a > b for a,b in zip(x, shifted)) <= delta
        pairs += 1
        if delta > 1:
            continue
        mass = Counter()
        for stage in range(R):
            layer = Counter({stage:1})
            for law in [y]*stage + [x]*(R-stage):
                old, layer = layer, Counter()
                for w,num in old.items():
                    for z in law:
                        layer[w+z] += num
            mass.update(layer)
        assert sum(mass.values()) == R * L**R
        for b in range(1, R):
            hits = sum(a for _,a in mass.most_common(b))
            assert hits <= b*L**R + (R-1)*min(R,b,3)*delta*L**(R-1)
            bounds += 1
    print("quantile couplings", pairs, "optimal list checks", bounds)


if __name__ == "__main__":
    check_words()
    counts()
