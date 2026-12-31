"""A finite replay of edge cancellation, rank and the projected overlap."""
from itertools import product
from fractions import Fraction

U = 8
D = U**2
# A path and two left-to-right matchings. One chord per output.
PATH = [(i, i+1) for i in range(U-1)]
CHORDS = [(i, 4+(i+h) % 4) for h in range(2) for i in range(4)]
EDGES = PATH + CHORDS


def mask(v, c):
    s = 2*v+c
    return [32*(s+1) + int(i == U+s) for i in range(D)]


def reading(e, c, d):
    v, w = EDGES[e]
    x, y = mask(v, c), mask(w, d)
    z = [a-b for a, b in zip(x, y)]
    if e >= len(PATH):
        # Integer-scaled tail (9I - J) times this chord's basis vector.
        for j in range(U):
            z[j] += 9*(j == e-len(PATH))-1
    return tuple(z)


def weights(r, j):
    # Decode 9 times the target, compensating each chord on its path.
    b = [r*(1+(i == j)) for i in range(U)]
    return [-sum(x for x, (v, w) in zip(b, CHORDS) if v <= k < w)
            for k in range(U-1)] + b


def forced_tags():
    # In the marker coordinates of one special column test four vertices,
    # four chord anchors and four carry anchors all equal to one.
    # Each endpoint of each edge may choose any of three colors.
    path = [(0, 1), (1, 2), (2, 3)]
    chords = [(0, 2), (1, 3), (1, 2), (0, 3)]
    weights = [-2, -4, -2] + [1]*4
    endpoints = [[] for _ in range(4)]
    for (a, b), w in zip(path+chords, weights):
        endpoints[a].append(w)
        endpoints[b].append(-w)
    for inc in endpoints:
        allowed = []
        for colors in product(range(3), repeat=len(inc)):
            if all(sum(w for w, c in zip(inc, colors) if c == x) == 0 for x in range(3)):
                allowed.append(colors)
        assert allowed == [(x,)*len(inc) for x in range(3)]
    hits = {}
    for y, *fresh in product(range(3), repeat=5):
        labels = []
        for a in fresh:
            ans = [(c, b) for c in range(3) for b in (-1, 0, 1) if c + 3*b == a+y]
            assert len(ans) == 1 and ans[0][0] == (a+y) % 3
            labels.append(ans[0][0])
        key = tuple(labels)
        hits[key] = hits.get(key, 0) + 1
    assert len(hits) == 81 and set(hits.values()) == {3}
    print("243 tag inputs, 81 forced colorings, three hits each")


def main():
    forced_tags()
    store = {(e, c, d): reading(e, c, d)
             for e in range(len(EDGES)) for c, d in product(range(2), repeat=2)}
    assert all(all(row) for row in store.values())
    # The remaining rows can use their own coordinates.
    assert len(store)+D-U == 116 <= U**3
    addresses = set()
    for r in range(1, 257):
        color = [(r >> i) & 1 for i in range(U)]
        keys = [(e, color[v], color[w]) for e, (v, w) in enumerate(EDGES)]
        addresses.add(tuple(keys))
        rows = [store[key] for key in keys]
        for j in range(U):
            b = weights(r, j)
            assert all(b)
            assert [sum(x*y for x, y in zip(b, col)) for col in zip(*rows)] == [
                9*r*(k == j) for k in range(D)]
        # Subtracting the last coordinate leaves a unit pivot for each
        # vertex and the untouched 9I-J on the chord tails. This certifies
        # independence since the path incidence columns are independent.
        for e, (v, w) in enumerate(EDGES):
            proj = [x-rows[e][-1] for x in rows[e]]
            for i in range(2*U):
                assert proj[U+i] == (i == 2*v+color[v]) - (i == 2*w+color[w])
            h = e-len(PATH)
            assert proj[:U] == [0 if h < 0 else 9*(i == h)-1 for i in range(U)]
    assert len(addresses) == 256
    # In the projected coordinates of the active vertex differences
    # every unit direction has norm-one after division by sqrt(2).
    overlap = sum(Fraction(((a == c)-(a == d)-(b == c)+(b == d))**2, 4)
                  for i, (a, b) in enumerate(EDGES)
                  for j, (c, d) in enumerate(EDGES) if i != j)
    assert overlap >= Fraction(len(EDGES)**2, U-1)-len(EDGES)
    print(f"{len(addresses)} lists, {U*len(addresses)} decoders, "
          f"{len(EDGES)} independent edge readings, ordered overlap {overlap}")


if __name__ == "__main__":
    main()
