"""Build locality-two records for a short public list of time patterns."""
from collections import Counter
from itertools import product


def gate(source, table):
    assert len(set(source)) == len(source) <= 2
    assert len(table) == 1 << len(source)
    return tuple(source), tuple(map(int, table))


ZERO = gate([], "0")


def value(g, x):
    src, table = g
    t = 0
    for i in src:
        t = t*2+((x >> i) & 1)
    return table[t]


def apply(records, x):
    return sum(value(g, x) << i for i, g in enumerate(records))


def roundtrip(G):
    m = len(G)
    w = m.bit_length()
    parts = []
    for src, table in G:
        parts.append(f"{len(src):02b}")
        parts.extend(f"{i+1:0{w}b}" for i in src + (-1,)*(2-len(src)))
        parts.append("".join(map(str, table)).ljust(4, "0"))
    bits = "".join(parts)
    stride = 6+2*w
    assert len(bits) == m*stride
    out = []
    for offset in range(0, len(bits), stride):
        raw = bits[offset:offset+stride]
        a = int(raw[:2], 2)
        names = (int(raw[2:2+w], 2)-1, int(raw[2+w:2+2*w], 2)-1)
        assert a <= 2 and all(0 <= i < m for i in names[:a])
        assert all(i == -1 for i in names[a:]) and not int("0"+raw[stride-4+2**a:], 2)
        out.append(gate(names[:a], raw[-4:][:2**a]))
    assert out == G
    return out


class Bank:
    def __init__(self, patterns, n, pad):
        self.p, self.n, self.D = len(patterns[0]), n, len(patterns)
        self.patterns = patterns
        assert all(len(x) == self.p for x in patterns)
        T = 2*self.p+1
        self.d = (T-1).bit_length()
        self.first = 1+self.d
        self.last = self.first+2*self.p
        self.L = self.last+self.d
        # Distinct keys get distinct public subtrees even for equal masks.
        masks = {"colour": {self.first+2*j for j in range(1, self.p+1, 2)}}
        for k, w in enumerate(patterns):
            for h in range(2):
                for phase in range(3):
                    masks[k, h, phase] = {self.first+2*j+phase for j, v in enumerate(w)
                                          if (v == h) != (phase == 1)}
        self.labels = {}
        self.children = {}

        def tree(key, l, r, depth):
            assert depth <= self.d
            for delta in range(-depth, depth+1):
                self.labels[key, l, r, delta] = len(self.labels)
            if r-l > 1:
                mid = (l+r)//2
                self.children[l, r] = mid
                tree(key, l, mid, depth+1)
                tree(key, mid, r, depth+1)

        for key in masks:
            tree(key, self.first, self.last+1, 0)
        self.masks = masks
        self.controls = len(self.labels)
        assert self.controls <= len(masks)*(2*T-1)*(2*self.d+1)
        self.clock = list(range(self.controls, self.controls+self.L))
        self.base = self.controls+self.L
        self.m = self.base+4*n+2+pad
        self.slots = [(self.base+2*i, self.base+2*i+1) for i in range(2*n+1)]
        self.canon = []
        for t in range(self.L+1):
            x = sum(1 << i for i in self.clock[:t])
            x += sum(1 << i for (key, l, r, s), i in self.labels.items()
                     if l <= t-s < r and t-s in masks[key])
            self.canon.append(x)
        assert self.canon[0] == 0
        self.public = [self.build(False), self.build(True)]

    def build(self, succ):
        out = [ZERO]*self.m
        clock = self.clock
        if succ:
            out[clock[0]] = gate([], "1")
            out[clock[1]] = gate([clock[0]], "01")
            for i in range(2, self.L):
                out[clock[i]] = gate([clock[i-1], clock[i-2]], "0001")
        else:
            for i in range(self.L-1):
                out[clock[i]] = gate([clock[i+1]], "01")
        for (key, l, r, s), i in self.labels.items():
            if r-l > 1:
                mid = self.children[l, r]
                sh = s-1 if succ else s+1
                p = self.labels[key, l, mid, sh]
                q = self.labels[key, mid, r, sh]
                assert p > i and q > i
                out[i] = gate([p, q], "0111")
            elif l in self.masks[key]:
                j = l+s
                assert 1 <= j <= self.L
                if succ:
                    out[i] = (gate([clock[0]], "10") if j == 1 else
                              gate([clock[j-2], clock[j-1]], "0010"))
                elif j < self.L:
                    out[i] = (gate([clock[j]], "01") if j == self.L-1 else
                              gate([clock[j], clock[j+1]], "0010"))
        z, w = self.slots[-1]
        if succ:
            out[w] = gate([clock[self.last-1], z], "0010")
        else:
            out[z] = gate([clock[self.last], w], "0001")
        return out

    def make(self, letters, succ):
        def name(key):
            return self.labels[key, self.first, self.last+1, 0]

        out = self.public[succ].copy()
        for k, (z, w) in enumerate(self.slots[:-1]):
            i, h = divmod(k, 2)
            out[z] = gate([name((letters[i], h, 1)), w], "0001")
            out[w] = gate([name((letters[i], h, 0 if succ else 2)), z], "0010")
        return roundtrip(out)

    def public_check(self):
        P, S = self.public
        mask = (1 << self.base)-1
        for x, y in zip(self.canon, self.canon[1:]):
            assert apply(S, x) & mask == y
            assert apply(P, y) & mask == x
        assert apply(P, 0) == 0
        for G in (P, S):
            for i in self.clock:
                assert set(G[i][0]).issubset(self.clock)
            for i in range(self.controls):
                assert all(i < v < self.base for v in G[i][0])
        # Exhaust the short clocks separately, without enumerating the bank.
        if self.L <= 15:
            seen = set()
            for a in range(1 << self.L):
                b = apply(S[self.controls:self.base], a << self.controls)
                if a == apply(P[self.controls:self.base], b << self.controls):
                    seen.add((a,b))
            assert seen == {(2**t-1, 2**(t+1)-1) for t in range(self.L)}

    def actual(self, S, P):
        edges = set()
        for x, y in zip(self.canon, self.canon[1:]):
            ok = True
            for z, w in self.slots:
                valid = []
                for k in range(4):
                    u = x | k << z
                    v = y | value(S[z], u) << z | value(S[w], u) << w
                    if u == (x | value(P[z], v) << z | value(P[w], v) << w):
                        valid.append((u,v))
                assert len(valid) <= 1
                if valid:
                    x, y = valid[0]
                else:
                    ok = False
            if ok:
                edges.add((x,y))
        return edges

    def predicted(self, X, Y):
        edges = {(self.canon[k], self.canon[k+1]) for k in range(self.first)}
        for j in range(self.p):
            x = [self.patterns[l][j] for l in X]
            if x == [self.patterns[l][j] for l in Y]:
                k = self.first+2*j
                u = self.canon[k+1] | sum(1 << self.slots[2*i+h][1] for i, h in enumerate(x))
                edges.update([(self.canon[k], u), (u, self.canon[k+2])])
        return edges


def test(patterns, n, pad):
    g = Bank(patterns, n, pad)
    g.public_check()
    maps = []
    for succ in (False, True):
        fam = {v: g.make(v, succ) for v in product(range(g.D), repeat=n)}
        assert len(set(map(tuple, fam.values()))) == len(fam)
        assert len({tuple((len(names), tab) for names, tab in G) for G in fam.values()}) == 1
        for G in fam.values():
            for z,w in g.slots:
                for j in (z,w):
                    assert all(i < g.base or i in (z,w) for i in G[j][0])
            assert G[g.base+4*n+2:] == [ZERO]*pad
        maps.append(fam)
    P, S = maps
    counter = Counter()
    for X,Y in product(S,P):
        head = apply(S[X], 0)
        assert head and not apply(P[Y], head) and not apply(P[Y], 0)
        edges = g.actual(S[X], P[Y])
        assert edges == g.predicted(X,Y)
        others = ({x for x,y in edges} ^ {y for x,y in edges}) - {0}
        bits = [True]+[all(patterns[x][j] == patterns[y][j] for x,y in zip(X,Y))
                       for j in range(g.p)]+[False]
        changes = [j for j in range(g.p+1) if bits[j] != bits[j+1]]
        assert others == {g.canon[g.first+2*j] for j in changes}
        assert {v & 1 for v in others} == {j%2 for j in changes}
        counter["prefix" if len(changes)==1 else
                "common" if len({v & 1 for v in others})==1 else "mixed"] += 1
    print(g.p, g.D, n, pad, g.m, dict(counter))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for p in (1, 2, 3, 4):
        test(list(product(range(2), repeat=p)), 2 if p==2 else 1, p-1)
    test([(0,0,0,0,0,0), (1,1,0,0,1,1), (0,1,1,0,1,0)], 2, 2)
