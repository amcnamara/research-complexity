"""Small physical positive circuits. See bands.md for the asymptotic claims."""
from collections import Counter
from functools import cache
from itertools import combinations, product


class Circuit:
    """Positive two-input gates, evaluated in parallel on the 256 logical words."""
    def __init__(self):
        self.nodes = {}
        self.value = [0, 2**256-1]
        for i in range(8):
            self.value.append(sum(1 << t for t in range(256) if t >> i & 1))

    def gate(self, op, a, b):
        key = op, min(a, b), max(a, b)
        if key not in self.nodes:
            self.nodes[key] = len(self.value)
            x, y = self.value[a], self.value[b]
            self.value.append(x & y if op == "a" else x | y)
        return self.nodes[key]

    def join(self, *args):
        x = 0
        for y in args:
            x = self.gate("o", x, y)
        return x

    def meet(self, *args):
        x = 1
        for y in args:
            x = self.gate("a", x, y)
        return x

    def levels(self, xs):
        a = [1]
        for x in xs:
            a = [1]+[self.join(self.meet(x, t), u) for t, u in zip(a, a[1:]+[0])]
        return a


P = 9
N = 16
blocks = [(0, 1, 2, 3), (4, 5, 6, 7)]
old_digits = [0, 1, 4, 5]


def tag(x):
    return sum(x[i] << (3-j) for j, i in enumerate(old_digits))


def target(x):
    return int(x[8] and all(sum(x[i] for i in block) >= 2 for block in blocks))


def tables(mode):
    signs = {}
    for x in product(range(2), repeat=P):
        signs.setdefault((tag(x), sum(x)), set()).add(target(x))
    h = {}
    for (p, v), sig in sorted(signs.items()):
        h[p, v] = max([0] + [z+max(int(i < p and 1 in signs[i, w] and 0 in sig),
                                  (N*v//P-N*w//P) if 1 in sig and 1 in signs[i, w] else 0)
                               for (i, w), z in h.items() if i <= p and w <= v])
    D = 1+max(z for c, z in h.items() if 0 in signs[c])
    Q = 1 << (D-1).bit_length() if mode == "grid" else 2*N

    def rank(x):
        p, v = tag(x), sum(x)
        if mode == "shift":
            return p+v//(P//(N+1)+1)
        return h[p, v] if h[p, v] < D-1 else Q-1

    # Increasing table of twice the label plus sign.
    V = [[0]*(P+1) for z in range(2*N)]
    for x in product(range(2), repeat=P):
        z, v = 2*tag(x)+target(x), sum(x)
        V[z][v] = max(V[z][v], 2*rank(x)+target(x))
    for z, row in enumerate(V):
        for v in range(P+1):
            row[v] = max(row[v], V[z-1][v] if z else 0, row[v-1] if v else 0)
    for x in product(range(2), repeat=P):
        assert V[2*tag(x)+target(x)][sum(x)] == 2*rank(x)+target(x)
    return rank, Q, V


def exercise(mode, prune):
    rank, Q, V = tables(mode)
    c = Circuit()
    A, O, value = c.meet, c.join, c.value
    logical = tuple(range(2, 10))
    # An idempotent thinning preserving successful rows, possibly losing exterior.
    ext = O(*logical[:4]) if prune else 1
    live = c.levels(logical[4:])[2] if prune else 1
    word = logical[:4] + tuple(A(live, i) for i in logical[4:]) + (ext,)
    xs = [tuple(value[i] >> t & 1 for i in word) for t in range(256)]
    signs = [target(x) for x in xs]
    labels = [rank(x) for x in xs]
    stats = Counter()
    for t, x in enumerate(xs):
        assert signs[t] == target(tuple(t >> i & 1 for i in range(8))+(1,))
        stats["exterior_lost"] += 1-x[8]
        stats["positive_top"] += signs[t]*(labels[t] == Q-1)

    @cache
    def cut(s, b, odd=True):
        # A monotone implementation of a tag query in this toy circuit.
        y = tuple(1 if i in s else w for i, w in enumerate(word))
        sign = A(y[8], *(c.levels(y[k:k+4])[2] for k in (0, 4)))
        pop = c.levels(y)+[0]
        z = [y[i] for i in old_digits]+[sign]
        terms = []
        for j, row in enumerate(V):
            a = next((v for v, num in enumerate(row) if num >= 2*b+int(odd)), P+1)
            terms.append(A(pop[a], *(w for i, w in enumerate(z) if j >> (4-i) & 1)))
        return O(*terms)

    def signed(t, n):
        # Shannon expansion. Even a true output can depend on a missing literal.
        return O(*(A(*(t[i] if b else n[i] for i, b in enumerate(bits)))
                   for bits in product((0, 1), repeat=4) if sum(bits) >= 2))

    def flag(b, depth, odd=True):
        @cache
        def local(block, s):
            if len(s) == depth:
                return cut(s, b if odd else b+1, odd)
            t = [1 if i in s else word[i] for i in block]
            n = [0 if i in s else local(block, s | {i}) for i in block]
            return signed(t, n)
        out = A(ext, *(local(block, frozenset()) for block in blocks))
        stats["calls"] += local.cache_info().misses
        stats["reuses"] += local.cache_info().hits
        return out

    empty = frozenset()
    for depth in (1, 2, 3):
        rise = depth*N//P if mode == "grid" else depth//(P//(N+1)+1)
        for b in range(Q):
            F = flag(b, depth)
            strict = flag(b, depth, False) if b == Q-1 else None
            for a in range(max(b-rise, 0), b+1):
                y = A(ext, cut(empty, a), O(cut(empty, b), F))
                for t, x in enumerate(xs):
                    f, label = signs[t], labels[t]
                    if a <= label <= b and (value[ext] >> t & 1):
                        assert value[F] >> t & 1 == f
                        stats["inside"] += 1
                        if strict is not None:
                            stats["strict_fails"] += (value[strict] >> t & 1) != f
                    expected = x[8] and (b < label or (a <= label and f))
                    assert value[y] >> t & 1 == expected
                    stats["cuts"] += 1
                for block in blocks:
                    for subset in combinations(block, depth):
                        for t, x in enumerate(xs):
                            if not (signs[t] and a <= labels[t] <= b):
                                continue
                            if any(x[i] for i in subset):
                                continue
                            xp = tuple(int(x[i] or i in subset) for i in range(P))
                            assert rank(xp) >= b and target(xp)
                            stats["ties"] += rank(xp) == b
    assert stats["reuses"] and stats["ties"]
    print(mode, prune, len(c.nodes), dict(stats))


if __name__ == "__main__":
    for name, pruned in product(("grid", "shift"), (False, True)):
        exercise(name, pruned)
