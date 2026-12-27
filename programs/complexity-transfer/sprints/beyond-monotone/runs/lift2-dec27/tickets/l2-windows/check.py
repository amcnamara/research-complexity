"""Finite checks for boundary.md and omissions.md. Run with Python 3.10+."""

from functools import cache
from itertools import combinations, product
from math import comb


def parity(x):
    return x.bit_count() % 2


def subsets_xor(values):
    sums = {0}
    for v in values:
        sums |= {s ^ v for s in sums}
    return sums


def selected(values, word):
    return [v for i, v in enumerate(values) if word >> i & 1]


class Positive:
    """Binary circuits with structural sharing. Values are full truth tables."""

    def __init__(self, n):
        self.universe = (1 << (1 << n)) - 1
        self.truth = [0, self.universe]
        for i in range(n):
            self.truth.append(sum(1 << x for x in range(1 << n) if x >> i & 1))
        self.gates = {}
        self.inputs = list(range(2, n + 2))
        self.nodes = [None] * (n + 2)

    def gate(self, op, u, v):
        if u == v:
            return u
        if v < u:
            u, v = v, u
        if u < 2:
            return u if u == op else v  # AND = 0, OR = 1
        key = (op, u, v)
        if key not in self.gates:
            self.gates[key] = len(self.truth)
            a, b = self.truth[u], self.truth[v]
            self.truth.append(a | b if op else a & b)
            self.nodes.append(key)
        return self.gates[key]

    def both(self, *xs):
        u = 1
        for v in xs:
            u = self.gate(0, u, v)
        return u

    def either(self, *xs):
        u = 0
        for v in xs:
            u = self.gate(1, u, v)
        return u

    @cache
    def dual(self, u):
        if u < 2:
            return u ^ 1
        if self.nodes[u] is None:
            return u
        op, a, b = self.nodes[u]
        return self.gate(op ^ 1, self.dual(a), self.dual(b))

    @cache
    def threshold(self, xs, p):
        if p <= 0:
            return 1
        if p > len(xs):
            return 0
        return self.either(self.threshold(xs[1:], p),
                           self.both(xs[0], self.threshold(xs[1:], p - 1)))


def two_triangles():
    # Incidence modulo private vertices 8 and 16. Shared directions 1, 2, 4.
    cols = (9, 8, 2, 3, 18, 16, 4, 6)
    original = [5 in subsets_xor(selected(cols, x)) for x in range(256)]
    c = Positive(8)
    land, lor, ge = c.both, c.either, c.threshold
    primal = []
    residual = []
    for start in (0, 4):
        w, x, y, z = c.inputs[start:start + 4]
        a = land(w, x)
        primal.append((1, lor(a, land(y, z)), lor(y, land(a, z)), lor(z, land(a, y))))
        residual.append((lor(w, x), land(w, x, y, z)))

    spaces = [(0,), (0, 1), (0, 2), (0, 3), (0, 1, 2, 3)]
    tuples = list(product(range(4), repeat=2))
    affine = [(1, 2), (3, 3)]
    annihilator = [(u, v) for u, v in tuples
                   if all(parity(u & a) ^ parity(v & b) for a, b in affine)]
    assert len(annihilator) == 4

    def dictionary(u):
        # Never choose an isolated single-block test. A second loss can matter.
        aval = [[l for l in (1, 2, 3) if not parity(l & z)] for z in u]
        return tuple(sorted({(l, aval[1][0]) for l in aval[0]}
                            | {(aval[0][0], l) for l in aval[1]}))

    lists = sorted(set(map(dictionary, tuples)))
    assert all(all(not parity(mask[i] & u[i]) for i in (0, 1))
               for u in tuples for mask in dictionary(u))
    assert all(any(mask[i] == ell for mask in dictionary(u))
               for u in tuples for i in (0, 1) for ell in (1, 2, 3)
               if not parity(ell & u[i]))
    windows = states = multiple = 0
    for dual, witnesses in enumerate((affine, annihilator)):
        if dual:
            inputs = [tuple(c.dual(lor(*(block[k] for k in range(1, 4)
                                         if parity(k & j)))) for j in range(4))
                      for block in primal]
            extra = tuple(c.dual(v) for block in residual for v in reversed(block))
        else:
            inputs, extra = primal, sum(residual, ())
        # Signed disjunction of exact subspace patterns. Second signs matter.
        good = [(a, b) for a, b in product(spaces, repeat=2)
                if any(u in a and v in b for u, v in witnesses)]

        def signed(table, neg):
            return lor(*(land(*(table[i][z] if z in pat[i] else neg[i][z]
                                for i in range(2) for z in range(1, 4)))
                         for pat in good))

        def dim(row):
            # Zero is implicit. At least 1 or 3 nonzero members.
            return ge(row[1:], 1), ge(row[1:], 3)

        def reads(t, x):
            return (c.truth[t] >> x) & 1

        for x in range(256):
            image = [tuple(z for z in range(4) if reads(row[z], x)) for row in inputs]
            assert all(s in spaces for s in image)
            assert (tuple(image) in good) == (not original[255 - x] if dual else original[x])
            assert sum(reads(t, x) for t in extra) + sum(len(s).bit_length() - 1
                                                        for s in image) == x.bit_count()

        for g in range(4):
            roots = []
            for masks in lists:
                protected = [u for u in witnesses
                             if all(any(mask[i] == l and
                                        all(not parity(v & w) for v, w in zip(mask, u))
                                        for mask in masks)
                                    for i in (0, 1) for l in (1, 2, 3)
                                    if not parity(l & u[i]))]

                @cache
                def state(used, p):
                    nonlocal states, multiple
                    states += 1
                    rows = [tuple(t if all(not parity(z & masks[j][i]) for j in used)
                                  else 0 for z, t in enumerate(row))
                            for i, row in enumerate(inputs)]
                    dims = [dim(row) for row in rows]
                    weight = dims[0] + dims[1]
                    h = g - len(used)

                    def missing(i, z):
                        if any(parity(z & masks[j][i]) for j in used):
                            return 1
                        outside = 1 - i
                        if h == 0:
                            # Projection modulo z has one nonzero fiber.
                            proj = lor(*(rows[i][w] for w in (1, 2, 3) if w != z))
                            return ge(dims[outside] + (proj,), p)
                        opts = []
                        for j, mask in enumerate(masks):
                            if j in used or not parity(mask[i] & z):
                                continue
                            loss = lor(*(rows[outside][w] for w in (1, 2, 3)
                                         if parity(mask[outside] & w)))
                            for t in range(min(1, p) + 1):
                                opts.append(land(ge((loss,), t), state(used | {j}, p - t)))
                        return lor(*opts)

                    neg = [tuple([0] + [missing(i, z) for z in (1, 2, 3)]) for i in (0, 1)]
                    ans = land(ge(weight, p), signed(rows, neg))
                    # Check the stronger two invariants for every evaluated state.
                    for x in range(256):
                        r = sum(reads(t, x) for t in weight)
                        holds = lambda pair: all(reads(rows[i][pair[i]], x) for i in (0, 1))
                        if r == p and any(map(holds, protected)):
                            assert reads(ans, x)
                        if r <= p + h and not any(map(holds, witnesses)):
                            assert not reads(ans, x)
                        if r >= 2 and h and any(all(any(reads(rows[i][z], x) and
                                                    parity(mask[i] & z) for z in (1, 2, 3))
                                                for i in (0, 1)) for mask in masks):
                            multiple += 1
                    return ans

                roots.append([state(frozenset(), p) for p in range(5)])
                state.cache_clear()

            for a in range(9 - g):
                start = 8 - a - g if dual else a
                ans = lor(*(land(ge(extra, start - p), row[p]) for row in roots
                            for p in range(5)))
                if dual:
                    ans = c.dual(ans)
                for x in range(256):
                    if a <= x.bit_count() <= a + g:
                        assert reads(ans, x) == original[x]
                windows += 1
    assert multiple > 0
    print(f"Triangles: {windows} oriented windows, {states} states, "
          f"{len(c.gates)} shared binary gates, {multiple} multi-loss checks.")


def controls(m, g):
    pairs = [1 << i for i in range(1, 2 * m + 1)]
    a = 1 + sum(pairs[::2])
    first = [pairs[2 * i] ^ pairs[2 * i + 1] for i in range(m)]
    second = [v ^ 1 for v in first]
    private = [1 << i for i in range(2 * m + 1, 2 * m + 2 + g)]
    cols = pairs + [a] + first + second + private + [1 + sum(private)]
    assert len(set(cols)) == len(cols) == 4 * m + g + 3 and 0 not in cols
    return cols


def scalar(m, g, word):
    if (word >> (4 * m + 1)) == (1 << (g + 2)) - 1:
        return True
    for a in range(1 + (word >> (2 * m) & 1)):
        possible = {0}
        for i in range(m):
            local = (2 * i, 2 * i + 1, 2 * m + 1 + i, 3 * m + 1 + i)
            response = {v for e, b, u, v in product(*[range(1 + (word >> j & 1))
                                                       for j in local])
                        if e ^ u ^ v == a and b ^ u ^ v == 0}
            possible = {p ^ q for p in possible for q in response}
        if 1 ^ a in possible:
            return True
    return False


def endpoints(m, g):
    cols = controls(m, g)
    ones = (1 << m) - 1
    xctl = ((1 << (m + 1)) - 1) << (2 * m)
    yctl = (ones << (3 * m + 1)) | (((1 << (g + 1)) - 1) << (4 * m + 1))
    extra = 1 << (4 * m + 1)
    k = 2 * m + 1
    rows = range(m)
    data = [sum(1 << (2 * i + ((v >> i) & 1)) for i in rows) for v in range(1 << m)]

    @cache
    def yes(w):
        return 1 in subsets_xor(selected(cols, w))

    patterns = []
    tests = 0
    for group in combinations(rows, g):
        G = sum(1 << i for i in group)
        both = sum(3 << (2 * i) for i in group)
        choices = sorted({bits & both for bits in data})
        for t in choices:
            left = [bits for bits in data if not (bits & t)]
            right = [bits for bits in data if bits & t == t]
            for bits in left:
                x = xctl | bits
                assert x.bit_count() == k and yes(x)
                for i in set(rows) - set(group):
                    y1 = (x & ~(3 << (2 * i))) | extra | t
                    assert not yes(y1) and y1.bit_count() == k + g
                    assert (x & ~y1).bit_count() == 1 and y1 & t == t
                    tests += 1
            for bits in right:
                y = yctl | bits
                assert y.bit_count() == k + g and not yes(y)
                for i in set(rows) - set(group):
                    x1 = (y & ~(t | extra)) | (3 << (2 * i))
                    assert yes(x1) and x1.bit_count() == k
                    assert (x1 & ~y).bit_count() == 1 and x1 & t == 0
                    tests += 1
            for l, r in product(left, right):
                # Required bits outside G on the two sides.
                patterns.append((t, l & ~both, (r ^ ((1 << (2 * m)) - 1)) & ~both))
        assert G.bit_count() == g

    for ignored in range(1 << (2 * m)):
        for h in range(1, g + 1):
            served = sum((ignored & t).bit_count() >= h and
                         (not (ignored & a) or not (ignored & b)) for t, a, b in patterns)
            assert served * (m - g)**h <= len(patterns) * 2 * (2 * g)**h
            if h == g:
                assert served * comb(m, g) <= 2 * len(patterns)
    print(f"Rows {m}, gap {g}: {tests} neighbors, {len(patterns)} pairs, "
          f"{1 << (2 * m)} ignored sets.")


def cuts():
    # Basis change at one vertex makes the base 16 and the four differences 1,2,4,8.
    cube = list(range(16, 32))
    ranks = [len(subsets_xor(selected(cube, a))).bit_length() - 1 for a in range(65536)]
    q = [ranks[a] + ranks[65535 - a] - 5 for a in range(1, 65535)]
    assert min(q) == 1
    print(f"Vertex: {len(q)} nontrivial splits, minimum shared rank {min(q)}.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    two_triangles()
    sample = controls(2, 1)
    for word in range(1 << len(sample)):
        assert scalar(2, 1, word) == (1 in subsets_xor(selected(sample, word)))
    print(f"Scalar answer: {1 << len(sample)} input sets.")
    for order, gap in ((3, 1), (4, 1), (4, 2), (5, 3)):
        endpoints(order, gap)
    cuts()
