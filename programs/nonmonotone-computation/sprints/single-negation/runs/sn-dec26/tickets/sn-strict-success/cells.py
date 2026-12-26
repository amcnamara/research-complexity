"""Exact integer checks of the same-input and small-support statements."""

from itertools import combinations_with_replacement, product


def pairs(cuts):
    good = 0
    for keep, fill in product((1, 2), (0, 1)):
        labels = [0, fill, fill, fill, fill, 1]
        labels[2 * keep - 1:2 * keep + 1] = [1, 0]
        l, j, t = [i for i in range(1, 6) if labels[i] != labels[i - 1]]
        good += int(cuts[t] or (cuts[l] and not cuts[j]))
    return good


def check_cells():
    cnt = full = 0
    for m in range(1, 65):
        for v, w, f in product(range(m + 1), range(m + 1), (0, 1)):
            correct = w if f else m - w
            if 3 * correct <= 2 * m:
                continue
            cnt += 1
            rank = min(2, 3 * v // m)
            cuts = []
            for j in range(3):
                cuts.extend((j * m <= 3 * v,
                             (j < 2 and (j + 1) * m <= 3 * v) or
                             (j * m <= 3 * v and (j + 2) * m < 3 * (v + w))))
            assert cuts == [2 * rank + f >= i for i in range(6)]
            assert (pairs(cuts) if f else 4 - pairs(cuts)) >= 3
            if 4 * correct > 3 * m:
                full += 1
                answer = (5 * m < 4 * (v + w) or
                          (3 * m < 4 * (v + w) and 2 * v < m))
                assert answer == bool(f)
    print("width two and four rows", cnt, "width one", full)


def check_support():
    heavy = light = 0
    for weights in combinations_with_replacement(range(1, 25), 4):
        m = sum(weights)
        # Largest possible integer error count below one third.
        e = (m - 1) // 3
        if weights[-1] > e:
            heavy += 1
            assert 4 * weights[-1] >= m
        else:
            light += 1
            assert weights[0] >= m - 3 * e
            assert sum(weights[:2]) > e
    print("four atoms, forced exact or uniform reweighting", heavy, light)


def check_boundary():
    # Improving one word by a sound positive correction never hurts.
    n = 3
    words = list(product((0, 1), repeat=n))
    count = 0
    for labels in product((0, 1), repeat=len(words)):
        f = dict(zip(words, labels))
        if any(f[x] > f[y] and all(i <= j for i, j in zip(x, y))
               for x in words for y in words):
            continue
        count += 1
        for x in words:
            for old in (0, 1):
                repaired = 0
                for z in words:
                    if f[z]:
                        out = old or all(i >= j for i, j in zip(x, z))
                    else:
                        out = old and any(i > j for i, j in zip(x, z))
                    assert old != f[x] or out == f[x]
                    repaired += (out == f[x])
                assert repaired >= 1
    print("positive and negative corrections on increasing three-bit tables", count)


if __name__ == "__main__":
    check_cells()
    check_support()
    check_boundary()
