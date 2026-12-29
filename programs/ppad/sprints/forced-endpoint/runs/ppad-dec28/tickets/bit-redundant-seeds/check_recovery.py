"""Cut cover costs and the role of labels in the locality-two control."""
from itertools import combinations, product


def cut(h, z):
    value = 0
    for k, (i,j) in enumerate(combinations(range(h), 2)):
        value |= (((z >> i) ^ (z >> j)) & 1) << k
    return value


def costs(h):
    choices = {cut(h, z) for z in range(1 << h)}
    edges = h*(h-1)//2
    c = [0]
    for u in range(1, 1 << edges):
        c.append(1+min(c[u & ~v] for v in choices if u & v))
    assert all(x > 0 for x in c[1:])
    assert c[-1] == (h-1).bit_length()
    for x,y in product(range(len(c)), repeat=2):
        assert c[x] <= c[x | y] <= c[x]+c[y]
    return len(c), len(c)**2


def tables(h):
    edges = h*(h-1)//2
    top = 1 << (h + edges)
    covers = [sum(((j >> i) & 1) << j for j in range(h)) for i in range((h-1).bit_length())]
    for x in range(1 << edges):
        def succ(z):
            return top | (x & cut(h,z >> edges))
        def pred(z):
            return 0
        assert [(z,succ(z)) for z in range(2*top) if pred(succ(z)) == z and z != succ(z)] == [(0,top)]
        full = 0
        for z in covers:
            full |= succ(z << edges) ^ top
        assert full == x
    return 1 << edges


if __name__ == "__main__":
    data = [costs(h) for h in range(2,6)]
    print("sets, pairs, targets",sum(t[0] for t in data),
          sum(t[1] for t in data), sum(tables(h) for h in range(2,5)))
