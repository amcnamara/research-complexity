"""One local graph and one physical address change for all 26 missed rows."""
from itertools import product
from cover import RING, ROWS, SITES, numbered
from views import c
from tiles import tile, triangles

# Offsets from tag 4. The gate arrow is mutual just on W = 0.
GATES = {
    0: ('B', [], (-2, 0)),
    1: ('B', [(-1, 1)], (-2, 0)),
    3: ('L', [(-1, 1), (0, -2)], (-2, 0)),
    4: ('T', [(1, 0)], (0, 1)),
    6: ('R', [(-2, 1)], (0, 2)),
    7: ('R', [], (0, 2)),
    8: ('T', [], (2, 0)),
    9: ('T', [(1, -2)], (2, 0)),
    11: ('R', [(0, 1)], (1, 0)),
    12: ('B', [(-2, 0), (1, -1)], (0, -2)),
    14: ('L', [(1, -1)], (0, -2)),
    15: ('L', [], (0, -2)),
    16: ('B', [], (-1, 0)),
    17: ('L', [], (0, -1)),
    18: ('R', [], (0, 1)),
    19: ('T', [], (1, 0)),
    22: ('L', [(0, -2)], (-2, 0)),
    23: ('B', [(-2, 0)], (0, -2)),
}
MOVES = {20: ('R', [(-1, 2)]), 21: ('T', [(2, -1)]),
         24: ('R', []), 25: ('T', [])}
THROUGH = {2: 'T', 5: 'L', 10: 'B', 13: 'R'}
NEGATIVE = {3, 4, 11, 12, 22, 23}
assert sorted([*GATES, *MOVES, *THROUGH]) == list(range(26))


class Family:
    def __init__(self, n, edges):
        self.n, self.f, self.edges = n, len(edges), edges
        self.ones = (1 << self.f)-1
        self.lens = (1, 1, 5, 1, n, self.f, self.f, n, self.f, 3)
        self.m = sum(self.lens)
        self.N = 1 << (self.m-1)
        self.A = 48*self.N

    def pack(self, *values):
        assert len(values) == len(self.lens)
        r = 0
        for bit, a in zip(self.lens, values):
            assert 0 <= a < 1 << bit
            r = (r << bit) + a
        return r

    def split(self, word):
        data = []
        for k in reversed(self.lens):
            data.append(word & ((1 << k)-1))
            word >>= k
        return tuple(reversed(data))

    def shore(self, x, right):
        return sum(((x >> e[right]) & 1) << i for i, e in enumerate(self.edges))

    def delta(self, x):
        return self.shore(x, False) ^ self.shore(x, True)

    def proposal(self, v, pred):
        colour, g, r, band, p, w, z, q, t, tag = self.split(v)
        offset = tag-4
        arcs = []
        # W,Z updates ignore c,g. A red vertex can have only a loop.
        if r in GATES:
            _, common, extra = GATES[r]
            arcs = common + [extra]
            if not pred and offset == extra[0]:
                w = self.delta(p)
        if r in MOVES:
            side, common = MOVES[r]
            backward = side == 'R'
            arcs = common + ([(0, 1)] if backward else [(1, 0)])
            if pred ^ backward:
                if tag in (4, 6):
                    z = self.ones
            elif tag in (5, 7):
                z = self.ones ^ w ^ self.delta(p)
        if not colour:
            if not g:
                tag = tag & ~1 if pred else tag | 1
            elif r in THROUGH:
                start = int(THROUGH[r] in 'TL')
                if not offset and band == (start ^ pred):
                    band ^= 1
            else:
                inputs = [(b, a) if pred else (a, b) for a, b in arcs]
                assert len(dict(inputs)) == len(arcs)
                tag = 4 + dict(inputs).get(offset, offset)
        return self.pack(colour, g, r, band, p, w, z, q, t, tag)

    def mutual(self, v, pred):
        w = self.proposal(v, pred)
        return w if self.proposal(w, not pred) == v else v

    def shift(self, X, Y, degree):
        # In either version every control is unchanged. All other slots
        # (including the half bit and any observed bits) are identities.
        a = list(self.split(X >> 4))
        b = list(self.split(Y >> 4))
        p, w, _, q = a[4:8]
        b[4] ^= p
        b[5] ^= w
        b[7] ^= q
        if degree == 2:
            a[8] ^= self.shore(q, False)
            b[8] ^= self.shore(q, True)
        else:
            assert degree == 3
            b[8] ^= self.delta(q)
        def restore(value, fields):
            mask = ((1 << self.m)-1) << 4
            return (value & ~mask) | (self.pack(*fields) << 4)
        return restore(X, a), restore(Y, b)

    def actual(self, i, j, k):
        a, b, o = SITES[k]
        data = {}
        def point(dx, dy):
            h, x = divmod(a+dx, 16)
            l, y = divmod(b+dy, 16)
            u, v = i+h, j+l
            if (u, v) not in data:
                assert 0 < u < 2*self.N and 0 < v < 2*self.N
                p, d = self.mutual(u, True), self.mutual(v, False)
                word = c(p, u, v-1), -c(v, d, u), -c(p, u, v), c(v, d, u-1)
                data[u, v] = tile(word, False)
            return data[u, v][x, y]
        diag = {(x, y): point(x, y) for x, y in product(range(2), repeat=2)}
        return (triangles(diag, 0, 0)[o],
                sum(point(x, y) << (2*r) for r, (x, y) in enumerate(RING)))

    def sample(self, r, x, z, degree):
        consistent = z == self.delta(x)
        right_way = True
        if r in THROUGH:
            side = THROUGH[r]
            band = int(side in 'BL')
            if degree == 2:
                left = z ^ self.shore(x, False)
                right = self.shore(x, True)
            else:
                left = self.ones if side in 'BR' else 0
                right = left ^ z ^ self.delta(x)
            i = self.pack(0, 1, r, band, 0, 0, 0, x, left, 4)
            j = self.pack(0, 1, r, band, 0, 0, 0, x, right, 4)
            assert (i == j) == consistent
            if not consistent:
                assert abs(i-j) >= 8
                right_way = (i > j) == (side in 'BR')
                assert degree == 2 or right_way
        else:
            side = (MOVES if r in MOVES else GATES)[r][0]
            i = j = self.pack(0, 1, r, 0, x, z, self.ones if r in MOVES else 0, 0, 0, 4)
        k = 'BRTL'.index(side)
        a, b, o = SITES[k]
        X, Y = self.A + 16*i + a, 1 + 16*j + b
        assert 9 <= min(X, Y) and X+Y+18 <= 128*self.N and X < 64*self.N
        U, V = self.shift(X, Y, degree)
        assert self.shift(U, V, degree) == (X, Y)
        sign, obs = self.actual(i, j, k)
        full = consistent ^ (r in NEGATIVE)
        assert sign == (1 if side in 'BT' else -1)*full, (r, x, z, sign)
        word = ((U << (self.m+6)) | V) << 1 | o
        return word, full, obs, right_way


def locality():
    # One representative edge suffices for all W,Z rows. Q,T are just copied.
    g = Family(2, [(0, 1)])
    names = [i for i in range(g.m) if not 3 <= i < 6]
    verts = [sum(1 << j for k, j in enumerate(names) if a >> k & 1)
             for a in range(1 << len(names))]
    caps = []
    s, p = ({v: g.proposal(v, pred) for v in verts} for pred in [False, True])
    assert p[0] == p[1] == 0 and s[0] == 1
    for v in verts:
        if s[v] != v and p[s[v]] == v:
            assert max(v, s[v]) < g.N
    for table in (s, p):
        dep = [set() for _ in range(g.m)]
        for v, w in table.items():
            for j in names:
                for i in numbered(w ^ table[v ^ (1 << j)]):
                    dep[i].add(j)
        caps.append(max(map(len, dep)))
        mode = {g.m-i for i in range(3, 8)}
        assert max(len(u-mode) for u in dep) <= 6
    assert max(caps) <= 11
    print('source, red side and essential supports', len(verts), caps)


def words(g, r, degree):
    obs, addrs = {}, {}
    seen = [set(), set()]
    for x, z in product(range(1 << g.n), range(1 << g.f)):
        word, full, bits, valid = g.sample(r, x, z, degree)
        addrs[x | (z << g.n)] = word
        if valid:
            seen[full].add(bits)
        obs[x, z] = (full, bits, valid)
    (zero,), (one,) = seen
    assert zero ^ one == ROWS[r], (r, numbered(zero ^ one), numbered(ROWS[r]))
    assert zero & ~ROWS[r] == one & ~ROWS[r]
    # Each varying physical address bit is one x or z bit up to a constant.
    unit = [addrs[0] ^ addrs[1 << i] for i in range(g.n+g.f)]
    assert len(set(unit)) == len(unit) and all(t.bit_count() == 1 for t in unit)
    for a, w in addrs.items():
        assert addrs[0] ^ w == sum(t for i, t in enumerate(unit) if a >> i & 1)
    return obs


def cuts(g, r, obs):
    # Every balanced vertex cut and every distribution of first edge reads.
    assert g.n == 4 and g.f == 4
    total = single = 0
    for v, e in product(range(16), repeat=2):
        if v.bit_count() != 2:
            continue
        matched = []
        for k, (u, w) in enumerate(g.edges):
            if (v >> u ^ v >> w) & 1 and all(t not in (u, w) for t in matched):
                var = u if (v >> u ^ e >> k) & 1 else w
                matched += [u, w]
                assert (v >> var ^ e >> k) & 1
        # Use every crossing edge that points away from its z first read,
        # grouping the variable ends on the same shore.
        assert len(matched) == 4
        for side in (0, 1):
            variables = {pair[side] for k, pair in enumerate(g.edges)
                         if (v >> pair[side] ^ v >> pair[1-side]) & 1
                         and (v >> pair[side] ^ e >> k) & 1}
            mask = sum(1 << p for p in variables)
            start = 12 if side == 0 and THROUGH[r] in 'TL' else 0
            family = [start | x for x in range(16) if x & ~mask == 0]

            def splice(a, b):
                return (v & a) | (~v & b), (e & g.delta(a)) | (~e & g.delta(b))
            for a, b in product(family, repeat=2):
                if a >= b:
                    continue
                yes, suffix, _ = obs[a, g.delta(a)]
                assert yes and obs[b, g.delta(b)] == (True, suffix, True)
                xy, yx = [obs[splice(u, w)] for u, w in [(a, b), (b, a)]]
                assert not xy[0] and not yx[0]
                assert any(ok and bits ^ suffix == ROWS[r] for _, bits, ok in (xy, yx))
                same = sum((bits ^ suffix) & ~ROWS[r] == 0 for _, bits, _ in (xy, yx))
                single += same == 1
                total += 1
    return total, single


if __name__ == '__main__':
    locality()
    family = Family(4, [(0, 2), (0, 3), (1, 2), (1, 3)])
    for degree in [2, 3]:
        samples = pairs = single = 0
        assert family.shift(0, 0, degree) == (0, 0)
        for r in range(26):
            obs = words(family, r, degree)
            samples += len(obs)
            if r in THROUGH and degree == 2:
                checks, one = cuts(family, r, obs)
                pairs += checks
                single += one
        print('row cap', degree, 'tested addresses', samples, 'opposite splice pairs', pairs,
              'just one could carry the common suffix', single)
