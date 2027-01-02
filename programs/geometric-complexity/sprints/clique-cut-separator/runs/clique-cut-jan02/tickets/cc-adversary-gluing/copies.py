"""Exact small checks for copies.md. No optimization is used."""
from fractions import Fraction as F
from itertools import combinations, product


def labels(word, q):
    return tuple(sum(bit * pow(j, i, q) for i, bit in enumerate(word)) % q
                 for j in range(q))


def separating():
    n, q = 5, 11
    rows = list(product(range(2), repeat=n))
    code = {x: labels(x, q) for x in rows}
    count = 0
    for x in rows:
        for y, z in combinations((u for u in rows if u != x), 2):
            assert any(u not in (v, w) for u, v, w in zip(code[x], code[y], code[z]))
            count += 1
    print("Single rows isolated against pairs", count)


def add(terms):
    return tuple(sum(c*u for (c, _), u in zip(terms, col))
                 for col in zip(*(x for _, x in terms)))


def decode(word):
    return tuple(sum(c*u for c, u in zip((1, 2, -1, -2), word[j:j+4]))
                 for j in range(0, len(word), 4))


def physical():
    # r=3 on nine labels. Use the first two bits in each unsigned field.
    edges = list(combinations(range(9), 2))
    active = [i for i, (a, b) in enumerate(edges) if b < 3]
    def name(change=None, bad=False):
        data = []
        for i in range(len(edges)):
            if i not in active:
                data.extend([0]*4)
            else:
                data.extend([0, 1, 1, 0] if i == change else [1, 0, 0, 0])
                data[-1] = int(bad and i == active[0])
        return tuple(data)

    x, y = name(), name(bad=True)
    u, v = (name(i) for i in active[:2])
    assert decode(u) == decode(x) == decode(v) == tuple(int(i in active) for i in range(len(edges)))
    assert decode(y)[active[0]] == -1
    z1, z2 = (add([(F(1, 2), y), (F(1, 2), name(i, True))]) for i in active[:2])
    assert decode(z1) == decode(z2) == decode(y)
    assert all((s-b)*(t-b) == 0 for s, t, b in zip(z1, z2, y))
    terms = [(2, z1), (-1, z2), (-1, u), (F(1, 2), v), (F(1, 2), x)]
    assert sum(c for c, _ in terms) == 1 and add(terms) == y
    # The x and v rows have the wrong sign for the first copy at digit M1.
    i = 4*active[0]+3
    assert u[i] == x[i] == v[i] != y[i] and z2[i] == y[i]
    code = {word: labels(word, 293) for word in [x, u, v]}
    j = next(j for j in range(293) if code[x][j] != code[u][j])
    # Even setting the first copy's nonnegative tag to zero cannot offset this.
    residue = sum(c for c, row in terms[2:] if code[row][j] == code[x][j])
    assert residue > 0
    # Opposite signs on the same support. Both points may use the same segment
    # in the lift of the full cube. All their observations extrapolate as well.
    middle = add([(F(1, 2), y), (F(1, 2), z1)])
    assert add([(2, middle), (-1, z1)]) == y
    print("Disjoint raw assembly, forced positive tag and overlap", residue)


if __name__ == "__main__":
    separating()
    physical()
