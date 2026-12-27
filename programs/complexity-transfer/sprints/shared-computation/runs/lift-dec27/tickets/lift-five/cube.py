"""Local checks for partitions into eight width-three cylinders.
These are tests of the port geometry. No hard or minimal formula is assumed.
"""
from collections import Counter
from itertools import combinations, product

Q = tuple(range(16))
B = (0,1)
O = frozenset(range(4))


def edges(remaining):
    """Perfect matchings of the four-dimensional cube, as sets of edges."""
    if not remaining:
        yield ()
        return
    u = min(remaining)
    for i in O:
        v = u ^ (1 << i)
        if v in remaining:
            for tail in edges(remaining-{u,v}):
                yield ((i,u & v),)+tail


def classify(m):
    used = Counter(i for i,t in m)
    assert all(x % 2 == 0 for x in used.values())
    if len(used) < 4:
        return "root"
    assert set(used.values()) == {2}
    d = 0
    for i in O:
        x,y = [t for j,t in m if i==j]
        dist = (x^y).bit_count()
        assert dist in (1,3)
        d += dist == 3
    assert d in (1,4)
    return "cycle" if d == 1 else "tetrahedron"


def local4():
    partitions = list(edges(frozenset(Q)))
    print("four-cube partitions",len(partitions),dict(Counter(map(classify,partitions))))
    assert len(partitions) == 272
    pool = [frozenset(m) for m in partitions]
    roots = [m for m in pool if classify(m)=="root"]
    outcomes = Counter()
    examples = {}
    for t in product(*[[u for u in Q if not (u>>i)&1] for i in O]):
        zeros = frozenset(enumerate(t))
        best = max(len(m & zeros) for m in pool)
        tree = max(len(m & zeros) for m in roots)
        split = any(((t[i]^t[j]) & (15 ^ (1<<i) ^ (1<<j))).bit_count()==1
                    for i,j in combinations(O,2))
        assert split or best <= 2
        both = all(len({(t[j]>>i)&1 for j in O if j!=i})==2 for i in O)
        if both:
            assert split == (best>=3)
        outcomes[tree,best] += 1
        if tree < best:
            examples.setdefault((tree,best),t)
    print("all 4096 choices of one zero per scope: (root, all)",sorted(outcomes.items()))
    print("non-root improvements on these four scopes",examples)


def cycle():
    # Three original opposite edges XY, YZ, ZX, each with an extra
    # coordinate, and two complementary center tuples on XYZ.
    scopes = [(0,1,3),(1,2,4),(2,0,5),(0,1,2)]
    for row in product(B,repeat=6):
        hits = [row[i]==0 and row[j]==1 for i,j,_ in scopes[:3]]
        hits.append(len(set(row[:3]))==1)
        assert sum(hits)==1
    # No orientation of the center can avoid all three signed splits.
    for t in product(B,repeat=3):
        assert any(t[i]==t[j] for i,j,_ in scopes[:3])
    print("cycle partition checked on 64 rows, 8 center orientations")


def partial():
    # Eight clauses forming a tetrahedral partition. Degree six here,
    # so this control checks the score implication independently of degree.
    m = next(m for m in edges(frozenset(Q)) if classify(m)=="tetrahedron")
    counts = Counter()
    for b in product(list(product(B,repeat=2)),repeat=4):
        const = sum(x[0]==x[1] for x in b)
        zeros = {}
        for j,(i,word) in enumerate(m):
            zeros[j] = [a for a in Q if not (a>>i)&1 and
                        all(b[k][(a>>k)&1]==(word>>k)&1 for k in O-{i})]
        best = max(sum(max(sum(max(sum(((t>>x)&1)==e and ((t>>y)&1)==f
                                        for t in zeros[j])
                                  for j,(i,_) in enumerate(m) if i!=x and i!=y)
                              for f in B)
                          for y in O-{x})
                       for e in B) for x in O)
        assert not const or best>=3
        counts[const,best]+=1
    print("tetrahedron partial tables (number constant, score)",sorted(counts.items()))


if __name__ == "__main__":
    local4()
    cycle()
    partial()
