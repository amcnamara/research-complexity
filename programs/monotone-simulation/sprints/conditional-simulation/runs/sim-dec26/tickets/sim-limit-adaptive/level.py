"""Independent finite controls for first differences and charged endpoints."""
from itertools import permutations, product
from math import factorial


def transcript(tree, x):
    node, trace = 1, []
    while node < len(tree):
        # Positive DNF or positive CNF. In the latter case a falsified
        # clause is certified by a term on the zero positions.
        terms, cnf = tree[node]
        match = (~x if cnf else x)
        witness = next((m for m in terms if (m & match) == m), None)
        bit = int((witness is not None) ^ cnf)
        trace.append((bit, witness, node))
        node = 2*node+bit
    return trace


def test():
    n = 4
    nodes = [((1, 6, 12), False), ((3, 10), False),
             ((9, 6), True), ((4, 3, 10), True)]
    words = range(1 << n)
    powers = [1 << i for i in range(n)]
    trees = edges = chain_checks = 0
    for arr in product(nodes, repeat=3):
        tree = (None,)+arr
        paths = [transcript(tree, x) for x in words]
        first = {}
        charges = [[0, 0] for _ in words]
        for x in words:
            for b in powers:
                if x & b:
                    continue
                y = x | b
                for i, (s, t) in enumerate(zip(paths[x], paths[y])):
                    if s[0] == t[0]:
                        continue
                    assert s[2] == t[2] and s[0] < t[0]
                    assert (s[1] is None) != (t[1] is None)
                    owner = x if s[1] is not None else y
                    charges[owner][i] |= b
                    first[x, b] = i
                    edges += 1
                    break
        for x, path in enumerate(paths):
            for i, (_, cert, _) in enumerate(path):
                assert charges[x][i] & ~(cert or 0) == 0
                assert charges[x][i].bit_count() <= 2
        for a in (1, 2, 4, 6, 7):
            mass = [a**x.bit_count()*(8-a)**(n-x.bit_count()) for x in words]
            for i in range(2):
                target = sum(mass[x]+mass[x | b] for (x,b), j in first.items()
                             if i == j)
                price = sum(mass[x]*charges[x][i].bit_count() for x in words)
                assert target <= 8*price <= 16*sum(mass)
        for order in permutations(powers):
            x = 0
            counts = [0, 0]
            for b in order:
                if (x, b) in first:
                    counts[first[x, b]] += 1
                x |= b
            assert counts[0] <= 1 and counts[1] <= 2
            chain_checks += 1
        trees += 1
    assert chain_checks == trees*factorial(n)
    return trees, edges, chain_checks


if __name__ == "__main__":
    print("trees, first changes, chains", *test())
