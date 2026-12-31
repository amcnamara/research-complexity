"""Integer replay of the adverse test. Polygon vertices scaled vertically by 4."""
from itertools import product


def vertex(K, twice_j):
    return (K*twice_j, -K*twice_j**2)


def vertices(M, K, half):
    return {vertex(K, j) for j in range(-2*M-half, 2*M+half+1, 2)}


def reflection(M, K, half):
    """Unroll the two-bound reflection argument on the finite index set."""
    N = 2*M+1+half
    if not (N & (N-1)):
        size = N
    else:
        size = 1 << N.bit_length()
    # Verify on a longer interval starting at the same left endpoint.
    start = -2*M-half
    V = {vertex(K, start)}
    stride = 1
    while stride < size:
        # In j-coordinates the reflection is j -> sumEnds - j.
        sumEnds = start + 2*stride-1
        assert all(x < K*sumEnds for x, _ in V)
        V |= {(2*K*sumEnds-x, h+4*sumEnds*(x-K*sumEnds)) for x, h in V}
        stride *= 2
    assert V == {vertex(K, start+2*i) for i in range(size)}


def exposed(M, K, a):
    for half in (0, 1):
        V = vertices(M, K, half)
        target = K*(4*a*a-half)
        assert all(h+4*a*x <= target for x, h in V)
        assert {(x,h) for x,h in V if h+4*a*x == target} == {
            vertex(K, 2*a-half), vertex(K, 2*a+half)}


def shift(M, slopes, y):
    x = y
    h = []
    for k, a in enumerate(reversed(slopes)):
        K = (4*M+2)**k
        assert -K <= x <= K
        # The interpolated height is affine on the exposed edge.
        xp, hp = vertex(K, 2*a)
        xl, hl = vertex(K, 2*a-1)
        xr, hr = vertex(K, 2*a+1)
        xm = xp+x
        hm = K*(4*a*a-1)-4*a*xm
        assert xl <= xm <= xr and (hm-hl)*(xr-xl) == (hr-hl)*(xm-xl)
        assert xm-xp == x
        x = xm+xp
        h.append(hm+hp)
    return x, tuple(reversed(h))


if __name__ == "__main__":
    M = 3
    for k in range(3):
        K = (4*M+2)**k
        for half in (0, 1):
            reflection(M, K, half)
        for a in range(-M, M+1):
            exposed(M, K, a)
    for abc in product(range(-M, M+1), repeat=3):
        x, h = shift(M, abc, 0)
        for y in (-1, 0, 1):
            u, g = shift(M, abc, y)
            assert u-x == y and all(G-H == -4*a*y for a, G, H in zip(abc, g, h))
    count = 0
    for m in range(1, 7):
        for A, X in product(range(2**m), repeat=2):
            t = (A & X).bit_count()
            loss = (t-1)*(t-2)//2
            # Tail entries for height, singles and within-pair products.
            tests = [(1, (0, -1, -1))]
            for i in range(m):
                tests.append(((X >> i) & 1, (0, (A >> i) & 1, 0)))
                for j in range(i):
                    tests.append(((X >> i) & (X >> j) & 1,
                                  (0, -((A >> i) & (A >> j) & 1), 0)))
            total = [0, 0, 0]
            for y, abc in tests:
                _, h = shift(M, abc, 0)
                _, g = shift(M, abc, y)
                total = [v+G-H for v, G, H in zip(total, g, h)]
            assert total == [0, 4*loss, 4]
            count += 1
    print("21 slope checks on both grids, 1029 scalar translations,", count, "table entries")
