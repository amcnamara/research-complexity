"""Exact two-mask tests, r=2. Here the pair probabilities are mask weights."""

from fractions import Fraction as Q

from tie import center, d, masks, star, target, words


def line(a, j, y):
    return (int(a > j)-int(a < j))*(y-j)


t = Q(1, 16)
knots = tuple(map(Q, (0, t, 1-t, 1)))
N, M = 8, 9
delta = Q(1, 8)
pure = [tuple(Q(i == j) for i in range(d)) for j in range(d)]
samples = [tuple((1-t)*int(i == j)+t*int(i == (j+1) % d) for i in range(d))
           for j in range(d)]
assert len(set(samples)) == d
losses = {x: [target(x, A) for A in masks] for x in words}


def target_row(y, x):
    return sum(a*b for a, b in zip(y, losses[x]))


def check(e):
    # The nonselected columns are paid by a point input with a factor
    # per pure row. These checks expand the selected vertex formulas.
    probe = (*pure, *samples, tuple(center))
    count = 0
    gaps = {(w, a): sum(abs(w-j)-line(a, j, w) for j in knots)
            for y in probe for w in y for a in knots}
    for (w, a), g in gaps.items():
        assert g >= abs(w-a) and (g == 0) == (w == a)
    raw = {y: [target_row(y, x) for x in words] for y in probe}
    # At this size, the all-on payload always has two hits.
    tight = (0, 1)+(1,)*6
    z = {star: -delta-e/2, tight: 1+delta+e/2}
    assert sum(z.values()) == 1 and sum(map(abs, z.values())) <= 2
    for i in range(8):
        assert sum(a*x[i] for x, a in z.items()) >= 0
    for j in range(d):
        for sign in (-1, 1):
            assert sum(a*(N+sign*losses[x][j]) for x, a in z.items()) >= 0
    for k in samples:
        designated = k.index(t)
        assert sum(a*(target_row(k, x)+delta+e) for x, a in z.items()) == e/2
        assert sum(a*(target_row(k, x)+delta) for x, a in z.items()) == -e/2
        for y in probe:
            at_pure = y in pure
            loss = delta + M*sum(gaps[w, a] for w, a in zip(y, k))
            assert loss >= delta and (loss == delta) == (y == k)
            terms, constants = [], []
            for j, (w, a) in enumerate(zip(y, k)):
                diff = w-a
                charge = e if at_pure and j == designated else 0
                rest = M*gaps[w, a]-N*abs(diff)
                assert rest >= charge
                terms.append((j, max(diff, 0), max(-diff, 0)))
                constants.append(rest-charge)
            for l, x in enumerate(words):
                slopes = sum(pos*(N+losses[x][j])+neg*(N-losses[x][j])
                             for j, pos, neg in terms)
                expected = raw[y][l]+loss
                paid = raw[k][l]+delta+e+slopes+sum(constants)
                assert paid == expected+(0 if at_pure else e)
                assert expected <= paid <= (1+e/delta)*expected
                repaired = raw[k][l]+delta+slopes+sum(constants)+e*at_pure
                assert repaired == expected
                count += 1
    print("epsilon", e, "active word checks", count, "signed loss", -e/2)


if __name__ == "__main__":
    check(Q(1, 32))
    check(Q(1, 1000000))
