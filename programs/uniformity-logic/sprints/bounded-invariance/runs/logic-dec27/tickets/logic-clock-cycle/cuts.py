"""Compare each compressed edge against independent physical moves."""
from itertools import product


def physical(w, g):
    p = next((a for a in reversed(w[1:]) if a), 0)
    return w[1:]+((w[0]+(p == g)) % 4,)


def add(w):
    if not w:
        return ()
    if w[0] == 3:
        return (0,)+add(w[1:])
    return (w[0]+1,)+w[1:]


def cut(w, g):
    u = add(w)
    if g not in u:
        return u, len(w)+1
    k = u.index(g)
    return u[k+1:]+(g,)+u[:k], k+1


def check(n, g):
    seen = set()
    seed = (0,)*(n-1)
    other = 0
    for w in product(range(4), repeat=n-1):
        if w in seen:
            continue
        z, moves, steps = w, 0, 0
        while z not in seen:
            seen.add(z)
            start = z+(g,)
            z, k = cut(z, g)
            steps += 1
            moves += k
            q = start
            for i in range(k):
                assert (q[0] == g and not any(q[1:])) == (
                    start == (3,)*(n-1)+(g,) and i == n-1)
                q = physical(q, g)
                assert (q[-1] == g) == (i+1 == k)
            assert q == z+(g,)
        assert z == w
        assert steps % 3 == int(w == seed)
        if w == seed:
            size, length = steps, moves
        else:
            other = max(other, steps)
    assert len(seen) == 4**(n-1)
    if g == 3:
        assert length+1 == n*2**n
        assert size == 3*2**(n-1)-2
    return size, length-1, other


def third(n):
    # Look at individual pairs including the move after the exit.
    w = (0,)*(n-1)+(3,)
    active = True
    D = n*2**n
    for t in range(1, D):
        if t % n == 0:
            j = t//n
            low = lambda i: j % (1 << i) == (1 << i)-1
            assert w == (3,)+tuple(2*((j >> i) & 1)+low(i) for i in range(1, n))
            assert active == low(n)
        assert (w == (3,)+(0,)*(n-1)) == (t == D-1)
        b = (w[0]+active) % 4
        w = w[1:]+(b,)
        if b:
            active = b == 3
    assert not any(w) and active
    assert w[1:]+((w[0]+active) % 4,) == (0,)*(n-1)+(1,)


if __name__ == "__main__":
    print("width trigger (cuts, hitting time, largest other cut count)")
    for n in range(2, 9):
        for g in (1, 2, 3):
            print(n, g, check(n, g))
        third(n)
