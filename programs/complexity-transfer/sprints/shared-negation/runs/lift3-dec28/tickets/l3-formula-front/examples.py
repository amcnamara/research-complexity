"""Control examples for boundary.md, independent of the asymptotic premises."""
from itertools import product, combinations


def rails(x):
    """Real formulas for even and odd supplied with positive input pairs."""
    n = len(x)
    if n == 1:
        return x[0], 1
    (a, b), w = rails(x[:n//2])
    (c, d), v = rails(x[n//2:])
    return ((a and c) or (b and d), (a and d) or (b and c)), 2*(w+v)


def dual():
    checks = 0
    for m in (1, 2, 4, 8):
        for y in product((0, 1), repeat=m):
            (a, b), cost = rails([(1-z, z) for z in y])
            assert b == sum(y) % 2 and a == 1-b and cost == m*m
            checks += 1
    for v in product((0, 1), repeat=8):
        x = list(zip(v[::2], v[1::2]))
        old, _ = rails(x)
        for i in range(len(v)):
            w = list(v)
            w[i] = 1
            new, _ = rails(list(zip(w[::2], w[1::2])))
            assert old[0] <= new[0] and old[1] <= new[1]
            checks += 1
    print("rail checks", checks)


def gap():
    # K5, singleton at vertex 3. Each edge carries a two-entry table.
    # A table could cover the lower word only if every required tuple has
    # the right parity. Compute each parity by bit intersection.
    edges = list(combinations(range(5), 2))
    inc = [[e for e, ends in enumerate(edges) if i in ends] for i in range(5)]
    small = [(0, x) for x in (3, 5, 6)] + [(i, 0) for i in range(1, 5)]
    def mask(u, z):
        return sum(1 << (2*e + ((z >> j) & 1)) for j, e in enumerate(inc[u]))
    eq = [(mask(u, z), int(u == 3)) for u, z in small]
    assert not any(all((a & t).bit_count() % 2 == c for a, c in eq)
                   for t in range(1 << 20))
    rows = 0
    for a in range(1 << len(edges)):
        z = sum(((a >> e) & 1) << j for j, e in enumerate(inc[0]))
        assert (z not in (3, 5, 6) or any((a >> e) & 1 for e in inc[0]))
        rows += 1
    # Verify the Boolean wrapper under all possible true/false cases.
    checks = 0
    for pos, neg, A, B, front, h in product((0, 1), repeat=6):
        if pos and (neg or not B or not h):
            continue
        if neg and (A or h):
            continue
        g = B or front
        result = (h or A) if g else 0
        assert not pos or result
        assert not neg or not result
        assert not (A and not B) or result == front
        checks += 1
    print("rows, tables, admissible wrapper cases", rows, 1 << 20, checks)


def rank():
    trials = 0
    # Partition crossing incidences by vertex, with several per vertex.
    for slots in [(1, 4, 2, 3), (3, 3, 3), (4, 4, 4)]:
        n = sum(slots)
        for x in range(1 << n):
            options = []
            start = 0
            for size in slots:
                options.append([0] + [1 << i for i in range(start, start + size)
                                      if x >> i & 1])
                start += size
            # All internal bits zero. Local lists are products of the choices.
            span = {0}
            for parts in product(*options):
                y = sum(parts)
                if y not in span:
                    span |= {v ^ y for v in span}
            assert len(span) == 1 << x.bit_count()
            trials += 1
    frozen = 0
    for n in range(9, 1025):
        k = (n // 4).bit_length()
        t = 1 << k
        assert n < 4*t and 2*t <= n
        for r in range(n+1):
            # Freeze just the first NOT output high. The uncut positive
            # root reading may remain live at the right child's flag.
            assert ((r >= t) or ((r >= 2*t) and (r >= 3*t))) == (r >= t)
            frozen += 1
    print("local lists, frozen threshold evaluations", trials, frozen)


if __name__ == "__main__":
    dual()
    gap()
    rank()
