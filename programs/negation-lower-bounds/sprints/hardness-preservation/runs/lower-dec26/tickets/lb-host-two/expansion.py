"""Small exact checks of the label refinement and exposure in expansion.md."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def choose_masks(n, r):
    for subset in combinations(range(n), r):
        yield sum(1 << i for i in subset)


def refinement():
    # A fixed prediction can be bad on a rare refinement cell.
    # Average over the original slice, with the refinement still in force.
    cases = forces = 0
    for h, s in [(4, 2), (5, 3), (7, 5)]:
        xs = list(choose_masks(h, s))
        for label in (lambda x: 0, lambda x: x % 3, lambda x: x.bit_count() ^ (x >> 2)):
            for word in range(2**h):
                answer = {x: int((word & x).bit_count() % 3 == 0) for x in xs}
                pred = {k: int(2 * sum(answer[x] for x in xs if label(x) == k)
                               >= sum(label(x) == k for x in xs))
                        for k in map(label, xs)}
                errs = sum(pred[label(x)] != answer[x] for x in xs)
                for side in (0, 3, 11, word, word >> 1):
                    cells = defaultdict(list)
                    for x in xs:
                        cells[label(x), (x & side) == 0].append(x)
                    bad = Fraction()
                    for cell in cells.values():
                        pairs = sum(answer[x] != answer[xp]
                                    for x, xp in product(cell, repeat=2))
                        bad += Fraction(pairs, len(cell))
                        near = [i for i in range(h)
                                if sum(not (x >> i & 1) for x in cell)*2*h < len(cell)]
                        all_in = sum(all(x >> i & 1 for i in near) for x in cell)
                        assert 2 * all_in >= len(cell)
                        assert Fraction(len(cell), 2*len(xs)) <= Fraction(s, h)**len(near)
                        forces += 1
                    assert bad <= 2*errs
                    cases += 1
    return cases, forces


def reweight():
    # Four inside and two exterior positions, bias 1/3 off the padding,
    # mask bias 1/4, hence pool bias 1/2. The hidden subset may be
    # chosen after seeing both records. Compare before averaging the image.
    n, hidden, cap = 6, 3, 2
    totals = Counter()
    cases = 0
    images = list(choose_masks(n, hidden))
    for image in images:
        for pool in range(16):
            for outside in range(0, 64, 16):
                # All reference masses in units of 1/(16*9).
                weight = 2**(2 - outside.bit_count())
                for remove in range(64):
                    if remove & ~image or remove.bit_count() > cap:
                        continue
                    if remove & (pool | outside):
                        continue
                    d = pool | (remove & 15)
                    y = outside | (remove & 48)
                    totals[image, d, y] += weight
                    cases += 1
    factor = sum(comb(hidden, j) * 2**j for j in range(cap + 1))
    for (image, d, y), mass in totals.items():
        assert mass <= factor * 2**(2-y.bit_count())
    for d, y in product(range(16), range(0, 64, 16)):
        # An observable set that depends on both modified records.
        fixed = d & (y >> 3 | 1)
        for j in (1, 2):
            actual = sum(totals[image, d, y] for image in images
                         if (image & fixed).bit_count() >= j)
            bound = (factor * 2**(2-y.bit_count()) * len(images) *
                     comb(fixed.bit_count(), j) * Fraction(hidden, n)**j)
            assert actual <= bound
    return cases


def graph():
    # Use the full neighborhoods of two sources for the small cut.
    # Every crossing must escape two covered vertices in all the retained graphs.
    n = 5
    count = orders = 0
    edges = list(combinations(range(n), 2))
    vertices = set(range(n))
    for flags in product((0, 1, 2, 3), repeat=len(edges)):
        # Only retain digraphs with at least 3 targets per source pair.
        out = [set() for _ in range(n)]
        for (i, j), flag in zip(edges, flags):
            if flag & 1:
                out[i].add(j)
            if flag & 2:
                out[j].add(i)
        if any((out[i] | out[j] | {i, j}) != vertices for i, j in edges):
            continue
        count += 1
        for order in permutations(range(n)):
            # In a prefix of length three, at least two sources have a
            # later neighbor outside the prefix. Their targets may coincide.
            rest = vertices - set(order[:3])
            for i, j in combinations(order[:3], 2):
                assert rest <= out[i] | out[j]
            assert sum(bool(out[i] & rest) for i in order[:3]) >= 2
            orders += 1
    return count, orders


if __name__ == "__main__":
    print("refinements, cells", refinement(), "record preimages", reweight(),
          "graphs, orders", graph())
