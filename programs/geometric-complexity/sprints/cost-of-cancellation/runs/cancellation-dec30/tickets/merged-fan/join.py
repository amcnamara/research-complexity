"""Check two size-minimum signed graphs on the join of binary cubes."""

from collections import Counter
from itertools import product


def realize(signs, split):
    """Invert comparison coordinates with entries +1 and -1, then replay."""
    r = (len(signs)-1)//2
    if split:
        tail, q = signs[:r-1], signs[r-1:2*r-1]
        rest = sum(max(0, z) for z in tail)
        t = signs[-2]+rest-sum(max(0, z) for z in q)
        p = (signs[-1]+max(0, signs[-2]),) + tail
        penult = t+sum(max(0, z) for z in q)-rest
        last = p[0]-max(0, penult)
        replay = tail + q + (penult, last)
        value = rest+max(0, penult)+max(0, last)
    else:
        p, q = signs[:r], signs[r:-1]
        left = sum(max(0, z) for z in p)
        t = signs[-1]+left-sum(max(0, z) for z in q)
        last = t+sum(max(0, z) for z in q)-left
        replay = p + q + (last,)
        value = left+max(0, last)
    assert replay == signs
    left, right = sum(max(0, z) for z in p), t+sum(max(0, z) for z in q)
    assert value == max(left, right) and left != right
    active = p if left > right else q
    assert all(active)
    return int(right > left), tuple(int(z > 0) for z in active)


def graph(r, split):
    d, size = 2*r+1, 2**r
    labels = [realize(s, split) for s in product((-1, 1), repeat=d)]
    assert len(set(labels)) == 2*size
    nbrs = {x: set() for x in labels}
    internal = Counter()
    across = [set() for _ in range(d)]
    for idx, x in enumerate(labels):
        for j in range(d):
            other = idx ^ (1 << (d-1-j))
            if idx >= other:
                continue
            y = labels[other]
            if x == y:
                internal[x] += 1
                continue
            nbrs[x].add(y)
            nbrs[y].add(x)
            if x[0] != y[0]:
                a, b = sorted((x, y))
                direction = a[1] + tuple(-z for z in b[1]) + (-1,)
                across[j].add(direction)
            else:
                assert sum(i != j for i, j in zip(x[1], y[1], strict=True)) == 1
    assert all(len(adj) == size+r for adj in nbrs.values())
    assert len(set.union(*across)) == size**2
    assert all(len(edges) <= 2**j for j, edges in enumerate(across))
    assert len(across[-1]) == size**2//(1+int(split))
    assert len(across[-2]) == int(split)*size**2//2
    if not split:
        assert set(Counter(labels).values()) == {size}
        assert all(internal[x] == r*size//2 for x in nbrs)
    return len(labels), len(across[-1])


if __name__ == "__main__":
    print("r, refined cells per graph, merged degree, cross directions at last gate (two orders)")
    for r in range(1, 8):
        total, high = graph(r, False)
        other, low = graph(r, True)
        assert other == total
        print(r, total, 2**r+r, high, low)
