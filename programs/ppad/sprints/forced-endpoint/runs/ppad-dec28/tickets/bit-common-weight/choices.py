"""Finite two-block check of the comparison in choice.md."""

from itertools import product

from audit import powers, rank4, times


def word(symbol, extra=None):
    # Two symbols with one bit each, two with two bits each.
    bits = tuple(int(symbol == j) for j in (0, 1, 2, 2, 3, 3))
    return bits if extra is None else bits + (extra,)*3


def answers(x, y):
    u, v = (sum(i*(1-j) for i, j in zip(a, b)) for a, b in zip(x, y))
    return (u+v) % 3, (u-v) % 3


labels = tuple(product(range(4), range(4), range(2)))
words = [(word(i, bit), word(j)) for i, j, bit in labels]
freq = tuple(product(range(3), repeat=2))
q = [[answers(x, y) for y in words] for x in words]
assert len(set(words)) == len(labels)
assert {a for row in q for a in row} == set(freq)
h = [[int(x[:2] == y[:2]) for y in labels] for x in labels]
r = [[int(x[-1] == y[-1]) for y in labels] for x in labels]
g = [[int(all((a-b) % 2 == 0 for a, b in zip(x[:2], y[:2])))
      for y in labels] for x in labels]
assert rank4(h) == 16 and rank4(r) == 2
for i, j in product(range(len(labels)), repeat=2):
    assert h[i][j] == (q[i][j] == (0, 0))
    if h[i][j]:
        assert r[i][j] == (i == j)


def weighted(a, b):
    return [[times[w][powers[(a*u+b*v) % 3]] for w, (u, v) in zip(grow, qrow)]
            for grow, qrow in zip(g, q)]


ranks = {(a, b): rank4(weighted(a, b)) for a, b in freq}
assert set(ranks.values()) == {4}
# The free mixing [[1,1],[1,-1]] is its own inverse up to a factor 2.
for a, b in freq:
    rectangle = [ranks[2*(x+y) % 3, 2*(x-y) % 3]
                 for x in (a, a+1) for y in (b, b+1)]
    assert sum(rectangle) == 16
assert sum(ranks.values()) == 36
triples = [
    ((a,)*3 + (b,)*3 + (c,)*3, (d,)*3 + (e,)*3)
    for a, b, c, d, e in product(range(2), repeat=5)]
assert len(set(triples)) == 32
assert all(answers(x, y) == (0, 0) for x, y in product(triples, repeat=2))
print("Two blocks, all 9 replies. (K,h,d,L) on X = (32,16,2,36), on Y = (32,1,32,9).")
