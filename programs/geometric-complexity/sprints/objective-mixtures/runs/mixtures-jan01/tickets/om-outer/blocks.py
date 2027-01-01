"""Integer checks on four selector lists with balanced triple projections."""
from itertools import combinations, permutations, product


def replay():
    colors = [(x, y, z, (x+y+z) % 4) for x, y, z in product(range(4), repeat=3)]
    s = len(colors)
    slots = range(4)
    edge = list(permutations(range(s), 2))
    pairs = list(combinations(slots, 2))
    bins = 0
    for triple in combinations(slots, 3):
        for signs in product((0, 1), repeat=3):
            for k in slots:
                assert sum(all(row[i] == (3-k if sign else k)
                               for i, sign in zip(triple, signs)) for row in colors) == 1
                bins += 1

    # A finite demonstration of the gap with the same four coarse bins.
    # At s=64 the asymptotic small blocks are singletons. To stress the
    # chain test also allow permutations of adjacent items in each bin.
    def ranks(order):
        return tuple(order.index(i) for i in range(s))

    lists = [tuple(sorted(range(s), key=lambda i: colors[i][a])) for a in slots]
    steps = entries = tight = 0
    for swap in product((0, 1), repeat=4):
        p = [ranks(tuple(seq[i ^ bit] for i in range(s))) for seq, bit in zip(lists, swap)]
        mask = [[int(v[j] < v[i]) for i, j in edge] for v in p]
        for a in slots:
            assert sum(mask[a]) * 2 == len(edge)
            for i in range(s):
                assert sum(z for z, (u, _) in zip(mask[a], edge) if u == i) == p[a][i]
                assert sum(z for z, (_, u) in zip(mask[a], edge) if u == i) == s-1-p[a][i]
                steps += 1

        for a, b in pairs:
            for signs in product((0, 1), repeat=2):
                group = [[i for i, row in enumerate(colors)
                          if all(row[u] == (3-k if sign else k)
                                 for u, sign in zip((a, b), signs))] for k in slots]
                assert all(len(g) == 4 for g in group)
                for lab, sign in zip((a, b), signs):
                    oriented = [s-1-i if sign else i for i in p[lab]]
                    for low, high in zip(group, group[1:]):
                        assert max(oriented[i] for i in low) < min(oriented[i] for i in high)

        # Check actual endpoint words and the worst independent perturbation
        # at scale 4/2^20 for each pair of single selected literals.
        # A double literal has net perturbation zero by complementary entries.
        for state in product(range(4), repeat=4):
            u = sum(z in (1, 2) for z in state)
            fixed = sum(z == 3 for z in state)
            active = [(a, z == 2) for a, z in enumerate(state) if z in (1, 2)]
            hits = [fixed + sum(mask[a][e] ^ sign for a, sign in active)
                    for e in range(len(edge))]
            for x, y in ((set(), set()), ({2, 7}, {3, 5}), (set(range(30)), set(range(30, s)))):
                counts = [h + (i in x) + (j in y) for h, (i, j) in zip(hits, edge)]
                for mode in (0, 1, 2):
                    loss = sum((h+mode-1)*(h+mode-2)//2 for h in counts)
                    assert loss >= 0
                    if mode == fixed == 0 and u >= 2:
                        assert loss * 1048576 >= len(edge) * 4 * (u*(u-1)//2)
                    entries += 1
                    tight += int(loss == 0)

    # An illegal combination of two aligned score lists and an
    # anti-aligned selector pair law in the unrestricted product.
    pair_mass = 0
    excess = pair_mass + 2*min(p[0]) - (s - 1)
    assert excess == -(s-1)  # normalized loss -1/s
    print("bins", bins, "joint rank checks", steps, "words and modes", entries,
          "ties", tight, "bad unrestricted loss", excess, "/", len(edge))


if __name__ == "__main__":
    replay()
