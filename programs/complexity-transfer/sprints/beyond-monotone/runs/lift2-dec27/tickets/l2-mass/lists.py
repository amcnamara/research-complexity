"""Bit-parallel replay of the physical list construction on a triangular prism."""
from functools import cache
from itertools import product


@cache
def plane(i, size):
    step = 1 << i
    out = ((1 << step) - 1) << step
    while 2 * step < size:
        out |= out << (2 * step)
        step *= 2
    assert step * 2 == size
    return out


class Circuit:
    def __init__(self):
        self.count = 0

    def fold(self, op, seq, default):
        it = iter(seq)
        value = next(it, default)
        for x in it:
            self.count += 1
            value = op(value, x)
        return value


def submasks(bits):
    current = bits
    while True:
        yield current
        if not current:
            return
        current = (current - 1) & bits


def run():
    base = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    matching = [(0, 4), (1, 5), (2, 3)]
    edges = base + matching
    n, m = 6, 12
    nr = 1 << m
    odd = 1 << (n - 1)
    nc = nr * odd
    allrows, allcols = (1 << nr) - 1, (1 << nc) - 1
    allbits = (allcols << nr) | allrows
    stars = [sum(1 << j for j, e in enumerate(edges) if w in e) for w in range(n)]
    masks = [((1 << 9)-1) ^ drop ^ (x << 9)
             for drop in [0] + [1 << j for j in range(9)] for x in range(8)]
    assert len(set(masks)) == 80

    # OR for a leaf failure, then binary combinations and reuse of states.
    c = Circuit()
    init = []
    demands = [plane(i, nc) for i in range(n-1)]
    last = allcols
    for a in demands:
        last ^= a
    demands.append(last)
    for v, star in enumerate(stars):
        ports = {}
        for x in submasks(star):
            raw = allrows
            chosen = 0
            for i in range(m):
                if star >> i & 1:
                    raw &= plane(i, nr) if x >> i & 1 else ~plane(i, nr)
                if x >> i & 1:
                    chosen ^= plane(i+n-1, nc)
            cols = allcols ^ chosen ^ demands[v]
            ports[x] = raw | (cols << nr)
        bank = {a: tuple(c.fold(int.__or__, (z for x, z in ports.items()
                      if ((x & a).bit_count() & 1) != b), 0) for b in (0, 1))
                for a in submasks(star)}
        init.append((star, bank))

    def merge(left, right):
        L, first = left
        R, second = right
        target = {d & (L ^ R) for d in masks}
        out = {}
        for a, b in product(first, second):
            if (a ^ b) & (L & R) or (a ^ b) not in target:
                continue
            u, w = first[a], second[b]
            pair = tuple((u[0] | w[i]) & (u[1] | w[i ^ 1]) for i in (0, 1))
            c.count += 6
            if a ^ b in out:
                pair = tuple(x & y for x, y in zip(pair, out[a ^ b]))
                c.count += 2
            out[a ^ b] = pair
        assert set(out) == target
        return L ^ R, out

    pairs = [merge(init[i], init[j]) for i, j in matching]
    full = merge(merge(pairs[0], pairs[1]), pairs[2])
    answer = full[1][0][1]
    assert answer & allrows == allrows
    marked = sum(((1 << odd)-1) << (d*odd) for d in masks)
    assert not ((answer >> nr) & marked)
    print("prism test gates", c.count, "rows", nr, "target masks", len(masks),
          "target columns", marked.bit_count(), "rejected among all", nc - (answer >> nr).bit_count(),
          "of", nc)

    # Redundant occurrence of pair 0 in two children. Their symmetric
    # difference drops it. Combine once more to restore the full set.
    both = merge(merge(pairs[0], pairs[1]), merge(pairs[0], pairs[2]))
    alt = merge(both, pairs[0])[1][0][1]
    assert (alt & allrows) == allrows and not ((alt >> nr) & marked)
    assert 0 <= alt <= allbits
    print("gates including overlapping check", c.count)


if __name__ == "__main__":
    run()
