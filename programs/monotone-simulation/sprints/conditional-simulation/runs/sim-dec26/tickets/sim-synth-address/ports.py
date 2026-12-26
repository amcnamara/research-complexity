"""Replay the interface witnesses in ports.md. For q,d use powers of two."""
from functools import cache
from itertools import product


def unary(n):
    return (1 << n) - 1


@cache
def table(q, h, f):
    """Truth tables over every address of every native port, bit i = address i."""
    R = 1 << q
    gates = []
    for j in range(q):
        t = 1 << j
        gate = sum((h >= R-t-2*t*z) << z for z in range(R//(2*t)))
        gates.append(gate)
    gates.append(sum((2*h+f >= 2*(R-1-z)+1) << z for z in range(R)))
    for j, mask in enumerate(gates):  # a suffix in numerical order
        width = R if j == q else R >> (j+1)
        assert mask == unary(width) ^ unary(width - mask.bit_count())
    return tuple(gates)


def native(q):
    for h, f in product(range(1 << q), range(2)):
        ports = table(q, h, f)
        prefix = 0
        for j in reversed(range(q)):
            p = (ports[j] >> prefix) & 1
            assert p == ((h >> j) & 1)
            prefix = 2*prefix + 1-p
        assert ((ports[-1] >> prefix) & 1) == f


def verticals(q, d):
    """Map the rank at the top of a chosen vertical step to its endpoints."""
    R, N = 1 << q, 1 << d
    m = min(d-1, R//2)
    chosen = {}
    for j in reversed(range(1, m+1)):
        h = R+1-2*j
        L = N - (1 << j)
        r = L-h
        assert 0 <= r <= N-R and 0 < h < R and h % 2 == 1
        chosen[L] = (r, h, j)
    return chosen


def path(q, d, chosen):
    """Visit every total rank, using r steps first between required h steps."""
    R, N = 1 << q, 1 << d
    r = h = 0
    points = [(r, h)]
    for L, (x, y, _) in chosen.items():
        assert r <= x and h < y
        while r < x:
            r += 1
            points.append((r, h))
        while h < y:
            h += 1
            points.append((r, h))
        assert points[L-1:L+1] == [(x, y-1), (x, y)]
    while r < N-R:
        r += 1
        points.append((r, h))
    assert h == R-1 and len(points) == N
    return points


def chain(q, d):
    R, N = 1 << q, 1 << d
    chosen = verticals(q, d)
    points = path(q, d, chosen)
    prev = None
    events = []
    for L, (r, h) in enumerate(points):
        assert r+h == L
        after_vertical = int(L > 0 and points[L-1][1] < h)
        before_vertical = int(L+1 < N and points[L+1][1] > h)
        for b in (0, 1):
            P, Q, f = (1, 1-before_vertical, before_vertical) if b else (after_vertical, 0, 0)
            assert int(P+Q+f >= 2) == b
            # U_1,...,U_{K-1}, followed by P_i and Q_i clipped outside rank i.
            visible = (unary(r), unary(r+P), unary(r+Q), *table(q, h, f))
            if prev is not None:
                assert all(a & v == a for a, v in zip(prev, visible, strict=True))
            if b == 0 and L in chosen:
                x, y, j = chosen[L]
                assert (r, h) == (x, y)
                diff = [i for i, v in enumerate(visible) if prev[i] != v]
                assert diff == [3]  # P_0 alone has changed
                change = prev[3] ^ visible[3]
                assert change == 1 << ((R-1-h)//2)
                z = 2*(change.bit_length()-1)
                assert z + h == R-1
                assert (L ^ (L-1)).bit_length() == j+1
                for oldL, oldj, oldz in events:
                    assert L >> (oldj+1) == oldL >> (oldj+1)
                    assert z < oldz
                events.append((L, j, z))
            prev = visible
    assert len(events) == min(d-1, R//2)
    return 2*N, events


def boundary(q, d):
    """Only mandatory steps. Also check jumps at unbalanced saturated lengths."""
    R, N = 1 << q, 1 << d
    prev_r = prev_h = 0
    for L, (r, h, j) in verticals(q, d).items():
        assert r >= prev_r and h > prev_h and r+h == L
        assert L >> (j+1) == (L-1) >> (j+1) == (N-1) >> (j+1)
        prev_r, prev_h = r, h


if __name__ == "__main__":
    paths = rows = steps = 0
    for q in range(1, 10):
        native(q)
        for d in range(q+1, 13):
            n, events = chain(q, d)
            paths += 1
            rows += n
            steps += len(events)
    print("paths, rows, forced calls", paths, rows, steps)
    print("q=4 d=7 (total, NOT weight exponent, required weighted address)", chain(4, 7)[1])
    extra = 0
    for q in range(1, 33):
        for d in {q+1, q+2, q+3, q*q+1, 2*q+1, 128}:
            boundary(q, d)
            extra += 1
    print("boundary profiles", extra)
