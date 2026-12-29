"""Literal two-use triples for full search, including unused and dummy wires."""
from itertools import permutations, product
from random import Random
from typing import NamedTuple

from triples import edges, encoded, literal, val


class Chain(NamedTuple):
    h: int
    sign: tuple
    gamma: tuple
    beta: tuple
    alpha: tuple

    def switch(self, i, b):
        assert b not in self.gamma
        return self._replace(gamma=self.gamma[:i]+(b,)+self.gamma[i+1:])

    def live(self):
        return [i*self.h + j for i, j in enumerate(self.sign)]

    def records(self, second):
        n, k, m, q = len(self.sign), len(self.beta), len(self.alpha), self.h*len(self.sign)
        live = self.live()
        assert len(set(self.gamma)) == n and max(self.gamma) < k
        assert len(set(self.beta)) == k and max(self.beta) < m
        assert len(set(self.alpha)) == m and max(self.alpha) < q
        if second:
            names = [f"j{i}" for i in range(n)] + [f"k{b}" for b in range(k)]
            names += [f"l{a}" for a in range(m)] + [f"g{z}" for z in range(q)]
            s = {a: a for a in names}
            p = {f"j{i}": f"k{b}" for i, b in enumerate(self.gamma)}
            p.update({f"k{b}": f"l{a}" for b, a in enumerate(self.beta)})
            p.update({f"l{a}": f"g{z}" for a, z in enumerate(self.alpha)})
            p.update({f"g{z}": f"j{z//self.h}" if z in live else f"d{z}" for z in range(q)})
            total = 2*(n+k+m+q)
        else:
            names = [f"{a}{i}" for a in "crv" for i in range(n)]
            names += [f"w{b}" for b in range(k)]+[f"t{a}" for a in range(m)]
            names += [f"{a}{z}" for a in "xy" for z in range(q)]
            s, p = {}, {}
            for i, b in enumerate(self.gamma):
                s[f"c{i}"], p[f"c{i}"] = 1, f"r{(i+1)%n}"
                for a in "rv":
                    s[f"{a}{i}"], p[f"{a}{i}"] = f"c{i}", f"w{b}"
            for z in range(q):
                s[f"x{z}"] = int(z in live)
                p[f"x{z}"] = f"v{z//self.h}" if z in live else f"d{z}"
                s[f"y{z}"] = f"r{z//self.h}" if z in live else f"d{z}"
            for a, z in enumerate(self.alpha):
                s[f"t{a}"], p[f"t{a}"] = f"x{z}", f"y{z}"
            s.update({f"w{b}": f"t{a}" for b, a in enumerate(self.beta)})
            total = 5*n+2*q+2*m+k
        names += [f"d{z}" for z in range(q)]
        a, b, ix, uses = literal(names, s, p)
        assert sum(uses.values()) == total
        for z in range(q):
            assert uses[ix[f"d{z}"]] == (0 if z in live else 1 if second else 2)
        return names, s, p, a, b, ix


def block(x, second, broken, full=False):
    names, s, p, a, b, ix = x.records(second)
    n = len(x.sign)
    if not second:
        e = edges(a, b, full)
        u = val(a, 0)
        r = u ^ val(a, u)
        w = u ^ val(a, r)
        assert u and r and w and not (u & r or u & w or r & w)
        expected = {0: u, u: u ^ r}
        if not broken:
            expected.update({r: u ^ w, u ^ r: u ^ r ^ w})
        assert e == expected
    else:
        # Add an independent one-edge factor to check every matching pair
        # using the same source-valid checker. Delete that factor afterward.
        augmented = edges(a+[(None, 1)], b+[(None, 0)], full)
        e = {i: j ^ (1 << len(a)) for i, j in augmented.items()}
        assert all(v == z for v, z in e.items()) and 0 in e
        assert len(e) == (1 if broken else 2)
    return e, (names, s, p)


def together(left, right):
    return {(i << 1, j): (v << 1, w) for i, v in left.items() for j, w in right.items()}


def triple(left, right):
    graph = together(left, right)
    assert len(graph) == 4
    ans = (set(graph) ^ set(graph.values())) - {(0, 0)}
    assert len(ans) == 3 and all(not v & 1 for v, _ in ans)
    return ans


def combine(left, right, k):
    names, s, p = ["blue"], {}, {}
    for prefix, (block_names, a, b) in zip("AB", (left, right)):
        names.extend(prefix+name for name in block_names)
        for table, other in ((s, a), (p, b)):
            table.update({prefix+z: prefix+w if isinstance(w, str) else w for z, w in other.items()})
    align = {f"{a}{b}": k*j + b - 1 for j, a in enumerate(("Aw", "Bk"), 1) for b in range(k)}
    a, b, ix, _ = literal(names, s, p, align)
    assert ix["blue"] == 0
    return encoded(a, b)


def make(n, h, k, m, rand, aligned):
    sign = tuple(rand.randrange(h) for _ in range(n))
    live = [h*i+v for i, v in enumerate(sign)]
    gamma = tuple(b for b in range(2*n) if not b.bit_count() % 2) if aligned else tuple(rand.sample(range(k), n))
    beta = tuple(rand.sample(range(m), k))
    core = rand.sample(range(n), n)
    alpha = [None]*m
    for i, j in zip(core, core[1:]+core[:1]):
        alpha[beta[gamma[i]]] = live[j]
    dead = rand.sample(sorted(set(range(h*n))-set(live)), m-n)
    return Chain(h, sign, gamma, beta, tuple(dead.pop() if a is None else a for a in alpha))


def test(x, y, full=False):
    a, _ = block(x, False, False, full)
    b, _ = block(y, True, False, full)
    sets = [set(), set()]
    for j, z in enumerate((x, y)):
        for i, spare in product(range(len(z.sign)), sorted(set(range(len(z.beta)))-set(z.gamma))):
            changed, _ = block(z.switch(i, spare), bool(j), True, full)
            choices = triple(a, changed) if j else triple(changed, b)
            sets[j].add(frozenset(choices))
    assert len(sets[0]) == len(sets[1]) == 1
    assert not next(iter(sets[0])) & next(iter(sets[1]))
    return sum(len(z.sign)*(len(z.beta)-len(z.sign)) for z in (x, y))


def printed(n, rand):
    x, y = [make(n, 2, 2*n, 2*n, rand, True) for _ in range(2)]
    test(x, y)
    a, b = [v.records(bool(j))[:3] for j, v in enumerate((x, y))]
    code = combine(a, b, 2*n)
    m = 22*n + 1
    assert len(code) == 2*m*(m.bit_length()+3)
    used = set()
    for j, z in enumerate((x, y)):
        for i, addr in enumerate(z.gamma):
            for bit in range(n.bit_length()):
                other = z.switch(i, addr ^ (1 << bit)).records(bool(j))[:3]
                new = combine(a, other, 2*n) if j else combine(other, b, 2*n)
                diff = {k for k, (u, v) in enumerate(zip(code, new)) if u != v}
                assert len(diff) == 2-j and not diff & used
                used.update(diff)
    assert len(used) == 3*n*n.bit_length()
    print("printed", n, "disjoint changes per block", n*n.bit_length(), "length", len(code))


if __name__ == "__main__":
    one = [Chain(2, (a,), (j,), b, c) for a, j, b, c in
           product(range(2), range(2), permutations(range(2)), permutations(range(2))) if c[b[j]] == a]
    total = sum(test(x, y, True) for x, y in zip(one, reversed(one)))
    print("unit systems", len(one), "switches", total)
    rng = Random(2812)
    total = 0
    for _ in range(100):
        total += test(*(make(2, 4, 4, 6, rng, False) for _ in range(2)))
    print("size two pairs", 100, "switches", total)
    for size in (1, 2):
        printed(size, rng)
