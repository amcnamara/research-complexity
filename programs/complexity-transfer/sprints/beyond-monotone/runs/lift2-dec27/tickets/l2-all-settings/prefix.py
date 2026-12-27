"""Check the explicit row-term price witnesses on the four-cube."""

from itertools import combinations
from cube import DIMS, EDGES, ENDS, MARK, N, P, T, TREE, V, edge

MASK = (1 << P)-1
STARS = [0xffff << (16*w) for w in range(V)]
FILLED = sum(STARS[w] for w in ENDS)
PAIRS = [(1 << (16*w+r)) | (1 << (16*w+r+(i ^ j)))
         for i, j in TREE for w in (i, j) for r in range(16) if not (i ^ j) & r]
CHORD = {e: 1 << i for i, e in enumerate(EDGES)}


def row(a):
    return [16*w+sum(d for d in DIMS if a & CHORD[edge(w, d)]) for w in range(V)]


def through(port):
    w, r = divmod(port, 16)
    a = sum(CHORD[edge(w, d)] for d in DIMS if r & d)
    return sum(1 << u for u in row(a))


def check(present, absent):
    # A row through the adjacent tuple avoids the unwanted port.
    difference = absent & ~present
    forbidden = difference & -difference
    assert forbidden and not forbidden & present
    witness = through((forbidden.bit_length()-1) ^ 1)
    x = witness | present | FILLED
    assert x & present == present and x & absent != absent
    assert any(not x & pair for pair in PAIRS)
    # J fails, every q_i is true. All masks are transparent for all cuts.
    assert x & FILLED == FILLED


def main():
    z = []
    for w in range(N):
        if len(z) == (N-T)//4:
            break
        if w+N not in ENDS and all((u, w) not in EDGES for u in z):
            z.append(w)
    reserve = set(ENDS) | set(z)
    assert len(z) == (N-T)//4
    k = sorted(set(range(V))-reserve)
    assert all(i in k or j in k for i, j in EDGES)
    order = k + z
    addresses = [0, (1 << len(EDGES))-1] + list(CHORD.values())
    prefixes = []
    for a in addresses:
        ports = row(a)
        for size in range(len(k), len(order)+1):
            prefixes.append(sum(1 << ports[w] for w in order[:size]))
    for x, y in combinations(prefixes, 2):
        if x & ~y:
            check(y, x)
        else:
            check(x, y)
    for x in prefixes:
        assert not x & FILLED and x.bit_count() >= 2
        for p in range(P):
            check(1 << p, x & ~(1 << p))
    for c, d in combinations(range(1 << T), 2):
        diff = c ^ d
        i = (diff & -diff).bit_length()-1
        x = (MASK ^ STARS[ENDS[i]]) | (1 << MARK[i])
        assert x & through(MARK[i]) == through(MARK[i])
        assert any(not x & pair for pair in PAIRS)
        assert all(x & g == g for g in prefixes)

        def first(setting):
            return all((x & (STARS[w] ^ (1 << m))) or setting >> j & 1
                       for j, (w, m) in enumerate(zip(ENDS, MARK)))

        assert first(c) != first(d)
    print(f"{len(prefixes)} prefixes, {len(prefixes)*(len(prefixes)-1)//2} pairs, "
          f"{len(prefixes)*P} input comparisons and 28 setting pairs passed.")


if __name__ == "__main__":
    main()
