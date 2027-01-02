"""Small layout tests for the full-field payment on the switching family."""
from collections import Counter
from itertools import combinations, product
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def recover_classes(n, copies):
    slots = 2*n*copies
    nf = (2*n+1)*copies
    fillers = 3*slots-nf
    positions = list(range(nf))
    # Put the markers last. Pair the two consecutive groups in each variable.
    marks = set(positions[-copies:])
    words = list(product((0, 1), repeat=n))
    def value(u, x):
        return u in marks or x[u//(2*copies)] == u//copies % 2
    one, two = Counter(), Counter()
    total, rest, patterns = 0, 0, 0
    for size in range(1, 5):
        weight = comb(fillers, slots-size)
        for p in combinations(positions, size):
            if any(sum(value(i, x) for i in p) not in (1, 2) for x in words):
                continue
            total += weight
            rest += weight*(slots-size)
            patterns += 1
            for i in p:
                one[i] += weight
            for e in combinations(p, 2):
                two[e] += weight
    assert 12*rest >= fillers*total
    # Even perturbing each mass by this many units of the reserve
    # cannot close the observed gaps. The factor covers both directions.
    error = 8 * comb(3*slots, 2)
    assert fillers*(max(one.values()) + error) < rest - fillers*error
    order = sorted(positions, key=one.get)
    assert set(order[:copies]) == marks
    assert one[order[copies]] - one[order[copies-1]] > error
    for u in order[copies:]:
        def entry(w):
            return two[tuple(sorted((u, w)))]
        row = sorted([i for i in order[copies:] if i != u], key=entry, reverse=True)
        assert {j//copies for j in row[:copies]} == {(u//copies) ^ 1}
        assert entry(row[copies-1])-entry(row[copies]) > error
    return patterns


def profile(n):
    words = list(product((0, 1), repeat=n))
    zero = (0,)*n
    def word(*idx):
        return tuple(int(i in idx) for i in range(n))
    checks, ambiguous = 0, 0
    for v in product((-1, 0, 1), repeat=n):
        if sum(bool(a) for a in v) < 2:
            continue
        def hits(w, x):
            return sum(a and int((a > 0) == bool(u)) for a, u in zip(w, x))
        table = {x: 17*g(hits(v, x)) for x in words}
        def mixed(i, j):
            return table[word(i, j)]-table[word(i)]-table[word(j)]+table[zero]
        i, j = next((i, j) for i, j in combinations(range(n), 2) if mixed(i, j))
        a = abs(mixed(i, j))
        candidate = tuple(1 if k == i else mixed(i, k)//a for k in range(n))
        matches = []
        for sign in [-1, 1]:
            w = tuple(sign*z for z in candidate)
            if all(a*g(hits(w, x)) == table[x] for x in words if sum(x) <= 2):
                assert all(a*g(hits(w, x)) == table[x] for x in words)
                matches.append(w)
        assert v in matches
        assert (len(matches) == 2) == (sum(bool(z) for z in v) == 3)
        ambiguous += int(len(matches) == 2)
        checks += 1
    return checks, ambiguous


if __name__ == "__main__":
    print("tight pattern counts", [recover_classes(n, a) for n, a in
                                    ((3, 2), (4, 2), (3, 3), (5, 2))])
    print("profiles and orientation ties", [profile(n) for n in (3, 4, 5, 6)])
