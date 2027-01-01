"""Support shifts for a direct r=2 box with a moving segment endpoint."""
from itertools import combinations, product
from fractions import Fraction as F


def pairing(u, v):
    return sum(x*y for x, y in zip(u, v, strict=True))


def ind(u):
    return tuple(int(x > 0) for x in u)


def sub(x, y, t):
    diff = tuple(a-t*b for a, b in zip(x, y, strict=True))
    assert all(a >= 0 for a in diff)
    return diff


def products(u, v, a, b, t):
    split = pairing(sub(u, a, t), v) + t*pairing(a, sub(v, b, t))
    assert split == pairing(u, v)-t*t*pairing(a, b) >= 0
    return split


def main():
    # All nonzero tests are actual mixtures, with exact normalization.
    raw = [tuple(int(i == j) for i in range(15)) for j in range(15)]
    raw += [tuple(a+b for a, b in zip(u, v)) for u, v in combinations(raw, 2)]
    raw += [(1,)*15, (10**35+1, 10**35)+(1,)*13, (1, 2, 10**35)+(0,)*12]
    rows = []
    for w in raw:
        diff = w[0]-w[1]
        rows.append(tuple(F(x, sum(w)) for x in w+(max(-diff, 0), max(diff, 0))))
    cols = []
    for tail in (0, 1):
        u = (1, 1)+(tail,)*13
        for side in (0, 1):
            # z = -u + side*(e1-e2), p_z = -u/4 + (e1-e2)/2
            f = u + (side, 1-side)
            g = tuple(F(x, 4) for x in u) + (F(1, 2), F(1, 2))
            cols.append((f, g))
    eps = F(1, 4)
    time = F(1, 10**36)
    count = increased = ties = 0
    for c, (f, g) in product(rows, cols):
        T, J = pairing(c, f), pairing(c, g)
        i, b, a = ind(c), ind(f), ind(g)
        D, E = pairing(i, b), pairing(i, a)
        assert (D == 0) == (E == 0) == (J == 0) == (T == 0)
        assert J <= T and D <= E <= D+1
        # When both hinge slots are present charge a new nonzero
        # to one of the first two pair slots.
        assert i[-1] <= i[0] and i[-2] <= i[1]
        assert D-eps*E >= 0 and T-eps*J >= 0
        first = products(c, f, i, b, time)
        second = products(i, a, c, g, time)
        assert T-eps*time**4*J == first+time**2*(D-eps*E)+time**2*eps*second
        first = products(i, b, c, f, time)
        second = products(c, g, i, a, time)
        assert D-eps*time**4*E == first+time**2*(T-eps*J)+time**2*eps*second
        count += 1
        ties += T == 0
        increased += E > D
    print(count, "entries both ways,", ties, "ties,", increased, "increased support")


if __name__ == "__main__":
    main()
