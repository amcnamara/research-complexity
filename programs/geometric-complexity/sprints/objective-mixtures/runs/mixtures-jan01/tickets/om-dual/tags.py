"""Check tightness, spare labels and equations for the negative-face test."""

from itertools import combinations, product
from math import comb


def tight(masks, words, r):
    entries = 0
    for S in masks:
        assert len(S) <= r and all(0 <= x < 2*r for x in S)
        for w in words:
            assert all(i < 2*r for i in w)  # Last r labels are zero fillers.
            assert len(S & w) in (1, 2)
            entries += 1
    return entries


def loss(j):
    return (j-1)*(j-2)//2


def layout():
    # Two modes. Three chains carry x, y, xy in the refinement.
    r, modes, P = 9, (0, 1), 2
    chains = [(3+5*i, 4+5*i, 5+5*i, 6+5*i, 7+5*i) for i in range(3)]
    totals = [0, 0, 0, 0, 0]
    for tags in product((0, 1), repeat=6):
        totals[0] += 1
        base = [{P}, {P, *modes}] + [{P, a} for a in modes]
        for i, (x, nx, y, ny, item) in enumerate(chains):
            for j, (u, nu) in enumerate([(x, nx), (y, ny)]):
                base.extend([{u, nu}, {P, u}, {P, nu}, {P, u, nu}])
                base.extend({u, nu, a} for a in modes)
                compare = {item, nu} | {a for a in modes if tags[3*a+i] > j}
                base.append(compare)
                base.extend(compare | {a} for a in modes if tags[3*a+i] == j)
        def word(a, lengths):
            w = {P, a}
            for i, (x, nx, y, ny, item) in enumerate(chains):
                w.update({x if lengths[i] >= 1 else nx, y if lengths[i] >= 2 else ny})
                if lengths[i] > tags[3*a+i]:
                    w.add(item)
            return w
        ws = [word(a, L) for a in modes for L in product(range(3), repeat=3)]
        totals[1] += tight(base, ws, r)
        for a in modes:
            # If for every chain its two mode-anchor readings agree, these
            # masks suffice to eliminate every variable reading on the face.
            refined = [{a}, {P, a}]
            for x, _, y, _, _ in chains:
                refined.extend([{a, x}, {P, y}, {P, a, y}])
            x, y, nz = chains[0][0], chains[1][0], chains[2][1]
            refined.extend([{x, nz}, {y, nz}, {x, y, nz}])
            labels = [x, y]
            restricted = {(u, v): word(a, [u, v, u*v])
                          for u, v in product(range(2), repeat=2)}
            totals[2] += tight(base+refined, restricted.values(), r)
            for I in product(range(2), repeat=2):
                S = {p for p, bit in zip(labels, I) if bit}
                for J, w in restricted.items():
                    assert loss(len(S & w)) == loss(sum(u*v for u, v in zip(I, J)))
                    totals[3] += 1
                    totals[4] += not (S & w)
    return totals


def padding():
    # Integer coefficient test of the uniform filler formula after clearing
    # the common denominator, including S empty and S full.
    count = 0
    for r in range(3, 7):
        core, fill = list(range(r)), list(range(r, 2*r))
        def cost(i, j):
            return (-1)**i * (7*i-3*j+1)
        def value(S):
            return 2 + sum(cost(i, i) for i in S) + sum(
                cost(i, j) for i, j in combinations(sorted(S), 2))
        def scaled(S):
            m = r-len(S)
            return (r*(r-1)*value(S)
                    + m*(r-1)*sum(cost(i, i) + sum(cost(j, i) for j in S) for i in fill)
                    + m*(m-1)*sum(cost(i, j) for i, j in combinations(fill, 2)))
        c = scaled(set())
        singles = {i: scaled({i})-c for i in core}
        pairs = {(i, j): scaled({i, j})-c-singles[i]-singles[j]
                 for i, j in combinations(core, 2)}
        for d in range(r+1):
            for S in combinations(core, d):
                actual = sum(value(S+T) for T in combinations(fill, r-d))
                assert actual*r*(r-1) == scaled(S)*comb(r, r-d)
                assert scaled(S) == c+sum(singles[i] for i in S)+sum(
                    pairs[z] for z in combinations(S, 2))
                count += 1
    return count


if __name__ == "__main__":
    print("Arrays, base, refined, perturbed and disjoint entries", *layout())
    print("Uniform padding checks", padding())
