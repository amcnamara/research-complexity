"""Finite checks of sweep recovery, boundary splices, timing scales and counts."""
from itertools import product

from dictionary import L, N, bits, paired, unpack, width


def expand(rows, W, T):
    old = rows[0].ljust(W, '0')
    path = [old]
    for new in rows[1:]:
        y = new.ljust(W, '0')
        for j in range(W):
            path.append(y[:j+1] + old[j+1:])
        old = y
    assert len(path) <= T+1
    return tuple(path + [old]*(T+1-len(path)))


def allowed(rows, horizon):
    W = len(rows[0])
    return all(a == b or (i < horizon and j == i % W)
               for i, (x, y) in enumerate(zip(rows, rows[1:]))
               for j, (a, b) in enumerate(zip(x, y, strict=True)))


def read(rows, w, t, horizon):
    W = len(rows[0])
    if not allowed(rows, horizon):
        return None
    if any('1' in x[w:] for x in rows) or any(x != rows[t*W] for x in rows[t*W:]):
        return None
    return ''.join(a[j]+b[j] for i, (a, b) in enumerate(zip(rows[:t*W], rows[1:]))
                   if (j := i % W) < w)


def sweeps():
    count = 0
    for t in (1, 2, 3):
        w = width(t)
        W = w+1
        T = t*W+2
        for orig in product(bits(w), repeat=t+1):
            rows = expand(orig, W, T)
            assert read(rows, w, t, t*W) == paired(orig)
            count += 1
    # Exhaust both directions on small widths including two spare coordinates.
    reverse = 0
    for w, W, t in ((1, 2, 2), (2, 2, 2), (1, 3, 1), (2, 3, 1)):
        T = t*W+1
        for r in product(bits(W), repeat=T+1):
            y = read(r, w, t, t*W)
            if y is not None:
                assert r == expand(r[::W][:t+1], W, T)
                assert y == paired([x[:w] for x in r[::W][:t+1]])
                reverse += 1
    # A small actual width pair using a shorter feasible stretch.
    t, T = 2, 128
    W = width(T)
    assert t*W == T
    for a in product('01', repeat=t+1):
        rows = expand(a, W, T)
        stream = paired(rows)
        assert unpack(T, stream) == rows
        assert read(rows, 1, t, T) == paired(a)
        assert unpack(T, stream[:-1]+'1') is not None
        assert read(unpack(T, stream[:-1]+'1'), 1, t, T) is None
    # A late change outside the source groups must not be hidden by early halt.
    rows = expand(('0', '0'), 3, 4)
    assert allowed(rows[:-1]+('100',), 4)
    assert read(rows[:-1]+('100',), 1, 1, 4) is None
    assert not allowed(rows[:-1]+('100',), 3)
    print(f"sweeps {count}, exhaustive reverse hits {reverse}, actual scale pairs 8")


def splice():
    pairs = 0
    for t in (2, 3, 4, 5):
        w = width(t)
        for d in range(1, min(t, 3)):
            samples = []
            for chosen in product(bits(w), repeat=d):
                rows = (chosen[0],)+chosen+(chosen[-1],)*(t-d)
                assert sum(x != y for x, y in zip(rows, rows[1:])) < d
                assert len(set(rows)) <= d
                samples.append((chosen, paired(rows)))
            assert len(samples) == 2**(d*w)
            for (x, u), (y, v) in product(samples, repeat=2):
                for i in range(d):
                    cut = 2*w*(i+1)
                    assert (unpack(t, u[:cut]+v[cut:]) is not None) == (x[i] == y[i])
                    pairs += 1
    print(f"row splices {pairs}")


def walk(x):
    h = len(x)+1
    tape = '0'+x+'0'
    return ''.join(c+'10' for c in tape[:h])+''.join(c+'00' for c in tape[:0:-1])


def genuine(records):
    pos = 0
    seen, crossings = {}, {}
    for i in range(0, len(records), 3):
        c = records[i]
        if seen.setdefault(pos, c) != c:
            return False
        move = {'00': -1, '01': 0, '10': 1}[records[i+1:i+3]]
        if move:
            edge = min(pos, pos+move)
            crossings[edge] = crossings.get(edge, 0)+1
            if crossings[edge] > 2:
                return False
        pos += move
        assert 0 <= pos <= len(records)//3
    return True


def walks():
    n = 0
    for h in range(1, 9):
        for x, y in product(bits(h-1), repeat=2):
            assert genuine(walk(x)[:3*h]+walk(y)[3*h:]) == (x == y)
            n += 1
    print(f"out-and-back splices with common header {n}")


def lengths():
    count = 0
    for d in (1, 2, 3, 9, 64):
        last = 0
        for t in (*range(1, 2001), 2**32, 2**256):
            # T = (t+2)^(16d^2). Use its logarithm bound for very big integers.
            b = (t+2)**(16*d)
            e = 16*d*d
            upper = ((e+1)*L(t))**3
            assert t*upper <= b
            if e <= 150 and t < 2**32:
                T = b**d
                assert width(t) <= width(T) <= upper
                assert N(T) > last
                last = N(T)
            count += 1
    # Size example only. Asymptotic statements use the proof.
    t = 2**24
    print(f"length cases {count}, raw history {N(t)}, "
          f"seed at t^16 {L(t**16)**3}, interior bits {(t-1)*width(t)}")


if __name__ == '__main__':
    sweeps()
    splice()
    walks()
    lengths()
