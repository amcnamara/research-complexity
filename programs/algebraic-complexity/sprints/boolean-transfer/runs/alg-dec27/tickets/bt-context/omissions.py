"""Check the explicit one-bit restriction construction on finite examples."""
from collections import defaultdict
from random import Random

from replay import Example, bits


class TestDAG(Example):
    def gate(self, op, a, b):
        assert op != "*" or not (self.scope(a) & self.scope(b))
        return super().gate(op, a, b)

    def scope(self, v):
        return self.gates[v][1]

    def value(self, v):
        return self.gates[v][2]

    def total(self, terms):
        if not terms:
            return self.zero
        answer = terms[0]
        for term in terms[1:]:
            answer = self.gate("+", answer, term)
        return answer

    def restrict_all(self, root, bank):
        """Use a common subtotal for each identical omission set."""
        g = drops = merges = 0
        start = len(self.gates)
        assert not (bank & ~self.scope(root))
        outside = defaultdict(list)
        outside[root].append(self.one)
        coeff, blocks = {}, defaultdict(list)
        for v in reversed(range(root+1)):
            if not outside[v]:
                continue
            adj = self.total(outside[v])
            op, scope, _, a, b, _ = self.gates[v]
            assert not (scope & self.scope(adj))
            if op == "x":
                coeff[scope] = adj
            if a is None:
                continue
            g += 1
            for u, other in ((a, b), (b, a)):
                if op == "*":
                    outside[u].append(self.gate("*", adj, other))
                else:
                    outside[u].append(adj)
                    missing = scope & bank & ~self.scope(u)
                    if missing:
                        drops += missing.bit_count()
                        blocks[missing].append(self.gate("*", adj, u))

        pieces = defaultdict(list)
        for missing, terms in blocks.items():
            merges += len(terms)-1
            subtotal = self.total(terms)
            assert not (missing & self.scope(subtotal))
            for i in bits(missing):
                pieces[i].append(subtotal)
        projections = {}
        for i in bits(bank):
            merges += max(0, len(pieces[i])-1)
            lo = self.total(pieces[i])
            hi = self.gate("+", lo, coeff[i])
            assert not (i & (self.scope(lo) | self.scope(hi)))
            assert self.value(lo) == self.row(root, i, 0)
            assert self.value(hi) == self.row(root, i, i)
            projections[i] = (lo, hi)
        assert merges <= drops
        assert len(self.gates)-start <= 4*g + merges + bank.bit_count()
        return projections, drops, merges


def update_example(n):
    # Use independent coefficient inputs instead of building the matching
    # polynomials. This exhausts all possible simultaneous coefficient values.
    g = TestDAG(3*n + 1)
    x, y, p, t = g.x[:n], g.x[n:2*n], g.x[2*n:-1], g.x[-1]
    start = len(g.gates)

    def branch(bank, other):
        u, v = g.one, t
        for i, b in enumerate(bank):
            old = u
            u = g.gate("+", old, g.gate("*", b, v))
            if i < n-1:
                v = g.gate("+", v, g.gate("*", b, g.gate("+", old, v)))
        proj, entries, _ = g.restrict_all(u, sum(map(g.scope, bank)))
        assert entries <= 2*n
        c = g.total([g.gate("*", j, k) for j, k in zip(other, p)])
        terms = [g.gate("*", u, c)]
        for b, k in zip(bank, p):
            hi = proj[g.scope(b)][1]
            terms.append(g.gate("*", g.gate("*", b, hi), k))
        return g.total(terms)

    answer = g.gate("+", branch(x, y), branch(y, x))
    gates = len(g.gates)-start
    assert gates <= 66*n+1
    # Direct evaluation of the original, overlapping pair of chains.
    h = 0
    for a, b, c in zip(x, y, p):
        h ^= (g.value(a) ^ g.value(b)) & g.value(c)
    expected = 0
    for bank in (x, y):
        u, v = h, h & g.value(t)
        for b in bank:
            u ^= g.value(b) & v
            v ^= g.value(b) & u
        expected ^= u
    assert expected == g.value(answer)
    print(f"n={n}: {1 << (3*n+1)} inputs, {gates} gates beyond coefficients")


def controls():
    g = TestDAG(4)
    a, b, c, d = g.x
    u = g.gate("+", g.one, a)
    proj, drops, _ = g.restrict_all(u, g.scope(a))
    lo, hi = proj[g.scope(a)]
    assert drops == 1 and g.value(hi) == 0 and g.value(lo) == g.ones
    # Shared product context, including repeated summands and cancellations.
    shared = g.gate("+", u, b)
    r = g.gate("+", g.gate("*", c, shared), g.gate("*", d, shared))
    g.restrict_all(g.gate("+", r, r), 15)
    r = g.total([g.gate("+", c, shared), g.gate("+", d, shared)])
    _, drops, merges = g.restrict_all(r, 15)
    assert merges < drops
    print("shared control:", drops, "incidences,", merges, "aggregation gates")


if __name__ == "__main__":
    controls()
    rng = Random(877)
    for trial in range(512):
        g = TestDAG(4)
        for v in range(6, 24):
            a = rng.randrange(v)
            op = rng.choice("+*")
            b = rng.choice([b for b in range(v)
                            if op == "+" or not (g.scope(a) & g.scope(b))])
            g.gate(op, a, b)
        g.restrict_all(v, g.scope(v))
    print("512 random disjoint-product DAGs")
    for n in (3, 5):
        update_example(n)
