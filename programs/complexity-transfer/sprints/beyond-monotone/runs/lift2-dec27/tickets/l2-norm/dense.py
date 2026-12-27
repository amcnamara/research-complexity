"""Exact replay of the dense affine obstruction. Only Python's standard library."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from random import Random


def bit(x):
    return x.bit_count() % 2


def indices(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


def subsets(x):
    a = x
    while True:
        yield a
        if not a:
            return
        a = (a - 1) & x


def span(gens):
    out = {0}
    for g in gens:
        out |= {g ^ a for a in out}
    return out


def walsh(seq):
    z = list(seq)
    step = 1
    while step < len(z):
        for i in range(0, len(z), 2 * step):
            for j in range(i, i + step):
                z[j], z[j + step] = z[j] + z[j + step], z[j] - z[j + step]
        step *= 2
    assert step == len(z)
    return z


n = 8
edges = [(i, (i + 1) % n) for i in range(n)] + [(0, 4), (2, 6)]
m, h = len(edges), len(edges) - n + 1
size = 1 << m
full = size - 1
stars = [sum(1 << e for e, uv in enumerate(edges) if w in uv) for w in range(n)]
ports = [(w, a) for w, star in enumerate(stars) for a in subsets(star)]
odd = [r for r in range(1 << n) if bit(r)]
cuts = [sum(1 << e for e, (i, j) in enumerate(edges) if bit(s & ((1 << i) | (1 << j))))
        for s in range(1 << n)]


def distribution():
    # Radius covers the whole graph, so selection means one mark.
    law = Counter()
    for marks in range(1 << n):
        if marks.bit_count() != 1:
            law[full] += Fraction(1, 1 << n)
            continue
        star = stars[marks.bit_length() - 1]
        for b in subsets(star):
            if b:
                law[(full ^ star) | b] += Fraction(1, (1 << n) * (2**star.bit_count()-1))
    assert sum(law.values()) == 1
    assert all(len({c & d for c in cuts}) == 1 << (n-1) for d in law)
    return law


def space(law):
    rng = Random(20261227)
    for _ in range(500):
        basis = [rng.randrange(1, size) for _ in range(h)]
        W = span(basis)
        if len(W) != 1 << h or min(x.bit_count() for x in W if x) < 3:
            continue
        ok = {d for d in law if not (W - {0}).intersection(c & d for c in cuts)}
        if full in ok and sum(law[d] for d in ok) >= Fraction(1, 32) and len(ok) >= 6:
            return basis, W, ok
    raise AssertionError("missing witness")


def lifts(d, W):
    # W provides coset centers. Solve all local requirements (7) directly.
    q = {}
    for w in W:
        for s in range(1 << (n-1)):
            a = w ^ (cuts[s] & d)
            assert a not in q
            q[a] = w, s
    assert len(q) == size
    adj = [[] for _ in range(size)]
    for w, star in enumerate(stars):
        for a in subsets(star):
            adj[a].append((a ^ (star & d), 1 << w))
    chosen = {}
    for a in range(size):
        if a in chosen:
            continue
        chosen[a] = q[a]
        todo = [a]
        while todo:
            i = todo.pop()
            center, s = chosen[i]
            for b, t in adj[i]:
                nxt = center, s ^ t
                if b not in chosen:
                    chosen[b] = nxt
                    todo.append(b)
                assert chosen[b] == nxt
    assert all((cuts[s] & d) == a ^ w for a, (w, s) in chosen.items())
    return chosen


def aligned(d, W):
    # Lift linearly by avoiding one vertex. Enforce (7) at that vertex by
    # complementing a shore outside the support of every split wire.
    H = {w ^ e for w in W for e in [0] + [1 << i for i in range(m)]}
    z = next(i for i, star in enumerate(stars) if all(
        a not in H or (a ^ (d & star)) not in H for a in subsets(star)))
    full_v = (1 << n)-1
    lift = {w ^ (cuts[s] & d): (w, s) for w in W for s in subsets(full_v ^ (1 << z))}
    assert len(lift) == size
    for a in subsets(stars[z]):
        b = a ^ (stars[z] & d)
        if b <= a:
            continue
        c = b if a in H else a
        assert c not in H and c.bit_count() >= 2
        w, s = lift[c]
        lift[c] = w, s ^ full_v
    for i, star in enumerate(stars):
        for a in subsets(star):
            w, s = lift[a]
            assert lift[a ^ (star & d)] == (w, s ^ (1 << i))
    assert all((cuts[s] & d) == a ^ w for a, (w, s) in lift.items())
    return lift


class Circuit:
    def __init__(self):
        self.gates = []

    def gate(self, left, right, op):
        self.gates.append((left, right, op))
        return op(left, right)

    def join(self, seq, op):
        it = iter(seq)
        answer = next(it)
        for b in it:
            answer = self.gate(answer, b, op)
        return answer

    def either(self, seq):
        return self.join(seq, int.__or__)

    def both(self, seq):
        return self.join(seq, int.__and__)

    def parity(self, seq):
        it = iter(seq)
        u = next(it)
        for w in it:
            u = tuple(self.either(self.both((u[j], w[b ^ j])) for j in (0, 1))
                      for b in (0, 1))
        return u


def run():
    law = distribution()
    basis, W, ok = space(law)
    columns = [(d, r) for d in law for r in odd]
    all_rows = (1 << size) - 1
    Z = {}
    for w, a in ports:
        rows = sum(1 << x for x in range(size) if x & stars[w] == a)
        cols = sum(1 << j for j, (d, r) in enumerate(columns)
                   if bit(a & d) == (r >> w) & 1)
        Z[w, a] = rows | (cols << size)
    C = Circuit()
    X = [tuple(C.either(Z[w, a] for a in subsets(stars[w]) if (a >> e) & 1 == b)
               for b in (0, 1)) for e, (w, _) in enumerate(edges)]
    F = C.both(C.parity(X[e] for e in indices(mask))[0] for mask in basis)
    Y = [tuple(C.either(Z[w, a] for a in subsets(star) if bit(a) == b)
               for b in (0, 1)) for w, star in enumerate(stars)]
    G = C.parity(Y)[0]
    assert G & all_rows == all_rows
    marks = {}
    I = {}
    for w, a in ports:
        r = next(r for r in odd if r not in marks.values() and (r >> w) & 1 == bit(a))
        marks[w, a] = r
        I[w, a] = C.both(Y[j][(r >> j) & 1] for j in range(n))
        assert not (I[w, a] & all_rows)
    H = {}
    for e in range(m):
        for b in (0, 1):
            V = C.either(I[w, a] for w, a in ports
                         if w in edges[e] and (a >> e) & 1 == b)
            H[e, b] = C.both((F, X[e][b], C.either((G, V))))
    L, R, blocks = {}, {}, {}
    for w, star in enumerate(stars):
        start = len(C.gates)
        for a in subsets(star):
            L[w, a] = C.both([Z[w, a]] + [H[e, (a >> e) & 1] for e in indices(star)])
        R[w] = C.either(L[w, a] for a in subsets(star))
        blocks[w] = C.gates[start:]
        assert R[w] & all_rows == F & all_rows
    answer = C.either((G, C.either(R.values())))
    assert answer & all_rows == all_rows
    rejected = 0
    for j, (d, r) in enumerate(columns):
        pos = size + j
        got = (answer >> pos) & 1
        assert got == (d != full or r in marks.values())
        rejected += 1 - got
        if d == full:
            assert {pair for pair in ports if (L[pair] >> pos) & 1} == {
                pair for pair in ports if marks[pair] == r}
    p = law[full] * (1 - Fraction(len(ports), len(odd)))

    @cache
    def coefficients(a):
        return {i: y for i, y in enumerate(walsh((a >> x) & 1 for x in range(size))) if y}

    def coeff(a):
        return coefficients(a & all_rows)

    assert coeff(F) == {a: size // len(W) for a in W}
    all_signals = list(Z.values()) + [op(i, j) for i, j, op in C.gates]
    A = max(Fraction(sum(map(abs, coeff(a).values())), size) for a in all_signals)
    assert A <= 2**max(star.bit_count() for star in stars)
    M = 1 + A
    # Compute signed scores in integer units of 1/size. Look for an actual
    # violation of (14) on a physical gate product or Boolean square.
    counts = Counter()
    for d, section in product(sorted(ok), (lifts, aligned)):
        lift = section(d, W)
        for r in odd:
            @cache
            def score(rows):
                by_coset = Counter()
                for a, y in coefficients(rows).items():
                    c, s = lift[a]
                    by_coset[c] += (-y if bit(s & r) else y)
                return sum(map(abs, by_coset.values()))

            def B(a):
                return score(a & all_rows)

            def excessive(i, j):
                return 32*M*(B(i & j)*size - B(i)*B(j)) > size*size

            assert B(F) == size
            assert all(B(H[e, 0]) + B(H[e, 1]) == size for e in range(m))
            if any(excessive(a, a) for a in H.values()):
                counts[section.__name__, "split square"] += 1
                continue
            x = sum(1 << e for e in range(m) if B(H[e, 0])*2 <= size)
            w = next(i for i, star in enumerate(stars)
                     if bit(x & star & d) != (r >> i) & 1)
            assert B(Z[w, x & stars[w]]) == 0
            assert B(R[w]) == size
            for i, j, op in blocks[w]:
                if excessive(i, j):
                    counts[section.__name__, "gate"] += 1
                    break
                if excessive(op(i, j), op(i, j)):
                    counts[section.__name__, "block square"] += 1
                    break
            else:
                raise AssertionError("no excessive product")
    assert sum(counts.values()) == 2*len(odd)*len(ok)
    assert counts["aligned", "split square"] == 0
    print("basis", basis, "min weight", min(i.bit_count() for i in W if i))
    print("ports", len(ports), "gates", len(C.gates), "norm", A, "rows", size)
    print("masks", len(law), "columns", len(columns), "rejected", rejected, "mass", p)
    print("complementary", len(ok), "mass", sum(law[d] for d in ok), dict(counts))


if __name__ == "__main__":
    run()
