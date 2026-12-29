"""Finite checks of the structural reductions, with no bound on list count."""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def verify_graphs(k):
    rows = range(k)
    edge = lambda i, j: 1 << (k*i+j)
    matchings = [(p, sum(edge(i, p[i]) for i in rows))
                 for p in permutations(rows)]
    nonempty = queries = unused = 0
    for graph in range(1 << (k*k)):
        accepted = [(p, mask) for p, mask in matchings if mask & graph == mask]
        if not accepted:
            continue
        nonempty += 1
        rho = accepted[0][0]
        reach = [sum(1 << j for j in rows if edge(i, rho[j]) & graph)
                 for i in rows]
        for h in rows:
            for i in rows:
                if reach[i] >> h & 1:
                    reach[i] |= reach[h]
        used = 0
        for p, mask in accepted:
            used |= mask
        # The allowed edges on directed cycles are exactly those in
        # some perfect matching. Other allowed edges may cross colours.
        for i, j in product(rows, repeat=2):
            position = edge(i, rho[j])
            assert bool(position & used) == bool(position & graph and reach[j] >> i & 1)
        # In a strict step of the condensation the reachable set shrinks.
        order = [k-reach[i].bit_count() for i in rows]
        for x in combinations(rows, k//2):
            z = {rho[i] for i in x}
            if any({p[i] for i in x} != z for p, _ in accepted):
                continue
            a = [2*order[i]+int(i in x) for i in rows]
            b = [a[rho.index(j)] for j in rows]
            for pos in bits(graph):
                i, j = divmod(pos, k)
                assert a[i] <= b[j]
                if used >> pos & 1:
                    assert a[i] == b[j]
                elif (i in x) != (j in z):
                    unused += 1
            queries += 1
    print("k, graphs with matching, sound half-sets, unused crossing incidences:",
          k, nonempty, queries, unused)


def threshold_cases():
    top = 4
    allowed = [(x, y) for x in range(top+1) for y in range(1, top+2) if x <= y]
    total = 0
    for sample in combinations_with_replacement(allowed, 4):
        rows, cols = zip(*sample)
        inv = sum(x > y for x, y in product(rows, cols))
        for d in (2, 3, 8):
            a = len(sample)
            h = min(t for t in range(top+1) if d*sum(x > t for x in rows) <= a)
            below = sum(y < h for y in cols)
            assert a*below <= d*inv
            assert all(x == h for x, y in sample if x == y and not (x > h or y < h))
            total += 1
    print("conditional samples and threshold parameters:", total)


def shapes():
    checks = 0
    for k in (8, 16, 32, 64, 128, 256):
        scales = [1 << h for h in range(k.bit_length())]
        for a, b in product(range(k+1), repeat=2):
            # Geometric sums with M = area, scaled to integers.
            left = sum(a*(k//h) for h in scales if a <= h)
            right = sum(b*h for h in scales if a > h)
            assert left <= 2*k and right <= 2*a*b
            # Probability estimate, here checked against the weaker
            # with-replacement bound used before exponentiation.
            assert comb(k-b, a)*k**a <= comb(k, a)*(k-b)**a
            checks += 1
    print("rectangle dimensions checked:", checks)


if __name__ == "__main__":
    verify_graphs(2)
    verify_graphs(4)
    threshold_cases()
    shapes()
