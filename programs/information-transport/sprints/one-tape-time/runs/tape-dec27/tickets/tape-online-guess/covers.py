"""Finite audits for the visit budget and overlapping label inequality."""
from collections import Counter, defaultdict
from itertools import combinations, product


def walks(stats):
    for steps in (5, 6):
        for moves in product((-1, 0, 1), repeat=steps):
            at = [0]
            for dx in moves:
                at.append(at[-1] + dx)
            total = sum(map(abs, moves))
            for w, h in ((2, 1), (2, 2), (3, 2), (3, 3)):
                alternatives = []
                for a in range(w):
                    slabs = [(x-a)//w for x in at]
                    crossings = sum(x != y for x, y in zip(slabs, slabs[1:]))
                    alternatives.append((crossings, a, slabs))
                assert sum(x[0] for x in alternatives) == total
                crossings, shift, slabs = min(alternatives)
                assert w*crossings <= total
                for advances in combinations(range(steps), 4):
                    pieces = defaultdict(list)
                    consumed = Counter()
                    visits = []
                    snapshots = 0
                    memory = defaultdict(int)
                    saved = {}
                    for j, slab in enumerate(slabs[:-1]):
                        piece = slab, consumed[slab]//h
                        cursor = sum(i < j for i in advances)
                        if not visits or visits[-1][0] != piece:
                            visits.append([piece, cursor, cursor])
                        if piece not in pieces:
                            if piece[1]:
                                assert saved[slab] == memory[slab]
                                snapshots += 1
                            else:
                                assert memory[slab] == 0
                        pieces[piece].append(j)
                        # Synthetic old-cell write. The only head motion
                        # is that in the enumerated walk.
                        memory[slab] ^= 1 << ((at[j]-shift) % w)
                        if j in advances:
                            consumed[slab] += 1
                            visits[-1][2] += 1
                            if consumed[slab] % h == 0:
                                saved[slab] = memory[slab]
                    assert snapshots <= 4//h
                    assert len(visits) <= 1 + crossings + snapshots
                    assert [k for _, start, end in visits for k in range(start, end)] == list(range(4))
                    for piece, indices in pieces.items():
                        got = [k for z, start, end in visits if z == piece for k in range(start, end)]
                        assert got == [k for k, j in enumerate(advances) if j in indices]
                        assert len(got) <= h
                    stats["walks"] += 1
                    stats["multi-visit piece"] += len(visits) > len(pieces)
                    stats["snapshots"] += snapshots
                    stats["empty visit interval"] += any(a == b for _, a, b in visits)


def covers(stats):
    # Inputs on each side have three possible values. A mask says which
    # of three labels can be supplied by an actual history of that value.
    sides = []
    for masks in product(range(8), repeat=3):
        sizes = [sum(m >> l & 1 for m in masks) for l in range(3)]
        sides.append((masks, max(m.bit_count() for m in masks), sizes))
    for (x, a, sizes), (y, b, other) in product(sides, repeat=2):
        common = [(i & j).bit_count() for i in x for j in y]
        area = sum(t > 0 for t in common)
        areas = [s*t for s, t in zip(sizes, other)]
        assert sum(common) == sum(areas)
        assert area**2 <= sum(areas)**2 <= 9 * a*b * max(areas)
        stats["covers"] += 1
        stats["overlapping"] += max(common) > 1
        stats["nonempty equality cases"] += area > 0 and area**2 == 9*a*b*max(areas)


def local_edges(stats):
    for n in range(1, 14):
        for mask in range(1, 1 << n):
            vertices = [j for j in range(n) if mask >> j & 1]
            e = sum((j-i).bit_count() == 1 for i, j in combinations(vertices, 2))
            # e <= a*log2(a), using integers throughout.
            assert (1 << e) <= len(vertices)**len(vertices)
            stats["vertex subsets"] += 1


if __name__ == "__main__":
    stats = Counter()
    walks(stats)
    covers(stats)
    local_edges(stats)
    for key, value in sorted(stats.items()):
        print(key, value)
