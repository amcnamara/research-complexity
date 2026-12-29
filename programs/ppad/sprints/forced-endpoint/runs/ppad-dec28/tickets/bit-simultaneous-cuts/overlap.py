"""Small replay of the designated low pins and message fields in overlap.md."""
from itertools import combinations, product
from math import isqrt


def gates(x, q, selected, p, u):
    # Column r is the offset in the first name of payload row r.
    # The positive literal masks in the order game and the odd masks
    # in the pair game have the same representation in these positions.
    mask_base = 1 << (p + 1)
    names = [mask_base + sum(((letter >> r) & 1) << j
                             for j, letter in enumerate(x)) for r in range(u)]
    raw = tuple((names[r] >> j) & 1 for j in range(p) for r in range(u))
    g = tuple(d ^ q for d in raw)
    h = tuple(v & int(i in selected) for i, v in enumerate(g))
    return raw, g, h


def orient(x, q, p, u):
    raw, g, h = gates(x, q, range(p * u), p, u)
    assert g == h
    sent = tuple(sum(h[j * u + r] << r for r in range(u)) for j in range(p))
    assert sent == tuple(w ^ (q * ((1 << u) - 1)) for w in x)
    return raw, g, sent


class Variation:
    """Two legal runs per comparison. The only earlier return is q."""
    def __init__(self, size):
        self.by_x = {}
        self.by_y = {}
        self.size = size

    def add(self, raw, g, y, q):
        word = sum(v << i for i, v in enumerate(g))
        for table, key in ((self.by_x, raw), (self.by_y, (y, q))):
            old, changes = table.get(key, (word, 0))
            table[key] = old, changes | (old ^ word)

    def check(self):
        for table in (self.by_x, self.by_y):
            changed = 0
            for _, changes in table.values():
                changed |= changes
            assert changed == (1 << self.size) - 1


def order(p=3, u=2):
    size = 1 << u
    jump = isqrt(p - 1) + 1
    samples = tuple(range(0, p, jump))
    seen = Variation(p * u)
    counts = [0] * (p + 1)
    for bits in product((0, 1), repeat=p):
        sigma = sorted(range(p), key=lambda j: -bits[j])
        for x in product(range(1, size), repeat=p):
            xx = tuple(x[i] for i in sigma)
            for y in product(range(size), repeat=p):
                eq = tuple(a == b for a, b in zip(xx, y))
                if any(not a and b for a, b in zip(eq, eq[1:])):
                    continue
                counts[sum(eq)] += 1
                q = y[0] & 1
                raw, g, oriented = orient(x, q, p, u)
                seen.add(raw, g, (bits, y), q)
                # The receiver of the samples sees just q, sigma and
                # the oriented sample values in addition to its own x.
                samples_y = {i: y[i] ^ (q * (size - 1)) for i in samples}
                lo, hi = -1, p
                for i in samples:
                    if oriented[sigma[i]] == samples_y[i]:
                        lo = i
                    else:
                        hi = i
                        break
                reply = tuple(oriented[sigma[i]] for i in range(lo + 1, hi))
                assert len(reply) < jump
                boundary = lo + 1 + sum(
                    w == (y[i] ^ (q * (size - 1)))
                    for i, w in enumerate(reply, lo + 1))
                assert boundary == sum(eq)
    seen.check()
    return counts


def pairs(p=3, u=3):
    seen = Variation(p * u)
    counts = [0, 0]

    def same(w, a, b):
        return ((w >> a) ^ (w >> b)) & 1 == 0

    for x in product(range(1 << u), repeat=p):
        for i in range(p):
            q = (i + 1) & 1
            raw, g, letters = orient(x, q, p, u)
            eligible = [(a, b) for a, b in combinations(range(u), 2)
                        if all(same(w, a, b) for w in x[:i])]
            for test in [None] + eligible:
                seen.add(raw, g, (i, x[:i], test), q)
                answer = test is None or same(letters[i], *test)
                assert answer == (test is None or same(x[i], *test))
                counts[int(answer)] += 1
    seen.check()
    return counts


def restrictions(p=3, u=2):
    cases = 0
    for q in (0, 1):
        for x in product(range(1 << u), repeat=p):
            for mask in range(1 << (p * u)):
                killed = {i for i in range(p * u) if (mask >> i) & 1}
                keep = set(range(p * u)) - killed
                raw, _, _ = gates(x, q, keep, p, u)
                changed = tuple(sum((q if j * u + r in killed else raw[j * u + r]) << r
                                    for r in range(u)) for j in range(p))
                _, g, h = gates(changed, q, keep, p, u)
                assert all(g[i] == h[i] == 0 for i in killed)
                assert all((h[i] ^ q) == raw[i] for i in keep)
                cases += 1
    return cases


if __name__ == "__main__":
    print("Order by boundary", order())
    print("Pair by output", pairs())
    print("Restrictions", restrictions())
