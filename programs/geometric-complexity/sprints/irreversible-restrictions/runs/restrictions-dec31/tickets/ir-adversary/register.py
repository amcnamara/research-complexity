"""Exact integer checks of the register erasure and its comparison budget."""

from itertools import combinations, product
from random import Random

from levels import rank_mod


def check(m, t):
    k = ((m+1)**2-1).bit_length()
    n = m-k
    assert 2**k > 3*n and 1 <= t <= n
    group = [i % t for i in range(n)]
    keys = [(i, i) for i in range(m)] + list(combinations(range(m), 2))
    discarded = [e for e in keys if e[1] >= n]
    cost = len(discarded) + 2 + 5*t + t*(t-1)//2
    rng = Random(371 + t)
    counts = dict(off=0, on=0, boundary=0, centers=0, strict=0)

    def square(bits):
        # Coefficients of minus the square, with squares of bits reduced.
        a = [-(1+2*bits[g]) for g in group] + [2**j for j in range(k)]
        return {(i, j): -a[i]*a[j]*(1 if i == j else 2) for i, j in keys}

    def template(i, j, s, d, pair):
        if i >= n:
            return -(1 if i == j else 2)*2**(i+j-2*n)*s
        a = group[i]
        if j >= n:
            return 2**(j-n+1)*(s+2*d[a])
        b = group[j]
        if i == j:
            return -(s+8*d[a])
        both = d[a] if a == b else pair[min(a, b), max(a, b)]
        return -2*(s+2*d[a]+2*d[b]+4*both)

    def erase(w):
        tests = []

        def mx(a, b):
            tests.append(int(a != b))
            return max(a, b)

        def mn(a, b):
            return -mx(-a, -b)

        def mag(a):
            return mx(a, -a)

        s = mx(0, -w[n, n])
        assert all((w[i, n]-2*s) % 4 == 0 for i in range(t))
        r = [(w[i, n]-2*s)//4 for i in range(t)]
        err = sum(mag(w[i, j]-template(i, j, s, r, {})) for i, j in discarded)
        err += 4*n*(2**k-1)*sum(mn(mag(a), mag(a-s)) for a in r)
        scale = mx(0, s-err)
        d = [mn(scale, mx(0, 2*a-s)) for a in r]
        pair = {(i, j): mn(d[i], d[j]) for i, j in combinations(range(t), 2)}
        out = {e: w[e]-template(*e, scale, d, pair) for e in keys}
        assert len(tests) == cost
        counts["strict"] = max(counts["strict"], sum(tests))
        if scale:
            counts["on"] += 1
            bits = tuple(int(abs(a) > abs(a-s)) for a in r)
            q = square(bits)
            assert all(out[e] == w[e]-scale*q[e] for e in keys)
            assert sum(abs(w[e]-s*q[e]) for e in discarded) <= err
        else:
            counts["off"] += 1
            assert w == out
        if s == err and s > 0:
            counts["boundary"] += 1
        return out

    # For each fixed retained word, list the readings active in each completion.
    table = []
    for x in product((0, 1), repeat=n):
        fiber = []
        for z in product((0, 1), repeat=k):
            b = x+z
            fiber.append([e for e in keys if b[e[0]]*b[e[1]]])
        table.append((x, fiber))

    def test(w):
        out = erase(w)
        for _, fiber in table:
            before = max(sum(w[e] for e in y) for y in fiber)
            after = max(sum(out[e] for e in y) for y in fiber)
            assert before == after
        return out

    rows = []
    for bits in product((0, 1), repeat=t):
        q = square(bits)
        rows.append(tuple(q.values()))
        for x, fiber in table:
            scores = [sum(q[e] for e in y) for y in fiber]
            assert max(scores) == 0 and scores.count(0) == 1
            assert ((n, n) in fiber[scores.index(0)]) == bool(sum(x) % 2)
        scale = 2**20
        for keep in [False, True]:
            u = {e: rng.randint(-80, 80) if keep and e[1] < n else 0 for e in keys}
            w = {e: scale*q[e]+u[e] for e in keys}
            assert test(w) == u
        counts["centers"] += 1
        for shift in (-scale-4, -scale, -4, 4, scale, scale+4):
            w = {e: scale*q[e] for e in keys}
            w[n+1, n+1] += shift
            test(w)
        for delta in (-8, 4, 2*scale, 5*scale):
            w = {e: scale*q[e] for e in keys}
            w[0, n] += delta
            test(w)
    for _ in range(16):
        test({e: 4*rng.randint(-50, 50) for e in keys})
    rank = rank_mod(rows)
    assert rank == 1+t+t*(t-1)//2
    assert counts["on"] and counts["off"] and counts["boundary"]
    print("m, k, groups, cost, rank:", m, k, t, cost, rank, counts)


if __name__ == "__main__":
    check(9, 2)
    check(11, 2)
    check(11, 3)
