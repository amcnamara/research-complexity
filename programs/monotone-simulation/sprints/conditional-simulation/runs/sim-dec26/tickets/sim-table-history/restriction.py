"""Check small instances of the multipartite restriction, with explicit truth tables."""
from itertools import combinations, permutations, product
from math import comb

from checks import inside, subsets_of_size

SKIP, PLAIN, MARK = range(3)


def adjacent(a, b, host, m):
    """Local edge rules between nonsingleton parts, independent of the live bits.
    a, b are ordered by kind (bit < pos < row), then by part number.
    """
    kind, i, *x = a
    other, j, *y = b
    if (kind, i) == (other, j):
        return False
    if kind == "bit" and other == "pos":
        _, act = y
        required = j if act == SKIP else 2*m+j if act == MARK else None
        return required != i or x[0] == 1
    if kind == other == "pos":
        return i+1 != j or y[0] == x[0] + (x[1] != SKIP)
    if kind == "pos" and other == "row":
        return x[1] == SKIP or x[0] != y[0] or x[1] == MARK
    if kind == other == "row":
        return host[x[0]][1] != host[y[0]][1]
    return True


def records(m, i):
    for j, act in product(range(m+1), (SKIP, PLAIN, MARK)):
        nxt = j + (act != SKIP)
        if nxt > m or (i == 0 and j) or (i == 2*m-1 and nxt != m):
            continue
        yield "pos", i, j, act


def position_words(host, m):
    words = [()]
    for i in range(2*m):
        words = [p + (z,) for p in words for z in records(m, i)
                 if not p or adjacent(p[-1], z, host, m)]
    return words


def part_table(r, host):
    """Union of all transversal witnesses, projected to necessary positive links.
    Isolated spares cannot participate. Every core vertex is forced, so a one
    alternative requires exactly its own link, even with a common center.
    """
    m = len(host)
    row_parts = [[("row", i, e) for e, (u, _) in enumerate(host) if u == i]
                 for i in range(r)]
    supports = set()
    for positions in position_words(host, m):
        for rows in product(*row_parts):
            rest = positions + rows
            if not all(adjacent(a, b, host, m) for a, b in combinations(rest, 2)):
                continue
            need = 0
            for i in range(4*m):
                for b in (0, 1):
                    ok = all(adjacent(("bit", i, b), t, host, m) for t in rest)
                    if b:
                        assert ok
                    elif not ok:
                        need |= 1 << i
            supports.add(need)
    # Monotone closure on the 4m port bits.
    values = [x in supports for x in range(1 << (4*m))]
    for j in range(4*m):
        for x in range(len(values)):
            values[x] |= values[x & ~(1 << j)]
    return values


def host_table(r, host):
    sets = [{host.index((i, p[i])) for i in range(r)}
            for p in permutations(range(r)) if all((i, p[i]) in host for i in range(r))]
    return [any(all(x >> j & 1 for j in mask) for mask in sets)
            for x in range(1 << len(host))]


def retained(x, skip, m):
    indices = [i for i in range(2*m) if not skip >> i & 1]
    return sum(((x >> (2*m+i)) & 1) << j for j, i in enumerate(indices))


def test_host(r, host):
    m = len(host)
    skips = list(subsets_of_size(2*m, m))
    values = part_table(r, host)
    match = host_table(r, host)
    for x, actual in enumerate(values):
        expected = any(inside(s, x) and match[retained(x, s, m)] for s in skips)
        assert actual == expected
    checks = 0
    for count in range(m+1):
        for pins in subsets_of_size(4*m, count):
            slots = (pins | pins >> (2*m)) & ((1 << (2*m))-1)
            skip = next(s for s in skips if inside(slots, s))
            live = [i for i in range(2*m) if not skip >> i & 1]
            for z, answer in enumerate(match):
                data = skip | sum(((z >> j) & 1) << i for j, i in enumerate(live))
                x = skip | (data << (2*m))
                assert inside(pins, x) and values[x] == answer
                checks += 1
    return len(values), checks


def patterns():
    choices = 0
    for n in range(1, 9):
        for p in product([-1, 0, 1], repeat=n):
            fixed = sum(1 << j for j, b in enumerate(p) if b != -1)
            ones = sum(1 << j for j, b in enumerate(p) if b == 1)
            assert sum(x & fixed == ones for x in range(1 << n)) == 2**p.count(-1)
            choices += 1
    return choices


def main():
    ports = pins = hosts = 0
    for r in (1, 2):
        all_edges = list(product(range(r), repeat=2))
        for m in range(r, len(all_edges)+1):
            for host in combinations(all_edges, m):
                if not host_table(r, host)[-1]:
                    continue
                a, b = test_host(r, host)
                ports += a
                pins += b
                hosts += 1
    print("matched hosts", hosts, "port assignments", ports, "pin/subgraph pairs", pins)
    print("partial choice patterns", patterns())
    for r in range(1, 1001):
        v, m = (100*r)**2, 3*r
        k = (v+1)//2
        assert v//2 >= 4*m+6*m*(m+1)+3*r+4*m and k-6*m-r >= 8*m
        assert comb(k+2*r, 2) * 3 < comb(v, 2)
        assert (v-k-2*r)*(k-r)*3 > comb(v, 2)
    for v in range(3, 1001):
        V, c = 7*v, 3*v
        assert 3*(c*v + comb(c, 2) + c*c) >= 2*comb(V, 2)
    print("part budgets 1000, sevenfold padding 998")


if __name__ == "__main__":
    main()
