"""Compare the two-cut summary and the external projection on joined affine lists."""
from itertools import product


def dim(words):
    assert words and len(words).bit_count() == 1
    return len(words).bit_length() - 1


def directions(words):
    x = min(words)
    return {y ^ x for y in words}


def hull(m):
    raw = [i for i in range(8) if m >> i & 1]
    space = {raw[0]}
    for v in raw[1:]:
        space |= {x ^ v ^ raw[0] for x in space}
    return frozenset(space)


def summary(pairs):
    cut = {a for a, _ in pairs}
    x, w = min(pairs)
    zero = {a ^ x for a, v in pairs if v == w}
    fiber = {v for a, v in pairs if a == x}
    return cut, zero, dim(fiber)


def replay(j, t):
    # Bits in each list item are joint, further cut, exterior (low to high).
    mask = (1 << j) - 1
    split = 1 << (j+t)

    def combine(x, y):
        return {(a >> j) | ((b >> j) << t) for a in x for b in y if not (a ^ b) & mask}

    def lift(x, y):
        return {(a & mask) for a in x & y if a <= mask}

    hubs = {hull(m) for m in range(1, 256)}
    table = {}
    passed = shrank = grew = 0
    for x, y in product(hubs, repeat=2):
        a, z, f = summary({(u % split, u // split) for u in x})
        b, w, g = summary({(u % split, u // split) for u in y})
        out = {((u % split >> j) | ((v % split >> j) << t),
                (u // split) | ((v // split) << (3-j-t)))
               for u in x for v in y if not (u ^ v) & mask}
        assert bool(combine(a, b)) == bool(out)
        if not out:
            continue
        h = dim(lift(directions(a), directions(b)))
        k = dim(lift(z, w))
        assert summary(out) == (combine(a, b), combine(z, w), f+g+h-k)
        table[x, y] = f+g+h-k
        passed += 1
        shrank += k > 0
        grew += h > k
    print("joint, further cut", j, t, "feasible", passed, "hidden", shrank, "net gain", grew)
    assert shrank and grew
    if t:
        return
    lists = [None] + [hull(i) for i in range(1, 256)]
    best = [-1]*65536
    additions = repaired = 0
    for i in range(65536):
        a, b = i & 255, i >> 8
        d = table.get((lists[a], lists[b]))
        score = -1 if d is None else i.bit_count()-d
        prev = [best[i ^ (1 << k)] for k in range(16) if i >> k & 1]
        additions += len(prev)
        repaired += score >= 0 and -1 in prev and min(a.bit_count(), b.bit_count()) > 1
        best[i] = max([score] + prev)
        assert score == best[i]
    print("all masks", len(best), "increments", additions, "repairable predecessors", repaired)
    assert repaired


if __name__ == "__main__":
    for shared, remaining in [(1, 0), (2, 0), (1, 1)]:
        replay(shared, remaining)
