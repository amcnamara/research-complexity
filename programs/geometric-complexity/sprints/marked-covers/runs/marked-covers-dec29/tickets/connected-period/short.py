"""Trace a single linear-size context in each degree, including all cap joins."""

from examples import perm, cycles, frame, mul, power, inv, pairs, reverse, trace


def prime(r):
    return r >= 2 and all(r % j for j in range(2, r))


def boundary(k):
    r = 4 * ((k - 1) // 4) + 3
    return r if r <= k and prime(r) else None


def boundary_power(r):
    return next(s for s in range(3, 6*r, 6) if (30*s) % r == 1)


def long_cycle(k, r):
    b, f = divmod(k, 3)
    triples = [(3*i+1, 3*i+2, 3*i+3) for i in range(b)]
    edges = [(3*i, 3*i+1) for i in range(1, b)]
    edges.extend((3*b-1+i, 3*b+1+i) for i in range(f))
    if r + 1 == k:
        edges.append((1, 2))
    assert len({i for edge in edges for i in edge}) == 2 * len(edges)
    assert len(edges) % 2 == 0
    t, u = perm(k, *edges), perm(k, *triples)
    x = mul(t, u)
    row = max(cycles(x), key=len)
    assert len(row) == r and (k == r or x[0] == 0)
    w = perm(k, (row[0], row[2]), (row[1], row[3]))
    v = mul(w, x)
    assert len(max(cycles(v), key=len)) == r
    assert power(u, boundary_power(r)) == power(v, r) == perm(k)
    return x, u, v


def bulk(k, r):
    m = (k - 1) // 4
    edges = [(i, i+1) for i in range(2, 4*m+1, 2)]
    x = perm(k, *edges)
    parts = [(edges[2*i], edges[2*i+1], 1) for i in range(m)]
    for i in range(4*m+2, k+1):
        parts.extend([(edges[0], edges[1], i)] * 2)
    values = []
    for a, b, j in parts:
        u = perm(k, (a[0], b[0], j))
        values.append(mul(inv(u), perm(k, a, b)))
    strip = edges[:(r-1)//2]
    labels = [1] + [a for a, _ in strip] + [b for _, b in reversed(strip)]
    assert len(labels) == r
    z = list(x)
    for i, j in enumerate(labels):
        assert x[j-1] == labels[-i % r] - 1
        z[j-1] = labels[(1-i) % r] - 1
    h = mul(x, tuple(z))
    assert max(map(len, cycles(h))) == r
    return x, values, power(h, (r+1)//2)


def transitive(gens):
    orbit = {0}
    while True:
        larger = orbit | {g[i] for g in gens for i in orbit}
        if orbit == larger:
            return len(orbit) == len(gens[0])
        orbit = larger


def make_plat(k, x, blocks, cap_u, test_u):
    one = perm(k)
    b = boundary(k)
    # Each braid has down lanes followed behind by its nested returns.
    components = [([one, v, power(v, 2)], [1, 2] * 5) for v in blocks]
    if b:
        components.append(([one, cap_u], [1] * boundary_power(b)))

    def plat(q, active):
        top, joins, word = [], [], []
        s = one
        signed = [1 if q > 0 else -1] * abs(q)
        move = test_u if active else one
        for shifts, local in components + [([one, move], signed)]:
            pos = len(top)
            down = [frame(x, mul(w, s)) for w in shifts]
            s = mul(shifts[-1], s)
            if top:
                # Join two adjacent components by passing one return under a pair.
                assert top[-2] == down[0]
                joins += [pos, pos+1]
                top.extend(pairs(inv(down[0]), *down[1:]))
            else:
                top.extend(pairs(*down))
            n = len(down)
            comb = [i for j in range(n-1) for i in range(j+2, 2*n-j)]
            for t in comb + local + reverse(comb):
                word.append(t + pos if t > 0 else t - pos)
        assert len(top) <= 11*k and len(joins + word) <= 45*k + abs(q)
        result = trace(top, joins + word)
        if result is not None:
            assert transitive(top)
            assert mul(x, power(result[3], 15)) == one
        return result, top, joins + word

    return plat


def context(k, r):
    one = perm(k)
    m = (k - 1) // 4
    size = m + 2 * (k - 1 - 4*m)
    if r == boundary(k):
        x, cap_u, test_u = long_cycle(k, r)
        blocks = [one] * size
    else:
        x, blocks, test_u = bulk(k, r)
        assert len(blocks) == size
        cap_u = one
    assert power(test_u, r) == one and frame(x, test_u) != x
    plat = make_plat(k, x, blocks, cap_u, test_u)
    old, old_top, old_word = plat(1, False)
    assert old is not None and plat(1, True)[0] is None
    for q in (r, -r):
        cyclic, top, word = plat(q, False)
        extra, other, other_word = plat(q, True)
        assert cyclic[3] == extra[3] == old[3]
        assert top == old_top and other[:-2] == top[:-2] and other[-2] != top[-2]
        assert word == other_word and word[:-2-abs(q)] == old_word[:-3]
        assert word[-2:] == old_word[-2:]
    return old_word


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    count = edge = 0
    for k in range(5, 33):
        words = []
        for r in range(3, k+1, 2):
            if prime(r):
                words.append(context(k, r))
                count += 1
                edge += int(r == boundary(k))
        assert all(word == words[0] for word in words)
    print("degrees 5 through 32, one identical source per degree")
    print("degree-prime tests:", count, "including boundary:", edge)
