"""Exhaust tiny capped trees. Counts are integer multiples of 1/D.
The forced one-bit collision tables are a stress test, not asymptotic parameters.
"""
from itertools import product

words = [f"{j:04b}" for j in range(16)]
m = 7  # 15 valid input ranks, one unused
digits = [w[:2] for w in words[::4]]
laws = [[int(y == i) for y in range(15)] for i in range(15)] + [
    [1] * 15, [1 + 20*(y in [2, 3, 4, 6, 7, 10, 11]) for y in range(15)]
]


def cells(tree, cut):
    x = words[cut]
    ans = set()
    for u in tree:
        z = x[:len(u)]
        if u < z or u == x:
            ans.add((u, ""))
        if u == z and u != x:
            digit = x[len(u):len(u)+2]
            for i, bit in enumerate(digit):
                if bit == "1":
                    ans.add((u, digit[:i] + "0"))
    return ans


def ideal(tree, y):
    for j in (2, 4):
        z = words[y][:j]
        if z not in tree:
            return z, (int(z, 2)+1) << (4-j)
    return None, y


def routed(matches, y):
    s = words[y]
    for j in (2, 4):
        if s[:j] not in matches:
            return s[:j-2], s[j-2:j]
    return s, "00"


def hit(pair, query):
    u, a = pair
    return tuple(int((u, a[:j]) in query) for j in range(3))


def check(tree):
    exits = [ideal(tree, y) for y in range(15)]
    frontier = sorted({z for z, _ in exits if z and z[:-2] in tree
                       and any(len(u) == len(z) for u in tree)})
    tables = changes = 0
    queries = [cells(tree, cut) for cut in range(15)]
    changed = [0] * 15
    for mask in product((0, 1), repeat=len(frontier)):
        tables += 1
        matches = tree.union(z for z, bit in zip(frontier, mask) if bit)
        # Later false matches outside the pilot subtree may be arbitrary.
        if len(tree) == 3:
            matches.update(x for x in words if x[:2] not in tree)
        routes = [routed(matches, y) for y in range(15)]
        erasures = [int(u not in tree) for u, _ in routes]
        changes += sum(erasures)
        changed = [a+b for a, b in zip(changed, erasures)]
        means = []
        for cut, query in enumerate(queries):
            hits = [hit(route, query) for route in routes]
            lost = {z for y, (z, t) in enumerate(exits) if y <= cut < t}
            assert len(lost) <= 1
            assert all(sum(h) == (1-erasures[y]) * int(t <= cut)
                       for y, (h, (_, t)) in enumerate(zip(hits, exits)))
            means.append(list(map(sum, hits)))
            # For q=4/9, debiased independent flips add 20 per cell.
            for law in laws:
                d = sum(law)
                counts = [sum(v*h[j] for v, h in zip(law, hits)) for j in range(3)]
                assert sum(counts) <= d
                var = 20*len(query)*d*d + sum(a*(d-a) for a in counts)
                assert var <= (20*len(query)+1)*d*d
        for i in range(m):
            for y in range(15):
                value = means[i][y]+means[m-1][y]-means[m+i][y]
                t = exits[y][1]
                assert value == (1-erasures[y]) * ((t <= i) - (m <= t <= m+i))
    for y, (z, _) in enumerate(exits):
        assert 2*changed[y] == tables*int(z in frontier)
    return tables, changes


if __name__ == "__main__":
    trees = [{""}] + [{"", a} for a in digits] + [
        {"", a, a+b} for a in digits for b in digits]
    results = list(map(check, trees))
    print("trees, tables, erased routes", len(trees), *map(sum, zip(*results)))
