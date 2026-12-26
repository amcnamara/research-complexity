"""Exhaust small positive branch pairs. No search over circuit descriptions."""

from itertools import combinations, product


def edges(n):
    return [(x, x | (1 << i)) for x in range(1 << n)
            for i in range(n) if not (x >> i) & 1]


def positive(n):
    es = edges(n)
    return [f for f in product(range(2), repeat=1 << n)
            if all(f[x] <= f[y] for x, y in es)]


def sources(n, guards):
    pos, es = positive(n), edges(n)
    for g, a, b in product(guards, pos, pos):
        if not all(u <= v for u, v in zip(a, b)):
            continue
        f = tuple(a[x] if g[x] else b[x] for x in range(1 << n))
        if all(f[x] <= f[y] for x, y in es):
            yield g, a, b, f


def weights(w):
    return [sum(v for i, v in enumerate(w) if x >> i & 1) for x in range(1 << len(w))]


def covers():
    n, w = 3, (1, 2, 1)
    domain, score = range(1 << n), weights(w)
    total = repairs = needed = 0
    for g, a, b, f in sources(n, positive(n)):
        for cut in range(1, 1 + sum(w)):
            t = [k >= cut for k in score]
            live = [x for x in domain if not a[x] and b[x]]
            ones = [x for x in live if g[x] and not t[x]]
            zeros = [x for x in live if not g[x] and t[x]]
            low = tuple(int(a[x] or any(b[x & v] for v in zeros)) for x in domain)
            up = tuple(int(b[x] and all(a[x | u] for u in ones)) for x in domain)
            assert all(a[x] <= low[x] <= f[x] <= up[x] <= b[x] for x in domain)
            assert all((low[x] if t[x] else up[x]) == f[x] for x in domain)
            total += 1
            if ones or zeros:
                repairs += 1
                assert any((a[x] if t[x] else b[x]) != f[x] for x in domain)
            needed += bool(ones and zeros)
            yield cut, low, up, f
    print("Mask cases, changes, both lists needed", total, repairs, needed)


def lift():
    # Blocks of sizes 1, 2, 1 with four independent padding bits.
    blocks = (1, 6, 8)
    words = range(256)
    lo = [sum(1 << i for i, b in enumerate(blocks) if (z & b) == b) for z in words]
    hi = [sum(1 << i for i, b in enumerate(blocks) if z & b) for z in words]
    pad = [(z >> 4).bit_count() for z in words]
    maj = [z.bit_count() >= 4 for z in words]
    es = edges(8)
    changed = wrong = count = 0
    seen = set(covers())
    for cut, a, b, f in seen:
        target = 4 - cut
        def table(upper):
            return [int(pad[z] > target or
                        (pad[z] == target and
                         (a[upper[z]] or (b[lo[z]] and not maj[z]))))
                    for z in words]
        out = table(hi)
        assert all(out[x] <= out[y] for x, y in es)
        for x, fx in enumerate(f):
            code = sum(b for i, b in enumerate(blocks) if x >> i & 1) | (((1 << target)-1) << 4)
            assert lo[code] == hi[code] == x and out[code] == fx
        other = table(lo)
        changed += out != other
        wrong += any(other[x] > other[y] for x, y in es)
        count += len(words)
    assert wrong > 0
    print("Distinct lifts, independent inputs, changed by low-only, failed monotonicity",
          len(seen), count, changed, wrong)


def comparator():
    for d in (1, 2):
        n = 2*d
        g = [int(a >= (1 << d)-1) for a in weights([1 << (i//2) for i in range(n)])]
        count = 0
        for _, a, b, f in sources(n, [g]):
            for x, fx in enumerate(f):
                allowed = True
                y = a[x]
                for i in reversed(range(d)):
                    block = 3 << (2*i)
                    y |= allowed & b[x & ~block]
                    allowed &= a[x | block]
                assert y == fx
                count += 1
        print("Ordered-pair guard, bits and inputs across legal branches", n, count)


def exceptions():
    # Minimal winners in groups 0,1 or 2,3. Maximal losers fail one in each pair.
    groups = [set(range(5*i, 5*i+5)) for i in range(4)]
    minimal = [[frozenset(v) for v in combinations(g, 3)] for g in groups]
    wins = [[a | b for a, b in product(minimal[i], minimal[i+1])] for i in [0, 2]]
    losses = [[set(range(20)) - (a | b) for a, b in product(minimal[i], minimal[j])]
              for i, j in [(1, 3), (0, 2)]]
    assert all(len(c) > 20 for c in wins + losses)
    assert all(a.isdisjoint(b) for a, b in product(*wins))
    assert all(len(a | b) == 20 for a, b in product(*losses))
    print("Four trade classes", [len(c) for c in wins + losses])


if __name__ == "__main__":
    lift()
    comparator()
    exceptions()
