"""Exact reciprocal edges, exchanges and free replies on small tables."""
from itertools import permutations, product


def table(f, skip=None):
    # Vertex 2i is on the right. Vertex 2i+1 is on the left.
    # The source is zero. All missing ports have self proposals.
    size = 2 * len(f)
    succ = list(range(size))
    pred = list(range(size))
    for i, j in enumerate(f):
        even, odd = 2*i, 2*i+1
        succ[even], pred[odd] = odd, even
        if j and i != skip:
            succ[odd], pred[2*j] = 2*j, odd
    return tuple(zip(succ, pred))


def eligible(rows):
    assert rows[0] == (1, 0) and rows[1][1] == 0
    degree = [0] * len(rows)
    for i, (s, p) in enumerate(rows):
        if i != s:
            assert rows[s][1] == i
            degree[i] += 1
            degree[s] += 1
        if i != p:
            assert rows[p][0] == i
    assert degree[0] == 1 and set(degree) <= {1, 2}
    return {i for i, d in enumerate(degree) if i and d == 1}


def exchange(f, t, r):
    g = list(f)
    g[r], g[t] = g[t], g[r]
    return tuple(g)


def charged(t, r, n):
    # An orientation attaining the combinatorial bound for even n.
    return (t ^ r) % 2 == (t >= n)


def check(n):
    assert n >= 2 and n & (n-1) == 0
    size = 4*n
    controls = exchanges = mixed = forced = 0
    directed = 0
    for f in permutations(range(2*n)):
        t = f.index(0)
        x = table(f)
        assert eligible(x) == {2*t+1}
        controls += 1
        options = [r for r in range(2*n) if (t >= n) != (r >= n)]
        assert len(options) == n
        # Each row can be altered by at most one of these deletions.
        changed = set()
        paid = {r for r in options if charged(t, r, n)}
        assert 2*len(paid) == n
        for r in options:
            g = exchange(f, t, r)
            u = f[r]
            assert u and g.index(0) == r and exchange(g, r, t) == f
            y = table(g)
            assert eligible(y) == {2*r+1}
            z = table(f, r)
            assert z == table(g, t)
            ex = {i for i in range(size) if x[i] != z[i]}
            ey = {i for i in range(size) if y[i] != z[i]}
            assert ex == {2*r+1, 2*u} and ey == {2*t+1, 2*u}
            assert not changed & ex
            changed |= ex
            ends = eligible(z)
            assert ends == {2*t+1, 2*r+1, 2*u}
            colours = {i // (size//2) for i in ends}
            assert colours == {0, 1}
            for pick, reply, mark in product(ends, colours, (0, 1)):
                b = pick // (size//2)
                assert b ^ (mark == 1-b) == mark
                assert reply ^ (mark == 1-reply) == mark
                mixed += 1
            assert (r in paid) != charged(r, t, n)
            directed += r in paid
            exchanges += 1
        bit = (2*t+1) // (size//2)
        for mark in (None, 0, 1):
            assert bit ^ (mark == 1-bit) == (bit if mark is None else mark)
            forced += 1
    assert exchanges == n*controls == 2*directed
    print("width, controls, directed exchanges, paid, mixed cases, singleton cases",
          size.bit_length()-1, controls, exchanges, directed, mixed, forced)


def guarded():
    # Each of three independent traces can see zero or one X slot and
    # zero or one Y slot. Freeze an output from the yes generator too.
    pool = set(range(4))
    supports = [set()] + [{i} for i in pool]
    count = 0
    for xs in product(supports, repeat=3):
        l = min(pool.difference(*xs))
        for ys in product(supports, repeat=3):
            j = min(pool.difference(*ys))
            assert all(l not in x and j not in y for x, y in zip(xs, ys))
            for d, b, hit in product((0, 1), repeat=3):
                z = 1 - b
                actual = [b] if hit else [d, 1 - d]
                assert any(out != z for out in actual)
                count += 1
    # Without the third fresh slot there is no universal replay.
    assert not set(range(3)).difference({0}, {1}, {2})
    print("marked branch choices", count)


if __name__ == "__main__":
    check(2)
    check(4)

    guarded()
