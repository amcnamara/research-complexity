"""Small checks for the disjoint hull reduction and complex row norm identity."""
from functools import lru_cache
from itertools import combinations
from random import Random


@lru_cache(None)
def shapes(n):
    if n == 1:
        return (None,)
    return tuple((a, b) for i in range(1, n) for a in shapes(i) for b in shapes(n-i))


def pairings(xs):
    if not xs:
        yield ()
    else:
        for y in xs[1:]:
            for tail in pairings(tuple(z for z in xs[1:] if z != y)):
                yield ((xs[0], y),) + tail


def skeleton(shape):
    paths = []
    def descend(node, path):
        if node is None:
            paths.append(path)
        else:
            for i, child in enumerate(node):
                descend(child, path + str(i))
    descend(shape, "")
    return paths


def hull(leaves):
    root = min(leaves)
    while not all(x.startswith(root) for x in leaves):
        root = root[:-1]
    return {x[:j] for x in leaves for j in range(len(root), len(x)+1)}


def check(groups):
    hs = [hull(g) for g in groups]
    all_nodes = set.union(*hs)
    s = len(hs)
    load = max(sum(x in h for h in hs) for x in all_nodes)
    split = max(sum(0 < sum(x.startswith(edge) for x in g) < len(g)
                    for g in groups) for edge in all_nodes)
    assert 3*split >= 2*load
    if load**2 >= s:
        return 1
    left = hs.copy()
    chosen = []
    while left:
        h = max(left, key=lambda a: min(map(len, a)))
        root = min(h, key=len)
        assert all(not (h & g) or root in g for g in left)
        chosen.append(h)
        left = [g for g in left if not (h & g)]
    assert len(chosen)*load >= s
    assert all(a.isdisjoint(b) for a,b in combinations(chosen, 2))
    backbone = hull(set.union(*chosen))
    edges = [(x[:-1], x) for x in backbone if x[:-1] in backbone and x]
    degrees = [sum((a in h) != (b in h) for a,b in edges) for h in chosen]
    assert sum(degrees) <= 2*len(chosen)-2
    assert 3*sum(d <= 2 for d in degrees) >= len(chosen)
    return 0


def larger_hulls():
    # Force the packing branch with both overlap and high-degree connectors.
    # Each of six arms contains two crossing groups. One further
    # group joins the six exposed tips, hence has six outgoing directions.
    for shape in shapes(6):
        arms = skeleton(shape)
        groups = [tuple(a+"0" for a in arms)]
        for a in arms:
            groups.extend([(a+"100", a+"110"), (a+"101", a+"111")])
        assert check(groups) == 0
        # Now replace each crossing pair of groups with disjoint
        # group triples inside each arm and repeat with all loads equal to one.
        groups = [tuple(a+"0" for a in arms)]
        groups.extend((a+"10", a+"110", a+"111") for a in arms)
        assert check(groups) == 0
    return 2*len(shapes(6))


def marginal():
    # Compare a direct exterior sum with the 2 by 2 Gram form and its square root.
    rng = Random(238)
    def z():
        return complex(rng.randint(-4,4),rng.randint(-4,4))
    for _ in range(1000):
        x,y = z(),z()
        u,v = [1,0]+[z() for _ in range(5)], [0,1]+[z() for _ in range(5)]
        a,b = (sum(abs(t)**2 for t in row) for row in (u,v))
        c = sum(p*q.conjugate() for p,q in zip(u,v))
        d = (a*b-abs(c)**2)**0.5
        actual = sum(abs(x*p+y*q)**2 for p,q in zip(u,v))
        reduced = (abs(x*(a+d)+y*c.conjugate())**2 + abs(x*c+y*(b+d))**2)/(a+b+2*d)
        assert abs(actual-reduced) < 1e-8


if __name__ == "__main__":
    total = crossing = 0
    for n in (4,6,8):
        for shape in shapes(n):
            leaves = skeleton(shape)
            assert 2**max(map(len,leaves)) >= n
            for groups in pairings(tuple(leaves)):
                crossing += check(groups)
                total += 1
    print(larger_hulls(), "larger packing controls")
    marginal()
    print(total, "tree/pairings,", crossing, "crossing,", total-crossing, "packing, 1000 marginals")
