"""Finite structural replay. All small affine relations are explicit truth tables."""
from functools import cache
from itertools import combinations, product
from math import comb

def spaces(n):
    start = frozenset([0])
    seen, stack = {start}, [start]
    while stack:
        k = stack.pop()
        yield k
        for x in range(1 << n):
            if x in k:
                continue
            extended = k | {x ^ y for y in k}
            if extended not in seen:
                seen.add(extended)
                stack.append(extended)


def cosets(n, k):
    other = set(range(1 << n))
    while other:
        a = min(other)
        q = frozenset(a ^ w for w in k)
        yield q
        other -= q


def submasks(s):
    t = s
    while t:
        yield t
        t = (t - 1) & s
    yield 0


def at(n, s):
    return tuple(i for i in range(n) if (s >> i) & 1)


def law_test(n):
    laws = edges = 0
    for k in spaces(n):
        laws += 1
        supports = 0
        for w in k:
            supports |= w
        for s in range(1 << n):
            options = [s ^ w for w in k if w & s == w]
            necessary = s
            for w in options:
                necessary &= w
            assert (necessary == s) == (len(options) == 1)
            if s == (1 << n) - 1:
                assert necessary == s ^ supports
            for i in at(n, s):
                closed = s ^ (1 << i)
                assert bool(necessary >> i & 1) == (not any((s ^ t) in k for t in submasks(closed)))
                # Both fixed endpoints, in the quotient enlarged by a spare bit.
                assert any(t in k for t in submasks(closed))
                assert not any((1 << n) ^ t in k for t in submasks(closed))
                edges += 1
    return laws, edges


def allowed(word, flags, positions):
    return all(flags[i] & (1 << (word >> i & 1)) for i in positions)


def reduced(q, x, tests):
    n = len(x)
    y = list(x)
    for _ in range(2*n + 1):
        z = y.copy()
        for test in tests:
            support = dict.fromkeys(test, 0)
            for w in q:
                if allowed(w, y, test):
                    for i in test:
                        support[i] |= 1 << (w >> i & 1)
            for i in test:
                z[i] &= support[i]
        if z == y:
            return tuple(z)
        y = z
    raise AssertionError("nonstationary")


def local_test(n):
    tests = [c for k in range(1, 4) for c in combinations(range(n), k)]
    full = (1 << n) - 1
    count = checks = 0
    for k in spaces(n):
        valid = [m for m in range(full + 1) if all(w == 0 or w & m for w in k)]
        for q in cosets(n, k):
            for x in product(range(1, 4), repeat=n):
                y = reduced(q, x, tests)
                hit = {w for w in q if allowed(w, x, range(n))}
                assert hit == {w for w in q if allowed(w, y, range(n))}
                mask = sum(1 << i for i in range(n) if y[i] == 3)
                for c in tests:
                    unknown = [i for i in c if (mask >> i) & 1]
                    if len(unknown) == 1 and all(y):
                        bits = sum(1 << i for i in c)
                        assert any(w & bits == 1 << unknown[0] for w in k)
                opens = sum(1 << i for i in range(n) if x[i] == 3)
                for m in valid:
                    if m & opens:
                        continue
                    pts = [w for w in q if allowed(w, x, at(n, m))]
                    assert len(pts) <= 1
                    assert bool(hit) == (bool(pts) and allowed(pts[0], x, at(n, full ^ m)))
                    checks += 1
                count += 1
    return count, checks


def skeleton(n, g, b):
    """Share every union once, retain all terminals at b bins."""
    parts = [sum(1 << i for i in range(j, n, g)) for j in range(g)]
    nodes = {}
    while len(parts) < b:
        c = max(parts, key=int.bit_count)
        parts.remove(c)
        left = sum(1 << i for i in at(n, c)[::2])
        right = c ^ left
        assert right
        for rest in combinations(parts, g-1):
            bins = rest + (left, right)
            u = sum(bins)
            assert u not in nodes
            nodes[u] = bins
        parts.extend([left, right])
    terminals = {sum(c) for c in combinations(parts, g)}
    assert all(u ^ c in nodes or u ^ c in terminals for u, bins in nodes.items() for c in bins)
    assert len(nodes) == comb(b-1, g)
    return nodes, terminals


def one_window(n, q, x, g, tree, cutoff, offset, mode):
    """Two bits packed in an integer. Lower bit has place value 1, upper 2."""
    nodes, terminals = tree
    full = (1 << n) - 1
    opens = sum(1 << i for i in range(n) if x[i] == 3)
    r = opens.bit_count()
    weights = {m: (opens & m).bit_count() for m in range(1 << n)}
    target = any(allowed(w, x, range(n)) for w in q)
    proj = {u: {w & u for w in q if allowed(w, x, at(n, full ^ u))} for u in terminals}
    overflow = any(len(v) > cutoff for v in proj.values())

    @cache
    def answer(u, t, a):
        if not (0 <= t <= u.bit_count()):
            return 0
        if u in terminals:
            e = a - t
            actual = weights[full ^ u]
            if actual != e:
                # Extreme untrusted values, or the increasing exterior clip.
                return 3 * (actual > e) if mode == "clip" else mode
            if len(proj[u]) > cutoff:
                return 2
            return 3 * any(allowed(w, x, at(n, u)) for w in proj[u])
        bins = nodes[u]
        scores = [0, 0]
        for c in bins:
            p = [0, 0]
            for j in range(min(t, weights[c])+1):
                child = answer(u ^ c, t-j, a)
                for i in (0, 1):
                    if child & (1 << i):
                        p[i] = j+1
            for i in (0, 1):
                scores[i] += p[i]
        return sum(1 << i for i in (0, 1) if scores[i] >= t+g+1)

    result = 0
    low = max(0, ((offset+r)//(g+1))*(g+1)-offset)
    for a in range(low, r+1):
        result |= answer(full, a, a)
    assert result != 1
    if result != 2:
        assert result == 3 * target
    if not overflow:
        assert result == 3 * target
    return result, overflow


def window_test():
    n = 6
    examples = [(), (0,), (1, 62), (0, 21, 42, 63), tuple(range(1 << n)),
                tuple(x for x in range(1 << n) if x.bit_count() % 2),
                tuple(x | (x << 3) for x in range(8))]
    counts = [0, 0, 0, 0]
    for g, b in [(1, 3), (2, 4), (3, 5)]:
        tree = skeleton(n, g, b)
        for q in examples:
            for cap in (1, 4):
                reports = {}
                for x in product((1, 2, 3), repeat=n):
                    mask = sum(int(z) << (2*i) for i, z in enumerate(x))
                    r = x.count(3)
                    offset = len(q) % (g+1)
                    vals = [one_window(n, q, x, g, tree, cap, offset, mode)
                            for mode in (0, "clip", 3)]
                    lo, real, hi = [v[0] for v in vals]
                    assert lo | real == real and hi | real == hi
                    for result, overflow in vals:
                        counts[0] += 1
                        counts[1] += overflow
                        counts[2] += result == 2
                    padded = (1 << (2*n)) - 1
                    shown = mask if real == 2 else (padded if real == 3 else 0)
                    reports[x] = ((r+offset)//(g+1), real | (shown << 2))
                for x, (w0, rep) in reports.items():
                    for i in range(n):
                        if x[i] != 3:
                            w1, next_rep = reports[x[:i]+(3,)+x[i+1:]]
                            assert w0 < w1 or (w0 == w1 and rep | next_rep == next_rep)
                            counts[3] += 1
    return counts


def selector_test():
    totals = flags = 0
    for n in range(1, 10):
        for row in product((0, 1), repeat=n):
            weight = sum(row)
            for x in row:
                assert (weight-x >= weight) == (x == 0)
            totals += 1
    for n in range(1, 75):
        for t in (1, 2, 4, 8, 16):
            for u in range(n):
                q = u // t
                for truth, a, h, fake in product((False, True), repeat=4):
                    if a > truth or truth > h:
                        continue
                    fine = sum(a or (h and u >= q*t+i) for i in range(1, t))
                    if a == h:
                        assert fine == (t-1)*truth
                    else:
                        assert q*t+fine == u
                    fallback = truth if q*t+fine == u else fake
                    assert (a or (h and fallback)) == truth
                    flags += 1
    return totals, flags


def growth():
    checks = 0
    for ell in (256, 512, 1024, 2048, 4096, 8192, 16384):
        v = 1 << (ell-4)
        windows = v//ell + 1
        for i in range((ell-1).bit_length()+1):
            lo = max((v >> i), v//ell+1)
            hi = v if not i else (v >> (i-1))-1
            g = ell//(8*(i+12))
            b = (1 << (i+7))*g
            assert g >= 1 and b < v
            assert 32*3*g*v <= lo*b
            assert comb(b, g)**8 <= 1 << ell
            windows += max(0, (hi-lo+1+g)//(g+1))
            checks += 1
        assert ell*windows <= 256*v
    return checks


if __name__ == "__main__":
    print("spaces and moving edges", law_test(5))
    print("triples and clean tests", local_test(4))
    print("windows, overflows, disagreements and clipped edges", window_test())
    print("sign rows and fine searches", selector_test())
    print("dyadic bounds", growth())
