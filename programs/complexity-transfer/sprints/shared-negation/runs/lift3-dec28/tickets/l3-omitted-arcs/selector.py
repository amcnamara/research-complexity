"""Price the raw unary table, prescribed NOT paths, flags and ordered bins."""
from itertools import combinations, product
from variation import forbidden, matchings


def digits(i, k):
    return tuple((i >> h) & 1 for h in reversed(range(k)))


class Gates:
    def __init__(self, P):
        self.P = P
        # Evaluate on the increasing raw chain. Track order and direct ancestors
        # separately, even on constant gates. Position n represents weight n.
        self.top = (1 << (P+1))-1
        self.ops = []
        self.not_count = 0

    def binary(self, op, a, b):
        self.ops.append(op)
        value = a[0] & b[0] if op == "and" else a[0] | b[0]
        return value, (a[1] | b[1])

    def invert(self, a):
        j = self.not_count
        self.not_count += 1
        self.ops.append("not")
        return self.top ^ a[0], frozenset([j])

    def table(self):
        row = [(self.top, frozenset())]
        zero = (0, frozenset())
        for h in range(1, self.P+1):
            bit = (self.top & (-1 << h), frozenset())
            last = row + [zero]
            row = [row[0]] + [self.binary("or", last[j],
                                          self.binary("and", last[j-1], bit))
                              for j in range(1, h+1)]
        assert len(self.ops) == self.P*(self.P+1)
        return row


def realize(P, g, words, missing, exact=False):
    assert len(words) == P//g+1 and words == sorted(set(words))
    k = len(words[0])
    gates = Gates(P)
    table = gates.table()
    count = len(gates.ops)
    negative, positive = [], []
    for j in range(k):
        active = (0, frozenset())
        for b, w in enumerate(words):
            if w[j]:
                term = table[g*b]
                for i in range(j):
                    if not w[i] and (i, j) not in missing:
                        term = gates.binary("and", term, negative[i])
                active = gates.binary("or", active, term)
        allowed = {i for i in range(j) if (i, j) not in missing}
        assert active[1] <= allowed
        if exact:
            assert active[1] == allowed and 0 < active[0] < gates.top
        positive.append(active)
        negative.append(gates.invert(active))
    D = len(words)
    assert gates.not_count == k
    assert len(gates.ops)-count <= k*D*(k+1)+k
    flags = []
    for w in words:
        flag = table[0]
        for j in range(k):
            flag = gates.binary("and", flag, (positive if w[j] else negative)[j])
        flags.append(flag)
    prefix = [flags[0]]
    for flag in flags[1:]:
        prefix.append(gates.binary("or", prefix[-1], flag))
    for x in range(P+1):
        d = x//g
        assert tuple(bit >> x & 1 for bit, _ in positive) == words[d]
        assert [i for i, (v, _) in enumerate(flags) if v >> x & 1] == [d]
        for h in range(1, P+1):
            assert (prefix[(P-h)//g][0] >> x & 1) == (h <= P-g*d)
    return len(gates.ops)


def small_lists():
    trials = 0
    for pairs in matchings([8, 4, 2, 1]):
        omit = {(4-i.bit_length(), 4-j.bit_length()) for i, j in pairs}
        for seq in combinations(range(16), 4):
            if any(forbidden(x, y, pairs) for x, y in combinations(seq, 2)):
                continue
            # Last leaf a singleton for 9 and a partial bin otherwise.
            for P in (9, 10, 11):
                realize(P, 3, [digits(x, 4) for x in seq], omit)
                trials += 1
    print("four-word selectors with singleton or short last bin", trials)


def layer(r):
    W = r*(r+1)//2
    return [u for u in product((0, 1), repeat=r)
            if sum((i+1)*bit for i, bit in enumerate(u)) == W//2]


def sample():
    r = 10
    us = layer(r)
    for i, j in combinations(range(r), 2):
        assert len({(w[i], w[j]) for w in us}) == 4
    for x, y in combinations(us, 2):
        assert sum(a < b for a, b in zip(x, y)) >= 2
    corners = sorted(set([(1,)*r, (0,)*r] +
                         [tuple(int(i == j) for i in range(r)) for j in range(r)]))
    words = sorted({w + (b,)*r for w in us for b in (0, 1)} |
                   {w + v for w in (us[0], us[-1]) for v in corners})
    P, g = len(words)*5-2, 5
    for shift in (0, 3, 9, -1):
        omit = {(i, r+((i+shift) % r if shift >= 0 else r-1-i)) for i in range(r)}
        size = realize(P, g, words, omit, True)
        print("exact matching, shift, bins, weights, gates through decoder and prefixes",
              r, shift, len(words), P+1, size)


if __name__ == "__main__":
    small_lists()
    sample()
