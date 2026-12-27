"""Scalar interfaces for staged and raw tests. Replay with arbitrary answers."""
from itertools import product
from random import Random
from gates import Net, compare, parallelize


def staged(c):
    """Positive gates alone. External bits in order are complements of the index."""
    k = len(c.negs)
    d = Net(c.n+k)
    image = c.inputs()
    low, high = 0, 1
    tests = []
    for op, x, y in c.ops:
        p = image[x]
        if op != "~":
            image.append(d.put(op, p, image[y]))
            continue
        z = c.n+2+len(tests)
        test = d.put("|", low, d.put("&", high, p))
        tests.append(test)
        low = d.put("|", low, d.put("&", test, z))
        high = d.put("|", test, d.put("&", high, z))
        image.append(z)
    ans = d.put("|", low, d.put("&", high, image[-1]))
    assert d.binary() == c.binary()+6*k+2 and not d.negs
    return d, tests, ans


def legal(dec, tests, val):
    """Every adjacent index imposes only the two indicated constraints."""
    if val:
        return dec[0] and all(not t or dec[i+1] for i, t in enumerate(tests))
    return not dec[-1] and all(t or not dec[i] for i, t in enumerate(tests))


def choose(tests):
    lo, hi = 0, len(tests)
    while lo < hi:
        mid = (lo+hi+1)//2
        if tests[mid-1]:
            lo = mid
        else:
            hi = mid-1
    return lo


def external(index, k):
    return sum((1-(index >> (k-i-1) & 1)) << i for i in range(k))


def staged_replay():
    rng = Random(40712)
    calls = rights = 0
    for k in range(1, 7):
        for _ in range(5):
            c = Net(5)
            last = 2
            for _ in range(k):
                for _ in range(5):
                    last = c.put(rng.choice(["&", "|"]), last,
                                 rng.randrange(2, len(c.deps)))
                last = c.put("~", last)
            c.put("|", last, rng.randrange(2, len(c.deps)))
            d, tests, ans = staged(c)
            m = (1 << k)-1
            old = c.evaluate(range(32))
            vals = d.evaluate([x | external(j, k) << c.n
                               for j in range(m+1) for x in range(32)])
            for x in range(32):
                def at(w, j):
                    return vals[w] >> (j*32+x) & 1
                rank = sum((1-(old[h] >> x & 1)) << (k-i-1)
                           for i, h in enumerate(c.negs))
                y = old[-1] >> x & 1
                dec = [at(ans, j) for j in range(m+1)]
                assert dec == [int(j < rank or (j == rank and y)) for j in range(m+1)]
                for i in range(k):
                    for j in range(m+1):
                        cut = (((j >> (k-i)) << 1)+1) << (k-i-1)
                        assert at(tests[i], j) == (rank >= cut)
                        calls += 1
                # The height of the split above the leaves is its low-bit position.
                raw = [at(tests[k-(j & -j).bit_length()], j) for j in range(1, m+1)]
                assert legal(dec, raw, y) and dec[choose(raw)] == y
                rights += 1
    print("Prefix cuts and scalar answers:", calls, rights)


def scalar():
    count = changed = 0
    for m in (0, 1, 3, 7):
        for dec in product(range(2), repeat=m+1):
            for t in product(range(2), repeat=m):
                for y in (0, 1):
                    if legal(dec, t, y):
                        assert dec[choose(t)] == y
                        count += 1
                        if dec[sum(t)] != y:
                            assert any(a < b for a, b in zip(dec, dec[1:]))
                            changed += 1
    assert changed > 0
    print("Adjacent checks, failures if counting without order:", count, changed)


def parallel():
    # Invert a sorter with unary complement thresholds from guessed bits only.
    total = 0
    for k in range(1, 5):
        n = 1 << k
        m = n-1
        d = Net(m+k)
        w = list(range(2, m+2)) + [0]
        steps = []
        for level in range(1, k+1):
            for t in reversed(range(level)):
                for u in range(n):
                    v = u ^ (1 << t)
                    if u < v:
                        i, j = (v, u) if (u >> level) & 1 else (u, v)
                        x, y = w[i], w[j]
                        steps.append((i, j, x, y))
                        w[i], w[j] = d.put("&", x, y), d.put("|", x, y)
        less = [0, 1]
        for i in reversed(range(k)):
            z = m+2+i
            lo = [d.put("&", z, f) for f in less[1:-1]]
            hi = [d.put("|", z, f) for f in less[1:-1]]
            less = [0]+lo+[z]+hi+[1]
        assert d.binary() == 2*len(steps)+2*(m-k)
        inv = list(reversed(less[1:]))
        for i, j, x, y in reversed(steps):
            a, b = inv[i], inv[j]
            inv[i] = d.put("|", b, d.put("&", y, a))
            inv[j] = d.put("|", b, d.put("&", x, a))
        assert d.binary() == 6*len(steps)+2*(m-k)
        for start in range(0, 1 << m, 256):
            xs = list(range(start, min(1 << m, start+256)))
            values = d.evaluate([x | (external(j, k) << m)
                                 for x in xs for j in range(n)])
            for t, x in enumerate(xs):
                h = x.bit_count()
                for u, w0 in enumerate(inv[:-1]):
                    mask = values[w0] >> (t*n) & ((1 << n)-1)
                    assert mask & (mask+1) == 0
                    assert (mask >> h & 1) == 1-(x >> u & 1)
                    total += n
    print("Off-index and true-index inversion bits:", total)


def batched(c, widths):
    """Slice the old DAG in time. All previous wires are inputs of each slice."""
    assert sum(widths) == len(c.negs) and all(w > 0 for w in widths)
    d = Net(c.n)
    image = c.inputs()
    i = 0
    for n, w in enumerate(widths):
        block = Net(len(image)-2)
        while i < len(c.ops):
            op, x, y = c.ops[i]
            block.put(op, x, y)
            i += 1
            if len(block.negs) == w and n+1 < len(widths):
                break
        part, fmap = parallelize(block)
        assert len(part.negs) <= (1 << w)-1
        local = image.copy()
        for op, x, y in part.ops:
            local.append(d.put(op, local[x], None if y is None else local[y]))
        image.extend(local[j] for j in fmap[len(image):])
    assert i == len(c.ops)
    M = sum((1 << w)-1 for w in widths)
    assert d.binary() <= (1+(1 << (max(widths)-1)))*c.binary()+2*(M-sum(widths))
    depth = [0]*(c.n+2)
    for op, x, y in d.ops:
        depth.append(1+depth[x] if op == "~" else max(depth[x], depth[y]))
    assert max(depth) <= len(widths)
    compare(c, d, image, range(1 << c.n))


def batch_checks():
    n = 0
    rng = Random(2010)
    for k in range(1, 8):
        c = Net(6)
        last = 2
        for i in range(k):
            for prev in c.negs:
                last = c.put("|", last, c.put("&", prev, rng.randrange(2, 8)))
            last = c.put("~", c.put("|", last, rng.randrange(2, 8)))
        c.put("&", last, 3)
        for h in range(1, k+1):
            batched(c, [k//h + int(i < k % h) for i in range(h)])
            n += 1
    print("Balanced slices and all-wire comparisons:", n, 64*n)


if __name__ == "__main__":
    batch_checks()
    staged_replay()
    scalar()
    parallel()
