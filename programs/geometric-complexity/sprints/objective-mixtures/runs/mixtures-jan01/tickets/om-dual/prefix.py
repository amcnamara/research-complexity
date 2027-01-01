"""Exact checks of fixed-winner losses, order masks and a pure dictionary."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def bits(d):
    return product(range(2), repeat=d)


def g(j):
    return (j - 1) * (j - 2) // 2


def direct(s, t, j):
    return t * (1 - s) + (s - t) * j + comb(j, 2)


def orders(m):
    for left in permutations(range(m)):
        for right in permutations(range(m, 2 * m)):
            yield sum(zip(left, right), ())


def make_masks(r, m, order_array):
    # Left has the ordinary word bits, right has the complements.
    tip = 2 * m + len(order_array)
    for i in range(m):
        for j in range(m, 2 * m):
            flags = {2 * m + a for a, order in enumerate(order_array)
                     if order.index(i) > order.index(j)}
            mask = {i, j} | flags | set(range(tip, tip + r - 2 - len(flags)))
            assert len(mask) == r and max(mask) < 3 * r
            yield mask


def check_orders():
    arrays = entries = 0
    for r, m in [(3, 3), (4, 2), (5, 2)]:
        profiles = set()
        for oa in product(orders(m), repeat=r - 2):
            masks = list(make_masks(r, m, oa))
            tight = set()
            for a, order in enumerate(oa):
                for word in bits(2 * m):
                    active = {i for i, value in enumerate(word) if value != (i >= m)}
                    active.add(2 * m + a)
                    loss = sum(direct(0, 1, len(A & active)) for A in masks)
                    inversions = sum(word[u] < word[v] and (u < m) != (v < m)
                                     for u, v in combinations(order, 2))
                    assert loss == inversions
                    prefix = tuple(i for i in order if word[i]) == order[:sum(word)]
                    assert (loss == 0) == prefix
                    if prefix:
                        tight.add((a, word))
                    entries += 1
            assert len(tight) == len(oa) * (2 * m + 1)
            key = frozenset(tight)
            assert key not in profiles
            profiles.add(key)
            arrays += 1
    return arrays, entries


def check_pure():
    r, k = 2, 6
    entries = 0
    for s, t in bits(2):
        for j in range(k + 1):
            assert direct(s, t, j) == g(s + 1 - t + j) >= 0
        for A in combinations(range(k), r):
            a = tuple(int(i in A) for i in range(k))
            for q in bits(k):
                delta = [abs(x - y) for x, y in zip(a, q)]
                for v in bits(k):
                    pure = direct(s, t, sum(v[i] for i in A))
                    offset = k * sum(delta)
                    assert offset == k * r - k * sum((2*x - 1)*y for x, y in zip(a, q))
                    local = [direct(s, t, sum(x*y for x, y in zip(q, v)))]
                    local.extend(d + (s-t)*(x-y)*z
                                 for d, x, y, z in zip(delta, a, q, v))
                    local.extend(delta[i] + delta[j] +
                                 (a[i]*a[j] - q[i]*q[j])*v[i]*v[j]
                                 for i, j in combinations(range(k), 2))
                    assert min(local) >= 0 and sum(local) == pure + offset
                    entries += 1
    return entries


def check_witness():
    # A redundant component with a very different scale constrains the SAME step.
    r, m = 4, 2
    first = tuple(orders(m))[0]
    second = tuple(orders(m))[-1]
    masks = list(make_masks(r, m, (first, first)))
    columns = []
    for a in range(2):
        for t in range(5):
            word = set(first[:t]) ^ {2, 3}
            word.add(4+a)
            assert not sum(g(len(A & word)) for A in masks)
            columns.append(word)
    bad = (set(second[:1]) ^ {2, 3}) | {4}
    loss = Fraction(sum(g(len(A & bad)) for A in masks), len(masks))
    assert loss > 0
    functions = [lambda x, i=i: int(i in x) for i in range(6)]
    functions += [lambda x: 10**6 if x == bad else 1, lambda x: 0]
    mean = [Fraction(sum(f(x) for x in columns), len(columns)) for f in functions]
    values = [f(bad) for f in functions]
    step = min(u/v for u, v in zip(mean, values) if v)
    assert step > 0 and -step * loss < 0
    assert all((1+step)*u-step*v >= 0 for u, v in zip(mean, values))
    # Adding the bad column's indicator blocks this particular combination.
    assert all(x != bad for x in columns)
    return step, -step * loss


if __name__ == "__main__":
    print("Arrays and order-word entries", check_orders())
    print("Pure dictionary entries", check_pure())
    print("Common step and signed loss", *check_witness())
