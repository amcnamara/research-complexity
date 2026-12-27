"""Local port maps for the four-clique replacement in cliques.md.

Run python3 -B cliques.py. A local row tuple has an exterior bit at
position zero and its three internal bits in increasing neighbor order.
The internal-edge order is 01, 02, 03, 12, 13, 23.
"""

from itertools import combinations, product


def words(n):
    return list(product((0, 1), repeat=n))


sites = range(4)
edges = list(combinations(sites, 2))
incident = [[i for i, e in enumerate(edges) if v in e] for v in sites]
tuples = words(4)
zero = (0,) * 4


def local(t, a):
    return tuple((t[v],) + tuple(a[i] for i in incident[v]) for v in sites)


def route(t):
    return local(t, t[1:] + (0, 0, 0))


def parity(t, table):
    return sum(table[2*i + x] for i, x in enumerate(t)) % 2


def check():
    # Each coherent internal choice cancels its two incidences for every
    # possible set of selected cells. Outside cells then decide the parity.
    cancellations = 0
    for a, values in product(words(6), repeat=2):
        contributions = [sum(values[i] for i in incident[v]) % 2 for v in sites]
        assert sum(contributions) % 2 == 0
        # Every edge really uses the same address at both ends.
        rows = local(zero, a)
        for i, (v, w) in enumerate(edges):
            assert rows[v][1 + incident[v].index(i)] == rows[w][1 + incident[w].index(i)] == a[i]
        cancellations += 1

    # The reverse wiring must reproduce all base Bob tables for every
    # distribution of the four local charges, including even local total.
    routings = 0
    for table, charge, t in product(words(8), tuples, tuples):
        rows = route(t)
        tables = [table[2*i:2*i+2] for i in sites]
        spokes = [tuple(x ^ charge[i] for x in tables[i]) for i in (1, 2, 3)]
        center = tables[0] + sum(spokes, ())
        assert (parity(rows[0], center) == charge[0]) == (parity(t, table) == sum(charge) % 2)
        for i in (1, 2, 3):
            assert parity(rows[i], tables[i] + spokes[i-1] + zero) == charge[i]
        routings += 1

    # Enumerate fillings surviving the leaf form once, then fold every
    # nonempty set of ports and check its edit price.
    image = [route(t) for t in tuples]
    for t in tuples:
        fills = [local(t, a) for a in words(6)]
        possible = [rows for rows in fills if all(
            x == (x[0], x[0], 0, 0) for x in rows[1:])]
        assert possible == [route(t)]
    tested = 0
    for mask in range(1, 1 << 16):
        chosen = [image[i] for i in range(16) if mask >> i & 1]
        allowed = [set(col) for col in zip(*chosen)]
        assert sum(len(s) - 1 for s in allowed) <= 4*(len(chosen) - 1)
        # Only the spoke assignment can survive the leaf tests.
        for i in range(16):
            present = all(row in allowed[j] for j, row in enumerate(image[i]))
            assert present == bool(mask >> i & 1)
        tested += 1

    for extra in product(range(16), repeat=4):
        cap = 1
        for d in extra:
            cap *= 1 + d
        assert min(cap, 16) - 1 <= 4*sum(extra)
    print("Internal cancellations, routed table tests, nonempty masks, size profiles:",
          cancellations, routings, tested, 16**4)


if __name__ == "__main__":
    check()
