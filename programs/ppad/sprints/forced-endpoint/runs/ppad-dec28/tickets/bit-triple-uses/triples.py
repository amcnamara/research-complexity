"""Literal synthetic unary records for the two-reader colour comparison."""
from collections import Counter
from itertools import permutations, product
from typing import NamedTuple


def val(table, v):
    return sum((offset ^ (0 if i is None else (v >> i) & 1)) << j
               for j, (i, offset) in enumerate(table))


def encoded(s, p):
    width = len(s).bit_length()
    return "".join("0" + "0"*width + str(c) + "0" if i is None else
                   "1" + format(i+1, f"0{width}b") + str(c) + str(1-c)
                   for i, c in s+p)


def literal(names, S, P, layout=None):
    m = len(names)
    ix = dict(layout or {})
    free = iter(sorted(set(range(m)) - set(ix.values())))
    for name in names:
        if name not in ix:
            ix[name] = next(free)
    assert set(ix) == set(names) and set(ix.values()) == set(range(m))

    def records(mapping):
        table = [(None, 0)]*m
        for z, a in mapping.items():
            if a in (0, 1):
                table[ix[z]] = None, a
            elif isinstance(a, tuple):
                table[ix[z]] = ix[a[0]], 1
            else:
                table[ix[z]] = ix[a], 0
        return table

    s, p = records(S), records(P)
    uses = Counter(i for i, _ in s+p if i is not None)
    assert max(uses.values()) == 2
    return s, p, ix, uses


def edges(s, p, full):
    m = len(s)
    assert val(p, 0) == val(p, val(s, 0)) == 0 and val(s, 0) != 0
    if full:
        vs = range(1 << m)
    else:
        # Every tail is in the image of each positive power of P S.
        def compose(f, g):
            return [(None, c) if i is None else (g[i][0], g[i][1] ^ c) for i, c in f]

        table = compose(p, s)
        for _ in range(m.bit_length()):
            table = compose(table, table)
        inputs = {i for i, _ in table if i is not None}
        vs = {val(table, sum(b << j for b, j in zip(bits, inputs)))
              for bits in product(range(2), repeat=len(inputs))}
    return {x: val(s, x) for x in vs if val(p, val(s, x)) == x}


def answers(e):
    return (set(e) ^ set(e.values())) - {0}


class Pair(NamedTuple):
    h: int
    signs: tuple
    beta: tuple
    gamma: tuple

    def records(self, aligned):
        n, k = len(self.signs), len(self.beta)
        q = n*self.h
        assert len(set(self.gamma)) == n and len(set(self.beta)) == k
        live = [i*self.h + x for i, x in enumerate(self.signs)]
        names = ["c", "q"] + [f"{a}{j}" for a in "xytd" for j in range(q)]
        names += [f"p{i}" for i in range(n)] + [f"{a}{b}" for a in "aw" for b in range(k)]
        S = {"c": ("q",), "q": "c"}
        P = {"c": "q", "q": f"t{live[0]}"}
        for z in range(q):
            S[f"x{z}"] = int(z in live)
            S[f"t{z}"] = P[f"x{z}"] = f"y{z}"
            S[f"y{z}"] = P[f"y{z}"] = f"d{z}"
        for i, z in enumerate(live):
            S[f"y{z}"] = "c" if i == 0 else f"x{live[i-1]}"
            P[f"y{z}"] = f"w{self.gamma[i]}"
            S[f"p{i}"], P[f"p{i}"] = 1, f"a{self.gamma[i]}"
        for b, a in enumerate(self.beta):
            S[f"a{b}"], P[f"a{b}"], S[f"w{b}"] = f"x{a}", f"t{a}", f"a{b}"
        align = None
        if aligned:
            align = {f"{a}{b}": k*j + b - 1 for j, a in enumerate("aw", 1) for b in range(k)}
        s, p, ix, uses = literal(names, S, P, align)
        assert ix["c"] == 0 and len(s) == 2+4*q+2*k+n
        assert sum(uses.values()) == 4+4*q+3*k+n
        for z in range(q):
            assert uses[ix[f"d{z}"]] == (0 if z in live else 2)
            if z not in live:
                one = 1 << ix[f"d{z}"]
                assert val(s, one) ^ val(s, 0) == val(p, one) == 1 << ix[f"y{z}"]
        return s, p, ix

    def check(self, broken=None, full=False, aligned=False):
        s, p, ix = self.records(aligned)
        u = val(s, 0)
        y = val(s, u) ^ u
        w = val(s, y)
        e = edges(s, p, full)
        if broken is None:
            assert e == {0: u, u: u ^ y, y: w, u ^ y: w ^ y}
            assert len(answers(e)) == 3 and all(v % 2 == 0 for v in answers(e))
        else:
            r = u ^ (1 << ix[f"p{broken}"])
            assert e == {0: u, r: u ^ y}
            assert len(answers(e)) == 3 and all(v % 2 == 1 for v in answers(e))
        return s, p

    def switch(self, i, b):
        assert b not in self.gamma
        return self._replace(gamma=self.gamma[:i]+(b,)+self.gamma[i+1:])


def census(n, h, k, full):
    intact = changes = 0
    for signs in product(range(h), repeat=n):
        live = tuple(h*i+v for i, v in enumerate(signs))
        dead = sorted(set(range(n*h)) - set(live))
        for gamma in permutations(range(k), n):
            spare = sorted(set(range(k)) - set(gamma))
            for rest in permutations(dead, len(spare)):
                for order in permutations(range(1, n)):
                    cycle = (0,)+order
                    beta = [None]*k
                    for i, j in zip(cycle, cycle[1:]+(0,)):
                        beta[gamma[i]] = live[j]
                    for a, z in zip(spare, rest):
                        beta[a] = z
                    x = Pair(h, signs, tuple(beta), gamma)
                    s, p = x.check(full=full)
                    intact += 1
                    for i, b in product(range(n), spare):
                        other, q = x.switch(i, b).check(i, full)
                        assert other == s and sum(j != k for j, k in zip(p, q)) == 2
                        changes += 1
    print((n, h, k), "intact", intact, "paired switches", changes)


def printed(n):
    even, odd = [[b for b in range(2*n) if b.bit_count() % 2 == j] for j in (0, 1)]
    beta = [None]*(2*n)
    for i, (a, b) in enumerate(zip(even, odd)):
        beta[a], beta[b] = 2*((i+1) % n), 2*i+1
    x = Pair(2, (0,)*n, tuple(beta), tuple(even))
    first = encoded(*x.check(aligned=True))
    positions = set()
    for i, b in enumerate(even):
        for j in range(n.bit_length()):
            y = x.switch(i, b ^ (1 << j))
            last = encoded(*y.check(i, aligned=True))
            diff = {k for k, (v, w) in enumerate(zip(first, last)) if v != w}
            assert len(diff) == 2 and not diff & positions
            positions.update(diff)
    assert len(positions) == 2*n*n.bit_length()
    print(n, "disjoint printed pairs", len(positions)//2, "length", len(first))


if __name__ == "__main__":
    census(1, 2, 2, True)
    census(2, 2, 3, False)
    census(2, 2, 4, False)
    census(3, 2, 4, False)
    for size in (2, 4):
        printed(size)
