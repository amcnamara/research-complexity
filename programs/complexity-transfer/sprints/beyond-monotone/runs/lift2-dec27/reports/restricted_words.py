"""Finite checks of the two local steps in the sparse restriction argument."""
from itertools import combinations, product


def exterior():
    """K5, two fixed stars, arbitrary crossing addresses, charged outside."""
    edges = list(combinations(range(5), 2))
    stars = [[i for i, e in enumerate(edges) if u in e] for u in range(5)]
    inside = [i for i, e in enumerate(edges) if min(e) >= 2]
    demand = (1, 0, 0, 0, 0)
    boundary = edges.index((0, 2))
    mask = [int(i == boundary) for i in range(len(edges))]

    def label(x, u):
        return sum(x[i] << j for j, i in enumerate(stars[u]))

    def port(u, z):
        return 1 << (16*u+z)

    # Freeze two entire stars to singletons. Derive compatibility by
    # enumeration before using the shared-edge criterion.
    rows = {}
    for x in product(range(2), repeat=len(edges)):
        key = (label(x, 0), label(x, 1))
        rows.setdefault(key, []).append(x)
    adjusted = tuple(demand[u] ^ (sum(mask[i] for i in stars[u]) % 2)
                     for u in range(5))
    assert adjusted == (0, 0, 1, 0, 0)
    pairs = 0
    for a, b in product(range(16), repeat=2):
        xs = rows.get((a, b), [])
        assert len(xs) == (8 if (a ^ b) & 1 == 0 else 0)
        if not xs:
            continue
        assert len({tuple(x[i] for i in inside) for x in xs}) == 8
        exterior_ones = port(0, a) | port(1, b)
        for values in product(range(4), repeat=3):
            tables = [(c, c) for c in mask]
            for i, value in zip(inside, values):
                tables[i] = (value & 1, value >> 1)
            bob = 0
            for u in range(5):
                for z in range(16):
                    parity = sum(tables[i][(z >> j) & 1]
                                 for j, i in enumerate(stars[u])) % 2
                    if parity == demand[u]:
                        bob |= port(u, z)
            assert bob & ((1 << 32)-1) == (1 << 32)-1
            negative = (bob >> 32 << 32) | exterior_ones
            assert negative & ~bob == 0
            for x in xs:
                positive = sum(port(u, label(x, u)) for u in range(5))
                answer = positive & ~negative
                defect = {u for u in range(2, 5) if
                          sum(tables[i][x[i]] for i in stars[u] if i in inside)
                          % 2 != adjusted[u]}
                assert defect and answer == sum(port(u, label(x, u)) for u in defect)
                pairs += 1
    print("compatible settings, incompatible settings, products", len(rows),
          256-len(rows), pairs)


def saturation():
    """All monotone integer functions on three inputs with four values."""
    cuts = 0
    checked = 0
    examples = 0
    for p in product(range(4), repeat=8):
        if any(p[x] > p[x | i] for x in range(8) for i in (1, 2, 4)):
            continue
        cuts += 1
        greedy = all(p[x] == p[7] or any(p[x | i] > p[x] for i in (1, 2, 4))
                     for x in range(8))
        if all(p[x] + p[y] >= p[x | y] + p[x & y]
               for x in range(8) for y in range(8)):
            assert greedy
            checked += 1
        if greedy:
            cost = min(x.bit_count() for x in range(8) if p[x] == p[7])
            assert cost <= p[7]-p[0]
        else:
            examples += 1
    assert examples > 0
    print("monotone, submodular, fail single additions", cuts, checked, examples)


if __name__ == "__main__":
    exterior()
    saturation()
