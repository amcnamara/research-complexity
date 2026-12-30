"""Exact checks of the guarded cardinality control, including wrong prices."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from box import rank


def pair(i, j):
    return (i, j) if i < j else (j, i)


class Control:
    # All single prices are A in these tests. Data prices have unit steps.
    A = 2**26
    marker = 1024

    def __init__(self, t, m):
        self.t, self.m = t, m
        self.h = t+m+1
        self.groups = list(range(self.h+1))
        self.physical = list(range(2*len(self.groups)))
        self.edges = list(combinations(self.groups, 2))
        self.pairs = list(combinations(self.physical, 2))
        self.L = {(i, j): j if i+1 == j else 0 for i, j in self.edges}
        self.data = [[(i, j) for j in range(t+1, self.h+1)] for i in range(t)]
        self.orders = list(product(permutations(range(1, m+1)), repeat=t))
        self.N = m*m+m

    def prices(self, order=None):
        c = {e: self.marker*l if order else 0 for e, l in self.L.items()}
        if order:
            for edges, ranks in zip(self.data, order):
                c.update(zip(edges, [1-2*k for k in ranks] + [1]))
        return {(x, y): -2*self.A if x//2 == y//2 else
                2**15 + (-1)**(x+y)*c[x//2, y//2] for x, y in self.pairs}

    def evaluate(self, w):
        # C4=4C, ell=4h lambda, all violations multiplied by 128h.
        core = [w[2*i, 2*i+1]+self.A for i in self.groups]
        cross = [abs(w[x, y])-self.A//2 for x, y in self.pairs if x//2 != y//2]
        C4 = {(i, j): sum((-1)**(s+t)*w[2*i+s, 2*j+t]
                          for s, t in product([0, 1], repeat=2)) for i, j in self.edges}
        ell = C4[self.h-1, self.h]
        readings = [128*self.h*k for k in core+cross] + [-32*ell]
        readings += [32*abs(self.h*v-self.L[e]*ell)-ell for e, v in C4.items()]
        d = max(0, max(readings))
        data = [[F(C4[e], 4) for e in edges] for edges in self.data]
        return data, ell, d, max(readings) < 0

    def compare(self):
        vertices = list(product([0, 1], repeat=self.m))
        profiles = {}
        for pi in self.orders:
            w = self.prices(pi)
            prices, ell, d, strict = self.evaluate(w)
            assert strict and ell > 0 and d == 0
            assert all(w[f]*v > 0 for f, v in self.prices().items())
            costs = {}
            for i, co in enumerate(prices):
                for x in vertices:
                    score = sum(a*b for a, b in zip(co, x+(sum(x)**2,)))
                    win = all(bool(y) == (r <= sum(x)) for y, r in zip(x, pi[i]))
                    assert score <= 0 and (score == 0) == win
                    costs[i, x] = -score
            profiles[pi] = costs
        assert len({tuple(k for k, v in costs.items() if not v)
                    for costs in profiles.values()}) == len(profiles)
        for tau in self.orders:
            jumps = []
            for pi, costs in profiles.items():
                row = []
                for i, order in enumerate(tau):
                    old = 0
                    for a in range(1, self.m+1):
                        j = order.index(a)
                        x = tuple(int(k <= a) for k in order)
                        new = costs[i, x]
                        assert new-old == 2*(pi[i][j]-tau[i][j])
                        row.append(new-old)
                        old = new
                jumps.append(row)
            assert rank(jumps) == self.t*(self.m-1)
        return len(profiles)

    def orbits(self):
        # Exhaust the signed group action on selected prices and check
        # every single swap of two physical labels as well.
        assert self.t == 1
        total = 0
        for pi in self.orders:
            for boundary in [0, 1]:
                v = self.prices(pi)
                if boundary:
                    # Put a zero-marker edge exactly on the outer boundary.
                    for s, t in product([0, 1], repeat=2):
                        v[s, 2*self.h+t] = 2**15 + (-1)**(s+t)*self.marker//16
                src, scale, d0, _ = self.evaluate(v)
                assert 0 <= d0 <= scale
                assert d0 == scale*boundary
                permutations_to_test = []
                for p in permutations(self.groups):
                    for flips in product([0, 1], repeat=len(p)):
                        permutations_to_test.append([2*p[x//2]+(x % 2 ^ flips[x//2])
                                                     for x in self.physical])
                for x, y in self.pairs:
                    pre = self.physical[:]
                    pre[x], pre[y] = y, x
                    permutations_to_test.append(pre)
                extremes = [u+(b,) for u in product([0, 1], repeat=self.m)
                            for b in [0, self.m**2]]
                dot = lambda a, b: sum(x*y for x, y in zip(a, b))
                hK = max(dot(src[0], u+(sum(u)**2,)) for u in product([0, 1], repeat=self.m))
                for pre in permutations_to_test:
                    w = {(x, y): v[pair(pre[x], pre[y])] for x, y in self.pairs}
                    data, ell, d, _ = self.evaluate(w)
                    fixed = pre == self.physical or pre == [x ^ 1 for x in self.physical]
                    assert (d <= scale) == fixed
                    assert (0 < ell and d <= ell) == fixed
                    if not fixed:
                        budget = self.N*F(d, 128*self.h)
                        for u in extremes:
                            transported = hK-dot(src[0], u) if pre[0]//2 == 0 else 0
                            assert 10*budget-dot(data[0], u)-transported >= 4*budget
                    total += 1
        return total


if __name__ == "__main__":
    print("wrong price and stabilizer tests", Control(1, 2).orbits())
    print("shared reference panels", Control(2, 3).compare())
