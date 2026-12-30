"""Finite incidence check at b=3 for product.md.
The test scores are in units of 1/1024. Coordinates of side vertices
are in units of 1/2. The exposed core omits both sets of singles.
"""
from itertools import combinations, permutations, product

I = range(3)
E = tuple(combinations(I, 2))
SUB = [frozenset(i for i in I if mask & 1 << i) for mask in range(8)]


def matches():
    for k in range(4):
        for rows in combinations(I, k):
            for cols in permutations(I, k):
                yield dict(zip(rows, cols))


def winning(a):
    for i in I:
        match = {a[i]} if i in a else set()
        for x, z in product(SUB, repeat=2):
            if (not z and x <= match) or (len(z) == 3 and match <= x) or x == match:
                yield i, x, z


def side(x):
    return tuple(2*int(i in x) for i in I) + tuple(2*int(i in x and j in x) for i, j in E)


def valid(v):
    return all(max(0, v[i]+v[j]-2) <= a <= min(v[i], v[j])
               for (i, j), a in zip(E, v[3:]))


def core(i, x, z):
    return (i, frozenset((i, a) for a in x), frozenset((i, j) for j in z),
            frozenset(product(x, z)))


def main():
    sides = set(map(side, SUB))
    sides.update((1, 1, 1)+t for t in product((0, 1), repeat=3) if sum(t) % 2 == 0)
    assert len(sides) == 12 and all(map(valid, sides))
    all_rows = list(matches())
    winners = [{core(*p) for p in winning(b)} for b in all_rows]
    words = projected = crossed = expanded = 0
    for a in all_rows:
        vertices = {core(*p) for p in winning(a)}
        projected += len(vertices)
        for i, x, z in winning(a):
            words += 1
            v = core(i, x, z)
            assert v in vertices and side(x) in sides and side(z) in sides
            # All independent origins satisfy each separate pair implication.
            assert all(valid(l) and valid(r) for l, r in product(sides, repeat=2))
            expanded += len(sides)**2
            for k, b in enumerate(all_rows):
                _, d, g, h = v
                weights = {(r, j): 1024+(r+j+k) % 2 for r, j in product(I, repeat=2)}
                price = sum(weights[e] for e in h)
                price -= sum(weights[r, j] for t, r in d if b.get(t) != r for j in I)
                price -= sum(weights[b[t], j] for t, j in g if t in b)
                expected = -sum(weights[r, j] for r in x if r != b.get(i) for j in I if j not in z)
                if i in b and b[i] not in x:
                    expected -= sum(weights[b[i], j] for j in z)
                assert price == expected <= 0
                assert (price == 0) == (v in winners[k])
                crossed += 1
        for i, j in product(I, repeat=2):
            x = {a[i]} if i in a else set()
            before, after = core(i, x, set()), core(i, x, {j})
            assert before in vertices and after in vertices
            change = after[2]-before[2]
            assert tuple(sum(int((r, k) in change) for r in I) for k in I) == tuple(
                int(k == j) for k in I)
    assert words == projected
    print("rows, retained, all incident, across rows", len(all_rows), words, expanded, crossed)


if __name__ == "__main__":
    main()
