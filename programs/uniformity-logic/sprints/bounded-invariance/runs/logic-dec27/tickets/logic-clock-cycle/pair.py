"""Individual queue moves and the proposed two-row simulation. No cycle skipping."""
from itertools import product


def walk(n, g):
    # At t = 0 the initial digit is injected, at t = D-1 cross the exit.
    w = (0,)*n
    seed = w[1:]+(g,)
    end = (g,)+w[1:]
    sink = w[1:]+(g+1,)
    rows = []
    carry = True
    pairs = set()
    for t in range(min(4**n + 1, 700_000)):
        if t % n == 0:
            rows.append((w, carry))
            pairs.update(zip(w, w[1:]))
        if t:
            assert carry == (next(x for x in reversed(w) if x) == g)
            if w == end:
                assert w[1:]+((w[0]+carry) % 4,) == sink
                if g == 1:
                    assert (t+1) % (2*n) == 0
                    assert (t+1) <= 2*n*2**n
                    rows.append((sink, False))
                return t+1, rows, pairs
            assert any(w[1:])
        z = (w[0]+carry) % 4 if t else g
        if g == 1:
            p = t//n % 2
            assert not carry or w[0] % 2 == p
            assert w[1] % 2 == ((0, p, 1, 1)[w[0]] ^ ((t+1) % n == 0))
        w = w[1:]+(z,)
        if not t:
            assert w == seed
        if z:
            carry = z == g
    raise RuntimeError("outside finite check budget")


def encode(w):
    h = 0
    ans = []
    for z in w:
        ans.extend((h+2*(z % 2), z))
        h = z//2
    return tuple(ans)


def check():
    for n in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 32):
        d, small, _ = walk(n, 1)
        big_d, big, _ = walk(2*n, 1)
        assert big_d == 4*d
        assert [(encode(w), c) for w, c in small] == big[::2]
        if n & (n-1) == 0:
            assert d == 2*n*n
        print(n, d-2, big_d-2)
    assert walk(5, 2)[2] == set(product(range(4), repeat=2))
    assert walk(3, 2)[0] == 31 and walk(6, 2)[0] == 1665


if __name__ == "__main__":
    check()
