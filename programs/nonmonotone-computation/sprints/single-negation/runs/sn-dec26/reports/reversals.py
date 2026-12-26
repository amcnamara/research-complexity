"""Finite controls for reversals.md. Run with Python 3, no dependencies."""
from itertools import combinations
from random import Random


def neighbors(rows, group, live):
    return set().union(*(rows[i] for i in group)) & live


def graphs():
    rng = Random(12376)
    count = pairs = trimmed = 0
    for k in (1, 2, 3, 4):
        n = 6 * k
        full = set(range(n))
        for trial in range(21):
            # Include isolated vertices up to the forbidden bound and a
            # collection of low degree vertices. Check the hypothesis first.
            if trial == 0:
                left = [set() if i < k-1 else set(range(k-1, n)) for i in range(n)]
            else:
                left = [{j for j in full if rng.random() < .85} for _ in full]
                if k == 1:
                    left = [full.copy() for _ in full]
                if trial % 2 == 1:
                    for i in range(k-1):
                        left[i] = {i}
            if any(len(full - neighbors(left, g, full)) >= k
                   for g in combinations(full, k)):
                continue
            rows = [left, [{i for i in full if j in left[i]} for j in full]]
            live = [full.copy(), full.copy()]
            while True:
                bad = next(((s, g) for s in (0, 1) for size in range(1, k+1)
                            for g in combinations(live[s], size)
                            if len(neighbors(rows[s], g, live[1-s])) < 2*size), None)
                if bad is None:
                    break
                side, group = bad
                live[side].difference_update(group)
                trimmed += len(group)
                assert len(live[side]) > n-k
            for i in live[0]:
                reach = {i}
                for step in range(2*(k-1).bit_length()+1):
                    reach = neighbors(rows[step % 2], reach, live[1-step % 2])
                assert reach == live[1]
                pairs += len(reach)
            count += 1
    assert trimmed and count >= 25
    print("eligible graphs, connected opposite pairs, removed anchors", count, pairs, trimmed)


def controls():
    checks = 0
    for j in range(2, 6):
        words = range(1 << (2*j))
        y = [x for x in words if x.bit_count() == j]
        z = [x for x in words if x.bit_count() == j-1]
        u = y[0]
        for mask in (words.stop - 1 - u, 1):
            for a in y:
                for c in z:
                    # Weights b+2, b+1 for b=7.
                    v, w = int(bool(a & mask)), int(bool(c & mask))
                    gap = 9 + 8*(v-w)
                    assert gap >= 1
                    expected = (a == u and bool(c & mask)) if mask != 1 else (
                        not a & 1 and bool(c & 1))
                    assert (8*(1-v)*w > 7*gap) == expected
                    checks += 1
    print("extremal pairs in the two controls", checks)


def extension():
    count = 0
    words = range(16)
    y = [x for x in words if x.bit_count() == 2]
    z = [x for x in words if x.bit_count() == 1]
    for a in range(1 << len(y)):
        for b in range(1 << len(z)):
            add = [p for i, p in enumerate(y) if (a >> i) & 1]
            cut = [q for i, q in enumerate(z) if (b >> i) & 1]
            # Use a positive separator on the retained extrema only.
            keep = [p for p in y if p not in add]
            for x in words:
                value = any(p & x == p for p in keep + cut)
                value |= any(p & x == p for p in add)
                value &= all(x & ~q != 0 for q in cut)
                assert value == (x.bit_count() >= 2)
                count += 1
    print("restored full-cube evaluations", count)


if __name__ == "__main__":
    graphs()
    controls()
    extension()
