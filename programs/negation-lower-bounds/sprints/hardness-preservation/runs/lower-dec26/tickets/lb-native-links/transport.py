"""Exhaustive small test of the cell coupling in layers.md."""
from itertools import combinations_with_replacement, permutations, product


def check():
    # Every pair of marginals on three cells with probabilities in quarters.
    draws = list(combinations_with_replacement(range(3), 4))
    cases = nonzero = partial = ordered = tight = 0
    for x, y in product(draws, repeat=2):
        couplings = [tuple(1 << (3*i+j) for i, j in zip(x, seq))
                     for seq in set(permutations(y))]
        cuts = [([i for i in range(3) if mask >> i & 1],
                 sum(mask >> i & 1 for i in x)) for mask in range(8)]
        for relation in range(512):
            nbr = [relation >> (3*i) & 7 for i in range(3)]
            ymass = [sum(mask >> j & 1 for j in y) for mask in range(8)]
            deficit = max(mass - ymass[union(nbr[i] for i in rows)]
                          for rows, mass in cuts)
            # Optimize directly over all permutations of four equiprobable atoms.
            best = min(sum(not (p & relation) for p in matching)
                       for matching in couplings)
            assert deficit == best
            cases += 1
            nonzero += best > 0
            partial += 0 < best < 4
            if not relation & ((1 << 3) | (1 << 6) | (1 << 7)):
                # Cell index is the weight. Here all decreasing pairs are cheap.
                ordered += 1
                for matching in couplings:
                    if sum(not (p & relation) for p in matching) != best:
                        continue
                    # e=2, only joined pairs of weights (0,2) are far.
                    far = sum(bool(p & relation & (1 << 2)) for p in matching)
                    assert sum(y)-sum(x) >= 2*far-2*best
                    tight += sum(y)-sum(x) == 2*far-2*best and far and best and 1
    print("instances", cases, "positive deficit", nonzero, "partial", partial,
          "ordered", ordered, "tight with far and loss", tight)


def union(bits):
    out = 0
    for value in bits:
        out |= value
    return out


if __name__ == "__main__":
    check()
