"""Finite controls for integer gaps, the reverse fixed points and the guarded scan."""
from itertools import permutations, product
from counts import budget, count


def ranks(r, n):
    # Zero-based ranks. Stop when a truncated addition or successor fails.
    x, points = 0, []
    while x < n:
        points.append(x)
        y = x
        for _ in range(r-1):
            y += x
            if y >= n:
                return points
            y += 1
            if y >= n:
                return points
        x = y
    return points


def cutoff(r, n):
    # Independent reference by integer inequalities.
    L = 0
    while r**L < n+1:
        L += 1
    return L


def match(points, k, xs):
    last = (points[-1],)*k
    for _, word in zip(xs, product(points, repeat=k)):
        if word == last:
            return True
    return False


def reverse():
    cases = orders = matched = 0
    for r in range(2, 11):
        sizes = set(range(1, 4097))
        sizes.update(r**j+e for j in range(1, 31) for e in (-2, -1, 0, 1))
        for n in sorted(sizes-{0}):
            points = ranks(r, n)
            L = cutoff(r, n)
            assert r**(L-1) <= n < r**L
            assert points == [r**j-1 for j in range(L)]
            if r == 2:
                assert L == n.bit_length()
            for k in range(1, 7):
                t = L**k
                for b in {0, n, t-1, t, t+1, n-t-1, n-t, n-t+1}:
                    if not 0 <= b <= n:
                        continue
                    assert (min(b, n-b) >= len(points)**k) == (t <= b <= n-t)
                    cases += 1
                    if n <= 256 and (k <= 3 or r == 2):
                        ok = match(points, k, range(b)) and match(points, k, range(n-b))
                        assert ok == (t <= b <= n-t)
                        matched += 1
        for n in range(1, 7):
            points = ranks(r, n)
            for bits in range(1 << n):
                for k in range(1, 4):
                    # Use both unary sets of the *same* labelled object.
                    values = set()
                    for order in permutations(range(n)):
                        a = [i for i in order if bits >> i & 1]
                        b = [i for i in order if not (bits >> i & 1)]
                        ok = match(points, k, a) and match(points, k, b)
                        values.add(bool(ok and order[0] in a))
                        orders += 1
                    t = cutoff(r, n)**k
                    assert (len(values) == 2) == (t <= bits.bit_count() <= n-t)
    first = next(n for n in range(1, 129) if 2*n.bit_length()**2 <= n)
    assert first == 98
    for n, b, ok in [(97, 49, False), (98, 49, True), (127, 49, True),
                     (128, 49, False), (128, 64, True)]:
        pts = ranks(2, n)
        assert (match(pts, 2, range(b)) and match(pts, 2, range(n-b))) == ok
    print("sign counts, explicit tuple checks, orders", cases, matched, orders, flush=True)


def rounded(r, d, time):
    assert time >= 1
    t = r
    while t < time+1:
        t *= r
    n = r**d*t*t-1
    assert t//r < time+1 <= t
    assert n < r**(d+2)*(time+1)**2
    return n


def query(r, d, u, times):
    # Enumerate just the exact spectrum supplied by the graph lemma.
    a = 1
    while r**(d+2*a)-1 <= u:
        if any(delay <= r**a-1 for delay in times):
            return True
        a += 1
    return False


def forward():
    queries = corrected = missed = edges = 0
    for r, k in product(range(2, 10), range(1, 6)):
        d = budget(k, r, 12)[0]
        assert not query(r, d, 0, [0])
        for a in range(1, 17):
            t = r**a
            n = r**(d+2*a)-1
            assert rounded(r, d, t-1) == n
            assert rounded(r, d, t) == r*r*(n+1)-1
            assert not query(r, d, n-1, [t-1])
            assert query(r, d, n, [t-1]) and query(r, d, n+1, [t-1])
            assert not query(r, d, n+1, [t])
            assert cutoff(r, n)**k == count(k, d, 2*a) < cutoff(r, n+1)**k
            edges += 1
        clock = [j**3+2*j+1 for j in range(11)]
        for mask in range(1 << 10):
            hits = [j for j in range(1, 11) if mask >> (j-1) & 1]
            times = [clock[j] for j in hits]
            for horizon in range(11):
                queries += 1
                ask = False
                if horizon:
                    u = rounded(r, d, clock[horizon])
                    ask = query(r, d, u, times)
                    if hits and hits[0] == horizon:
                        missed += not query(r, d, u-1, times)
                found = False
                if ask:
                    assert hits
                    for j in range(1, horizon+1):
                        assert j <= hits[0]
                        if j in hits:
                            found = True
                            break
                    corrected += not found
                assert found == any(j <= horizon for j in hits)
    print("grid boundaries, queries, corrected overshoots, one-point misses",
          edges, queries, corrected, missed)


if __name__ == "__main__":
    reverse()
    forward()
