"""Finite checks of the diagonal and of fixed-rank raw covers."""

from itertools import combinations_with_replacement, product


def diagonal():
    checks = holes = cuts = 0
    for k in range(1, 11):
        for r in combinations_with_replacement(range(k), k + 1):
            possible = [i for i in range(k) if r[i] >= i]
            j = possible[-1]
            assert r[j] == r[j + 1] == j
            if possible != list(range(j + 1)):
                holes += 1
            for i in range(k + 1):
                assert (j >= i) == any(r[s] >= s for s in range(i, k))
                cuts += 1
            checks += 1
    # Fewer than k optional edges may leave no repeated rank.
    for k in range(2, 15):
        r = tuple(range(k))
        assert all(a != b for a, b in zip(r, r[1:]))
    return checks, holes, cuts


def persistence():
    # A nondecreasing guard on a chain turns on at its first index, or never.
    trials = 0
    for k in range(1, 6):
        for r in combinations_with_replacement(range(k), k + 1):
            i = max(j for j in range(k) if j <= r[j])
            for step in range(1, 5):
                w = [5 + step * j for j in range(k + 1)]
                for start, label in product(range(k + 2), range(w[-1] + 3)):
                    on = start <= i
                    legal_no = all(label >= w[j] for j in range(start, k + 1) if r[j] == i)
                    yes_witness = on and label <= w[i]
                    for cutoff in range(w[i], w[i + 1]):
                        fires = on and label <= cutoff
                        assert not (yes_witness and not fires)
                        assert not (legal_no and fires)
                        trials += 1
    return trials


def best_labels():
    # Every assignment of a three-level isotone rank on the three-bit cube.
    # The target is AND of two bits with an optional third bit.
    count = 0
    for ranks in product(range(3), repeat=8):
        if any(ranks[x] > ranks[x | (1 << i)] for x in range(8) for i in range(3)):
            continue
        for i in range(3):
            no = [x for x in range(8) if ranks[x] == i and x & 3 != 3]
            for term in range(8):
                bad = [x for x in no if x & term == term]
                best = max((x.bit_count() for x in bad), default=0)
                for label in range(4):
                    assert (label >= best) == all(y.bit_count() <= label for y in bad)
                    count += 1
    return count


if __name__ == "__main__":
    print("rank paths, non-prefix sets, suffix cuts:", diagonal())
    print("persistent guard checks:", persistence())
    print("least label tests:", best_labels())
