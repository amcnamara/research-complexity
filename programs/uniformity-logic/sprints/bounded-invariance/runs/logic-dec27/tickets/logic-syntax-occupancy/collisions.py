"""Check all individual interruption points on two circuits.

Records at tick starts are represented by the tick vertex, first
leader bit and second leader bit.  Check intra-visit loop erasure
by actually advancing over the retained letters.
"""
from collections import defaultdict
from returns import edge, root, tour


def tick(vertex, b, y):
    expected, nxt = edge(vertex, y)
    new_b = nxt[0][:-1] + (b,)
    return expected != b, (new_b, *nxt[1:])


def check(d):
    bits = tour(d)
    n = len(bits) // 2
    vertices = []
    v = root(d)
    for i in range(n):
        vertices.append(v)
        changed, v = tick(v, *bits[2*i:2*i+2])
        assert not changed
    assert v == vertices[0]
    owners = defaultdict(set)
    tried = repeats = removed = 0
    for i in range(n-d-1):
        if bits[2*i+1]:
            continue
        tried += 1
        changed, v = tick(vertices[i], 1-bits[2*i], 0)
        assert changed
        enter = v
        kept = []
        for j in range(i+1, i+d+1):
            b, y = bits[2*j:2*j+2]
            key = (v, b, y)
            owners[key].add(i)
            if key in kept:
                repeats += 1
                cut = kept.index(key)
                removed += len(kept)-cut
                kept = kept[:cut]
            kept.append(key)
            changed, v = tick(v, b, y)
            assert changed == (j == i+d)
        assert v == vertices[i+d+1]
        assert len(set(kept)) == len(kept)
        v = enter
        for k, (before, b, y) in enumerate(kept):
            assert before == v
            changed, v = tick(v, b, y)
            assert changed == (k == len(kept)-1)
        assert v == vertices[i+d+1]

    conflicts = defaultdict(set)
    for starts in owners.values():
        assert len(starts) <= d
        for i in starts:
            conflicts[i].update(j for j in starts if abs(i-j) > d+1)
    bound = max(map(len, conflicts.values()))
    assert bound <= d*d
    print(d, tried, repeats, removed, sum(map(len, conflicts.values())) // 2, bound)


def trains():
    """Check the shorter steering route from the handback."""
    tested = 0
    for d in range(3, 32, 2):
        for h in range(d):
            for n in range(1, min(h+1, (d-h+1)//2)+1):
                for phase in (0, 1):
                    zeros = (0,)*(d+1)
                    row = tuple((i//2) % 2 for i in range(d))
                    v = (row, zeros, phase, h)
                    begin = (1-phase)*3*d + d-h
                    for t in range(6*d):
                        r = t % (3*d)
                        _, v = edge(v, int(r % 2 == 0 and r < 2*n))
                        assert v[-1] == h + max(0, min(n, t-begin+1))
                    assert v == (row, zeros, phase, h+n)
                    tested += 1
    print("pulse trains", tested)


if __name__ == "__main__":
    assert __debug__
    print("d eligible erasures removed_ticks conflicting_pairs maximum_conflicts")
    check(3)
    check(5)
    trains()
