"""Check both monotone directions on every binary permission triangle."""

from itertools import product

# A triangle with the 01,12 links also carrying the dual parity path.
LINKS = ((0, 1), (1, 2), (2, 0))
LABELS = tuple(product((0, 1), repeat=2))


def marginals(table):
    out = set()
    for mask in range(1, 16):
        if mask & ~table or mask.bit_count() % 2 == 0:
            continue
        # Unit total leaves only the marginal at label one to be checked.
        out.add(tuple(sum(x[j] for i, x in enumerate(LABELS)
                          if mask >> i & 1) % 2 for j in (0, 1)))
    return out


def dual(table, v):
    out = set()
    for a, b, p, q in product((0, 1), repeat=4):
        if (v == 0 and p) or (v == 2 and not q):
            continue
        if all(p ^ q == ((a & x) ^ (b & y))
               for i, (x, y) in enumerate(LABELS) if table >> i & 1):
            out.add((a, b, p, q))
    return out


def test(domains, flags, is_dual):
    def legal(i, a, b):
        return ((is_dual and not flags[i] or a[1] == b[0])
                and (not is_dual or i == 2 or a[3] == b[2]))

    edges = [{(x, y) for x in domains[i] for y in domains[j] if legal(i, x, y)}
             for i, j in LINKS]
    possible = any((a, b) in edges[0] and (b, c) in edges[1] and (c, a) in edges[2]
                   for a, b, c in product(*domains))
    # Unary consistency leaves a nonempty fixed point.
    current = domains
    while True:
        after = [{x for x in current[i]
                  if any((x, y) in edges[i] for y in current[(i+1) % 3])
                  and any((z, x) in edges[i-1] for z in current[i-1])}
                 for i in range(3)]
        if after == current:
            break
        current = after
    r1 = all(current)
    # Extension of each pair to the third vertex uses old pair relations.
    after = [{(x, y) for x, y in edges[i]
              if any((y, z) in edges[(i+1) % 3] and (z, x) in edges[i-1]
                     for z in domains[(i+2) % 3])}
             for i in range(3)]
    assert all(after) == possible
    assert r1 or not possible
    forest = not flags[2] if is_dual else not all(flags)
    if forest:
        assert possible == r1
    return possible, r1, forest


def check():
    results = {}
    forests = [0, 0]
    mismatches = [0, 0]
    for z in product(range(16), repeat=3):
        flags = [bool(z[i] & 10 or z[j] & 12) for i, j in LINKS]
        v = test([marginals(t) for t in z], flags, False)
        w = test([dual(t, i) for i, t in enumerate(z)], flags, True)
        assert v[0] != w[0]
        assert (not w[1]) <= v[0] <= v[1]
        results[z] = (not w[1], v[0], v[1])
        for i, t in enumerate((v, w)):
            forests[i] += t[2]
            mismatches[i] += t[0] != t[1]
    steps = 0
    for z, out in results.items():
        for i in range(3):
            for j in range(4):
                if not (z[i] >> j & 1):
                    zz = list(z)
                    zz[i] |= 1 << j
                    assert all(a <= b for a, b in zip(out, results[tuple(zz)]))
                    steps += 1
    print(len(results), "triangles,", steps, "monotonicity steps")
    print("primal and dual forest counts", forests, "off-forest misses", mismatches)


if __name__ == "__main__":
    check()
