"""Exhaust the three-coordinate one-wildcard color lemma and its six cycles."""
from itertools import permutations, product

S = 2
colors = range(3)
cols = list(product(colors, repeat=3))
rows = [x for x in cols if x.count(S) == 1]
neigh = {b: tuple(i for i, x in enumerate(rows) if all(
    (s != S or t != S) and (s == S or t == S or s == t)
    for s, t in zip(x, b))) for b in cols}
tests = sorted(neigh.values(), key=len, reverse=True)
dictators = {tuple(perm[x[i]] for x in rows): i
             for perm in permutations(colors) for i in range(3)}


def erase(z, i):
    return tuple(S if j == i else t for j, t in enumerate(z))


def cycle_check(P, target):
    Q = {b: set(colors)-{P[row] for row in neigh[b]} for b in cols}
    count = 0
    for i, j in permutations(range(3), 2):
        for z in product(range(2), repeat=3):
            other = tuple(t ^ (k == i) for k, t in enumerate(z))
            single = tuple(t if k == j else S for k, t in enumerate(z))
            a, b, c = [P[rows.index(x)] for x in
                       (erase(z, i), erase(z, j), erase(other, j))]
            for u, v, w in product(Q[z], Q[other], Q[single]):
                parity = ((a > u) ^ (a > v) ^ (b > u) ^
                          (b > w) ^ (c > w) ^ (c > v))
                assert parity == (target == i)
                if parity:
                    assert u != v and a == w
                count += 1
    return count


def check():
    two = three = cycles = 0
    for P in product(colors, repeat=len(rows)):
        if len(set(P)) <= 2:
            two += 1
            continue
        if any(len({P[i] for i in side}) == 3 for side in tests):
            continue
        assert P in dictators
        three += 1
        cycles += cycle_check(P, dictators[P])
    assert three == len(dictators)
    print("rows columns row-colorings at-most-two all-three cycles",
          len(rows), len(cols), 3**len(rows), two, three, cycles)


if __name__ == "__main__":
    check()
