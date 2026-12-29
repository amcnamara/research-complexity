"""Independent Boolean simulation. Each bit of a Python int is one raw input row."""
from collections import Counter
from itertools import combinations, product


class Gates:
    def __init__(self, n):
        self.top = (1 << (1 << n)) - 1
        self.raw = [self.top // ((1 << (1 << i)) + 1) << (1 << i) for i in range(n)]
        self.count = Counter()
        self.part = "base"

    def both(self, a, b):
        self.count[self.part] += 1
        return a & b

    def either(self, a, b):
        self.count[self.part] += 1
        return a | b

    def flip(self, x):
        self.count["NOT"] += 1
        return self.top ^ x

    def thresholds(self, w):
        # Insertion sort. A comparator produces max and min, even on ties.
        sorted_bits = []
        for x in self.raw:
            for i, y in enumerate(sorted_bits):
                sorted_bits[i], x = self.either(x, y), self.both(x, y)
            sorted_bits.append(x)
        return [self.top] + sorted_bits[w-1::w]

    def answer(self, flags, g):
        left = right = 0
        for r, flag in enumerate(flags):
            left = self.either(left, self.both(flag, self.raw[(2*r+1) % len(self.raw)]))
            right = self.either(right, self.both(flag, self.raw[(3*r+2) % len(self.raw)]))
        return left, right, self.either(left, self.both(right, g))


def layer(net, i, k, signs, shared, adjacent):
    """Return the next NOT input (or G) and the shared producer. No NOT here."""
    x = net.raw
    if i == 0:
        return (x[0] if k else net.either(x[0], x[-1])), 0
    if i == 1:
        # All products include the first NOT output. Many bypasses to later cuts.
        for group in combinations(x[1:10], 4):
            term = signs[0]
            for bit in group:
                term = net.both(term, bit)
            shared = net.either(shared, term)
        if adjacent and i < k:
            return signs[0], shared
    branch = net.both(signs[-1], x[(i + 2) % len(x)])
    bypass = net.both(shared, x[(2*i) % len(x)])
    result = net.either(net.either(branch, bypass), x[i % len(x)])
    return result, shared


def example(n, w, k, adjacent=False):
    net, gold = Gates(n), Gates(n)
    unary = net.thresholds(w)
    m = n // w + 1
    h = max(k, (m - 1).bit_length())
    d, size, steps = h.bit_length(), 1 << h, h + 3
    # Tabulate scores by summing the weight of each set bit, low end first.
    weights = [(1 << i) + max(0, i-d+1) * ((1 << i) >> d) for i in range(h)]
    A = [sum(v for i, v in enumerate(weights) if p >> i & 1) for p in range(size)]
    assert all(A[p] == p + sum((1 << t) // (1 << d) * (p >> t)
                               for t in range(h)) for p in range(size))
    inputs, negs, common = [], [], 0
    for i in range(k+1):
        gold.part = i
        g, common = layer(gold, i, k, negs, common, adjacent)
        if i < k:
            inputs.append(g)
            negs.append(gold.flip(g))
    inputs.extend([0] * (h-k))
    assert len(unary) == m and gold.count["NOT"] == k
    net.part = "control"
    high = net.top
    paths = [(0, high)]
    full = [high]
    signs, fixed = [], []
    shared, width, until, damaged = 0, 3*size-1, 0, 0

    def fork(flags, one, zero):
        return [net.both(f, bit) for f in flags for bit in (zero, one)]

    def test(flags, cut, delta):
        # First combine all paths for one prefix, then apply that prefix flag.
        answer = None
        for p, flag in enumerate(flags):
            key, value = A[cut(p)], None
            for lo, live in paths:
                t = lo + delta - key
                rhs = high if t <= 0 else (unary[t] if t < m else 0)
                term = net.both(live, rhs)
                value = term if value is None else net.either(value, term)
            part = net.both(value, flag)
            answer = part if answer is None else net.either(answer, part)
        return answer

    def advance(stage, rails, old):
        if stage > k:
            return 0, old
        net.part = stage
        out = layer(net, stage, k, rails, old, adjacent)
        net.part = "control"
        return out

    first, shared = advance(0, [], shared)
    fixed.append(first)
    for j in range(steps + 1):
        a = min(h, j+d)
        b = h if j == steps else max(0, j-d-3)
        assert width << j < 7*size and until <= b <= a
        # Permanent reconstruction uses only the lower endpoint.
        for i in range(until, b):
            wire = fixed[i] if i < k else 0
            s = test(full, lambda p: ((2*p+1) << (h-i-1))-1, 0)
            assert wire == inputs[i] and wire ^ s == high
            full = fork(full, wire, s)
            signs.append(s)
            nxt, shared = advance(i+1, signs, shared)
            fixed.append(nxt)
        until = b
        if j == steps:
            break
        # Charge EVERY intermediate layer strictly between b and a.
        rails, aux = signs.copy(), shared
        offset = width // 2 + 1
        prefix, won, live = [high], 0, high
        for i in range(a):
            if i <= b:
                wire = fixed[i] if i < k else 0
            else:
                raw, aux = advance(i, rails, aux)
                wire = raw if i < k else 0
            guess = test(prefix, lambda p: ((2*p+1) << (h-i-1)) - (1 << (h-a)), offset)
            assert not ((wire ^ inputs[i]) & live & (high ^ won))
            damaged |= wire ^ inputs[i]
            # Forward fold. A first 00 kills later wins. A first 11 is permanent.
            won = net.either(won, net.both(live, net.both(wire, guess)))
            live = net.both(live, net.either(wire, guess))
            prefix = fork(prefix, wire, guess)
            if i >= b:
                rails.append(guess)
        last = test(prefix, lambda p: p << (h-a), offset)
        take = net.either(won, net.both(live, last))
        skip = net.flip(take)
        paths = [(lo+inc, net.both(flag, bit)) for lo, flag in paths
                 for inc, bit in ((0, skip), (offset, take))]
        width = width//2 + (2*(size >> a)-1 if a < h else 0)

    assert width == 0 and fixed[k] == g
    # Each valid (path, word) pair goes to just one rank bucket.
    net.part = "decode"
    flags = [0]*m
    for lo, use in paths:
        for p, f in enumerate(full):
            r = lo - A[p]
            if 0 <= r < m:
                flags[r] = net.either(flags[r], net.both(use, f))
    net.part = "read"
    left, right, result = net.answer(flags, fixed[k])

    # Independent oracle for all inputs, including the raw ranks and gap outputs.
    seen, conflicts, inverted, records = {}, 0, 0, set()
    for x in range(1 << n):
        r = x.bit_count() // w
        p = sum((bit >> x & 1) << (h-i-1) for i, bit in enumerate(inputs))
        y = A[p] + r
        if y in seen and seen[y] != p:
            conflicts += 1
        seen[y] = p
        assert all((f >> x & 1) == (r == t) for t, f in enumerate(flags))
        l = x >> ((2*r+1) % n) & 1
        z = x >> ((3*r+2) % n) & 1
        v = g >> x & 1
        records.add((l, z, v))
        inverted += l > z
        assert (left >> x & 1, right >> x & 1, result >> x & 1) == (l, z, l | (z & v))

    for i in range(k+1):
        times = 1 + sum(j-d-3 < i < j+d and 0 < i < h for j in range(steps))
        assert times <= 2*d+3 and net.count[i] == times * gold.count[i]
    assert net.count["NOT"] == steps
    assert net.count["base"] == n*(n-1) and net.count["read"] == 4*m+2
    assert net.count["decode"] <= 2 * size * (1 << steps)
    def cost(j, t):
        return (1 << (j+t+1)) + (1 << t) - 1

    bill = 2*((1 << steps)-1) + 2*(size-1)
    for i in range(1, h+1):
        bill += cost(min(steps, i+d+3), i-1)
    for j in range(steps):
        a = min(h, j+d)
        bill += 2*((1 << a)-1) + 5*a + 2 + sum(cost(j, t) for t in range(a+1))
    assert net.count["control"] == bill <= 200 * size**2
    print((n, w, k, adjacent), "gates", net.count.total(), "collisions", conflicts,
          "damaged rows", damaged.bit_count(), "10 rows", inverted, "triples", len(records))
    return conflicts, damaged.bit_count(), inverted, len(records)


def collisions(h):
    """Two decompositions of one endpoint across a carry of every length."""
    d, n = h.bit_length(), 1 << h

    def code(p):
        return p + sum((p >> t) << (t-d) for t in range(d, h))

    count = 0
    for b in range(h):
        for right in {1 << b, n - (1 << b)}:
            gap = code(right) - code(right-1)
            assert 1 + ((1 << b) >> d) <= gap < n
            for low in {0, n-1-gap}:
                target = code(right) + low
                for p, r in ((right, low), (right-1, low+gap)):
                    lo, width, locked = 0, 3*n-1, 0
                    for j in range(h+4):
                        assert lo <= target <= lo+width and width << j < 7*n
                        freeze = h if j == h+3 else max(0, j-d-3)
                        while locked < freeze:
                            bit = h-1-locked
                            end = (((p >> (bit+1))*2+1) << bit)-1
                            assert (code(end)+r >= lo) == (p >> bit & 1 == 0)
                            locked += 1
                        if j == h+3:
                            break
                        lost = max(h-j-d, 0)
                        probe = code((p >> lost) << lost) + r
                        assert 0 <= target-probe <= 2 * (p % (1 << lost))
                        pivot = lo + width//2 + 1
                        if probe >= pivot:
                            lo = pivot
                        width = width//2 + ((2 << lost)-1 if lost else 0)
                    assert lo == target and locked == h and width == 0
                    count += 1
    return count


def check():
    for pos, neg, l, r, g in product(range(2), repeat=5):
        if (pos and not r) or (neg and l):
            continue
        if not l and r and ((pos and not g) or (neg and g)):
            continue
        out = l | (r & g)
        assert (not pos or out) and (not neg or not out)
    cases = [(5, 6, 0), (7, 2, 0), (9, 1, 3), (10, 2, 2, True),
             (16, 3, 4), (11, 4, 7, True), (11, 1, 7)]
    rows = [example(*case) for case in cases]
    assert any(a and b and c and t == 8 for a, b, c, t in rows)
    print("raw rows", sum(1 << case[0] for case in cases))
    print("forced endpoint rows", sum(collisions(h) for h in range(1, 37)))
    # Numerical controls for the sufficient price only. Take P = 2^(2^t).
    for t in range(4, 12):
        p = 1 << (1 << t)
        factor = 2*(t+1)+3
        assert factor*(p**8 // t**2) + p**4 <= p**8
        assert factor*(p**8 // (2*t)) > p**8


if __name__ == "__main__":
    check()
