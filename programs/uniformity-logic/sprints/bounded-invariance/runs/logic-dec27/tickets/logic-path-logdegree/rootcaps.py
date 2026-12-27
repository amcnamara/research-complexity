"""Ordinary-syntax variant for a fixed integer root of the vote threshold."""
from math import comb
from compiler import Gate, Layout, Terms, stationary
from witness import build, relabel


def allocation(r, ceiling):
    assert r >= 1
    c = 2 if ceiling else 3
    # Subtract the three existing fixed neighbors and one selector set.
    return [comb(r, j)*c**(r-j) + (int(ceiling)-3 if j == 0 else -1 if j == 1 else 0)
            for j in range(r+1)]


def minimum(m, r, ceiling):
    return (m+2)**r+1 if ceiling else (m+3)**r


class RootLayout(Layout):
    def __init__(self, tiles, power, r, ceiling):
        super().__init__(tiles, power)
        self.r, self.ceiling = r, ceiling
        counts = allocation(r, ceiling)
        self.constants = [("constant", i) for i in range(counts[0])]
        self.roles.extend(self.constants)
        self.trees = []
        for j, copies in enumerate(counts[1:], 1):
            for i in range(copies):
                levels = [("count", j, i, z) for z in range(j+1)]
                pad = [("reserve", j, i), ("extra", j, i)]
                self.trees.append((levels, pad))
                self.roles.extend(levels+pad)
        self.degree = max(self.h, r)
        self.p = len(self.roles)+self.degree+3
        self.lengths = range(self.p+2, self.p+7)
        self.longest = self.p+6

    def bound(self, m):
        return 2+sum(self.lengths)+m+self.p*len(self.roles)*m**(self.degree+2)

    def onset(self):
        m = 3*(self.degree+2)
        while (self.bound(m)-1).bit_length() > minimum(m, self.r, self.ceiling)-1:
            m += 1
        return m


class RootGate(Gate):
    def __init__(self, tiles, power, r, ceiling):
        self.layout = a = RootLayout(tiles, power, r, ceiling)
        self.m = t = Terms()
        self.frame = self.read_frame()
        bonus, guards = [self.bonus], [self.frame]
        for key in a.constants:
            guards.append(t.one(self.role[key]))
            bonus.append(self.role[key])
        for levels, pad in a.trees:
            v = [self.role[key] for key in levels]
            guards += [t.one(v[0]), t.sub(v[0], t.near(self.role[pad[1]]))]
            for parent, child in zip(v, v[1:]):
                guards += [t.sub(parent, t.near(self.role[pad[0]])),
                           t.sub(child, t.near(parent))]
            bonus.append(v[-1])
        # All voters, even the fixed ones, must enforce these upper bounds.
        self.frame = t.meet(*guards)
        self.bonus = t.join(*bonus)
        self.shape, self.letter, self.tiles = self.validate()
        self.root = t.meet(self.frame, t.start, t.join(self.bonus,
                           t.meet(self.I, self.shape, self.letter, self.tiles)))


def trees(node, link, a, m):
    for key in a.constants:
        node(key, key)
    for levels, pad in a.trees:
        root = node(role=levels[0])
        link(root, node(role=pad[1]))
        parents = [root]
        for level in levels[1:]:
            new = []
            for parent in parents:
                link(parent, node(role=pad[0]))
                for _ in range(m):
                    v = node(role=level)
                    new.append(v)
                    link(parent, v)
            parents = new


def arithmetic():
    rows = 0
    for r in range(1, 17):
        for up in (False, True):
            counts = allocation(r, up)
            assert min(counts) >= 0
            for m in range(2, 129):
                points = m+3+sum(c*m**j for j, c in enumerate(counts))
                assert points == minimum(m, r, up)
                def fits(k, degree):
                    if up:
                        return (degree-1)**r < k <= degree**r
                    return degree**r <= k < (degree+1)**r
                assert fits(points, m+3) and fits(points-1, m+2)
                assert fits(minimum(m+1, r, up)-1, m+3)
                assert fits(minimum(m+1, r, up), m+4)
                # A lost selector at the old degree cannot be repaired by
                # lowering k. Then even the old gate would violate the cap.
                assert minimum(m-1, r, up) <= points-1 < minimum(m, r, up)
                rows += 1
    print("binomial budgets", rows)


def cases():
    for up in (False, True):
        p = RootGate(stationary(), 1, 2, up)
        m = 4
        a = p.layout
        k = minimum(m, 2, up)
        g, names, roles = build(a, m, additional=trees)
        assert len(g) <= 2**(k-1) and max(map(len, g)) == 7
        assert sum(len(roles[levels[-1]]) for levels, _ in a.trees)+len(a.constants)+7 == k
        edges, labels = relabel(g, len(g)+3, 13)
        starts = [names["arm", 0, a.p-1], names["arm", 0, a.p+1], names["fixed"]]
        starts += [names["I", i] for i in range(m)]
        starts += [names[c] for c in a.constants]
        starts += [i for levels, _ in a.trees for i in roles[levels[-1]]]
        assert len(set(starts)) == k
        samples = starts+[names["center"], names[()], len(g)]
        for u in samples:
            vals = p.m.read(edges, labels[u])
            assert bool(vals[p.root]) == (u in starts)
        levels, _ = a.trees[-1]
        leaf = roles[levels[-1]][0]
        parent, = g[leaf].intersection(roles[levels[-2]])
        edges[labels[leaf]].remove(labels[parent])
        edges[labels[parent]].remove(labels[leaf])
        for u in [leaf, names["fixed"], names["I", 1]]:
            assert not p.m.read(edges, labels[u])[p.frame]
        # Isolates act identically on these formulas. The huge exact sizes
        # above are used for arithmetic only.
        print("ceiling, degree, threshold, live, samples, sufficient onset", up,
              m+3, k, len(g), len(samples), a.onset(), flush=True)


if __name__ == "__main__":
    arithmetic()
    cases()
