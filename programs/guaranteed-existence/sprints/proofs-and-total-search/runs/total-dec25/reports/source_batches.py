"""Replay the whole-part composition in the fifth audit on all small orientations."""
from itertools import product
from math import log2
from multipartite import add, cube, cyclic, deficit, part, sources, times, verify, vertices, winner


def identity(graph):
    return add(deficit(graph), winner(graph))


def compose(H, U, old):
    """Adjoin a whole family U to H. Keep the class containing the certified source."""
    pieces = []
    new = vertices(U)
    children = {A: identity((A,) + U) for A in H}
    for w, c in old.items():
        if cyclic(H, w):
            pieces.append({w: c})
            continue
        r = sources(H, w)[0]
        A = part(H, r)
        outside = tuple(z for z in vertices(H) if z not in A)
        pieces.append(times({w: c}, cube(*((r, x) for x in new))))
        for h, i in enumerate(new):
            guard = times({w: c}, cube((i, r), *((r, x) for x in new[:h])))
            for mask, weight in children[A].items():
                base = times(guard, {mask: weight})
                if not base:
                    continue
                if cyclic((A,) + U, mask):
                    pieces.append(base)
                    continue
                v = sources((A,) + U, mask)[0]
                pieces.append(times(base, cube(*((v, z) for z in outside))))
                for l, z in enumerate(outside):
                    fail = times(base, cube((z, v), *((v, x) for x in outside[:l])))
                    if v in A:
                        pieces.extend(times(fail, cube(e)) for e in ((i, z), (z, i)))
                    else:
                        pieces.append(fail)
    terms = add(*pieces)
    mass = lambda p: sum(map(abs, p.values()))
    factor = 1 + len(new) * (1 + 2 * len(vertices(H))) * max(map(mass, children.values()))
    assert mass(terms) <= factor * mass(old)
    return terms


def layers(t):
    groups = [(2, 2)]
    r = 2
    while r < t:
        groups.append((r + 1, min(r*r, t)))
        r *= r
    return groups


def charges(a):
    # a has a dummy rank zero. The charge for each layer uses the previous layer.
    blocks = layers(len(a)-1)
    for (lo, r), (start, end) in zip(blocks, blocks[1:]):
        assert start == r+1 and end <= r*r
        assert a[start] * log2(r) <= 4 * sum(a[i]/i for i in range(lo, r+1))


def main():
    count = 0
    for sizes, split in (((2, 1, 1, 1), 2), ((2, 1, 2, 1), 2), ((1, 2, 1, 1, 1), 2),
                         ((2, 2, 1, 1, 1), 3), ((2, 1, 1, 2, 1), 2)):
        it = iter(range(sum(sizes)))
        G = tuple(tuple(next(it) for _ in range(k)) for k in sizes)
        H, U = G[:split], G[split:]
        result = verify(G, compose(H, U, identity(H)), False)
        print(sizes, split, result)
        count += result[0]
    print("orientations", count)
    # Dropping the second member of the old source class loses the only global source.
    H, U = ((0, 1), (2,)), ((3,), (4,))
    order = (1, 3, 0, 2, 4)
    w = {(i, j) for i, j in product(order, repeat=2)
         if order.index(i) < order.index(j) and part(H+U, i) != part(H+U, j)}
    assert sources(H, w) == [0, 1] and sources(H+U, w) == [1]
    assert sources(((0,),)+U, w) == [3] and not cyclic(H+U, w)
    for t in (2, 3, 4, 5, 16, 17, 255, 256, 257, 65537):
        for f in (lambda i: 19, lambda i: max(1, 20000//i), lambda i: 800 if i < 4 else 1):
            charges([0] + [f(i) for i in range(1, t+1)])


if __name__ == "__main__":
    main()
