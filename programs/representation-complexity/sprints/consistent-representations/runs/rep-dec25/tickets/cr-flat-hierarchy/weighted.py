"""Integer replay of the non-event obstruction in weighted.md."""
from collections import Counter
from itertools import product

G = range(16)
nonzero = range(1, 16)


def sign(a, x):
    return 1 - 2 * ((a & x).bit_count() % 2)


def sigma(a):
    return -1 if a in (1, 2) else 1


def check():
    g = [sum(sigma(a)*sign(a, x) for a in nonzero) for x in G]
    mass = [13 + d for d in g]
    w = [x + 5 for x in g]
    assert sum(mass) == 208 and min(mass) > 0
    sides = [tuple(x for x in G if sign(a, x) == z) for a, z in product(nonzero, (1, -1))]
    assert max(sum(w[x] for x in h) for h in sides) == 8*6
    assert sum(a*b for a, b in zip(mass, w, strict=True)) - 208*6 == 2*16
    positive = {(i, i ^ 4) for i in G if i < (i ^ 4) and w[i]+w[i ^ 4] > 12}
    assert positive == {(0, 4), (3, 7), (11, 15)}
    repaired = mass.copy()
    repaired[0] -= 2
    repaired[4] += 2
    for law, value in [(mass, 240), (repaired, 208)]:
        assert sum(abs(sum(sign(a, x)*law[x] for x in G)) for a in nonzero) == value
    for d in nonzero:
        assert sum(abs(sum(sign(a, x)*mass[x] for x in G))
                   for a in nonzero if sign(a, d) == 1) <= 208
    for a, z in product(nonzero, (1, -1)):
        h = [x for x in G if sign(a, x) == z]
        assert sum(abs(sum(sign(b, x)*mass[x] for x in h))
                   for b in nonzero if b < (b ^ a)) <= sum(mass[x] for x in h)
    masks = [sum(1 << x for x in h) for h in sides]
    slack = Counter()
    for c in range(1 << 16):
        u = sum(mass[i] for i in G if c & (1 << i))
        best = 26 * max((c & h).bit_count() for h in masks)
        slack[best-u] += 1
    assert min(slack) == 0 and slack[0] == 2
    print("events:", slack.total(), "nontrivial minimum slack in units of 1/208:", min(set(slack)-{0}))
    print("slices:", len(sides), "single-direction quotients:", len(nonzero))


if __name__ == "__main__":
    check()
