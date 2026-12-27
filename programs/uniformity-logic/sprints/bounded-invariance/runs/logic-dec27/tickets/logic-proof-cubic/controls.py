"""Finite checks for the ordinary constructions. Run with python3 -B controls.py."""
from collections import deque
from itertools import combinations, product
from math import isqrt


def L(n):
    return (n+1).bit_length()


def words(n):
    return map("".join, product("01", repeat=n))


def adaptive(t, a, b):
    # Old symbols influence the next move, including stays and ties.
    return ((a == "1" or t % 3 != 1), (a != b or t % 4 != 2))


def original(x, steps, move, bad=False):
    tape = "<" + x + ">"
    p = q = 0
    out = []
    for t in range(steps):
        a, b = tape[p], tape[q]
        out.append((a, b))  # Instrument the trace before each move.
        u, v = move(t, a, b)
        p, q = min(p + u, len(x)+1), min(q + v, len(x)+1)
        if abs(p-q) > L(len(x))**3:
            return None
    return None if bad else out


def replay(m, steps, move, *, source=None, cert=None, residue=None, bad=False):
    # Instrument one sweep. 'streams' and 'entries' are test observations.
    assert (source is None) != (cert is None)
    r = (L(m)+3)//4
    entries, streams = [], [[], []]
    p, reg = [0, 0], ["<", "<"]
    q = deque()
    peak = 0
    consistent = True
    out = []

    def arrivals(next_p):
        nonlocal consistent, peak
        for h in range(2):
            if p[h] == next_p[h]:
                continue
            p[h] = next_p[h]
            if p[h] > m:
                reg[h] = ">"
                continue
            i = len(streams[h])
            assert p[h] == i+1
            b = source[i] if source is not None else cert[len(entries)]
            if i % r == residue:
                if i >= len(streams[1-h]):
                    q.append(b)
                else:
                    consistent &= q.popleft() == b
            streams[h].append(b)
            entries.append(b)
            reg[h] = b
            peak = max(peak, len(q))
            assert peak <= 4*L(m)**2+1
            assert abs(len(streams[0])-len(streams[1])) <= L(m)**3+1

    for t in range(steps):
        out.append(tuple(reg))
        moves = move(t, *reg)
        new = [min(v+u, m+1) for v, u in zip(p, moves)]
        if abs(new[0]-new[1]) > L(m)**3:
            bad = True
            break
        arrivals(new)
    while min(p) <= m:
        arrivals([min(v+1, m+1) for v in p])
    assert len(entries) == 2*m and not q
    return ("".join(entries), tuple(map("".join, streams)), consistent,
            None if bad else out, peak)


def compile_test(cert, steps, move, bad=False):
    if len(cert) % 2:
        return False, None, 0
    m = len(cert)//2
    r = (L(m)+3)//4
    # Charge even a complete return on rejection, never credit early exit.
    cuts = [0]*(len(cert)+1)
    peak = 0
    for sweep in range(r+1):
        if m >= 2 or sweep == 0:
            for j in range(len(cuts)):
                cuts[j] += 1
        if sweep < r and m >= 2:
            for j in reversed(range(len(cuts))):
                cuts[j] += 1
        assert max(cuts) <= L(2*m)
        _, streams, ok, out, high = replay(m, steps, move, cert=cert,
                                          residue=sweep, bad=bad)
        peak = max(peak, high)
        if not ok:
            assert streams[0] != streams[1]
            return False, None, peak
    assert streams[0] == streams[1]
    return True, out, peak


def certificates():
    tested = valid = 0
    for m in range(8):
        steps = 3*m+2
        table = {}
        for x in words(m):
            y, streams, _, _, _ = replay(m, steps, adaptive, source=x)
            assert streams == (x, x) and y not in table
            table[y] = original(x, steps, adaptive)
        for y in words(2*m):
            ok, value, _ = compile_test(y, steps, adaptive)
            assert ok == (y in table) and value == table.get(y)
            tested += 1
            valid += ok
        assert not compile_test("1"*(2*m+1), steps, adaptive)[0]
    print("adaptive even words, surviving, odd lengths rejected", tested, valid, 8)


def stress():
    m = 8190
    g = L(m)**3
    x = "".join(str(((j*31) ^ (j//17)) % 2) for j in range(m))
    # Reach the full gap on both sides, change leader, dwell, meet, clip.
    motions = ([(1, 0)]*g + [(0, 0)]*71 + [(0, 1)]*(2*g) +
               [(1, 0)]*g + [(1, 1)]*m)
    def long_move(t, a, b):
        return motions[t]

    steps = len(motions)
    y = replay(m, steps, long_move, source=x)[0]
    ok, out, peak = compile_test(y, steps, long_move)
    assert ok and out == original(x, steps, long_move)
    assert peak >= (g+3)//4
    assert not compile_test(y[:-1] + str(1-int(y[-1])), steps, long_move)[0]
    assert compile_test(y, steps, long_move, bad=True)[:2] == (True, None)

    def leader(t, a, b):
        return 1, 0

    for count in (g, g+1):
        y = replay(m, count, leader, source=x)[0]
        ok, out, _ = compile_test(y, count, leader)
        assert ok and out == original(x, count, leader)
        assert (out is None) == (count == g+1)
    assert not compile_test("01", 1, lambda *_: (1, 1))[0]
    print("stress length, gap, queue peak, full crossings", m, g, peak, 2*((L(m)+3)//4)+1)


def blocks():
    # Evaluate the printed guards literally, then compare with the diagonal.
    n = 0
    for size, width in ((2, 4), (4, 2)):
        for vs in product(list(words(width)), repeat=size):
            witness = False
            for a, b, i, z in product(range(size), range(size), range(width), "01"):
                if all((a != j or i != p or z == v) and
                       (b != j or i != p or z != v)
                       for j, row in enumerate(vs) for p, v in enumerate(row)):
                    witness = True
                    break
            assert witness == (len(set(vs)) > 1)
            n += 1
    spans = 0
    for xs in product(list(combinations(range(5), 2)), repeat=4):
        h = max(sum(lo < k <= hi for lo, hi in xs) for k in range(1, 5))
        assert 2*h >= len(xs) or any(a[1] < b[0] for a, b in product(xs, repeat=2))
        spans += 1
    print("block templates, interval lists", n, spans)


def lengths():
    prev = 0
    for m in range(1, 10001):
        d = isqrt(L(m)**3-1)+1
        padded = m + 2**d
        assert padded > prev and L(padded)**2 >= L(m)**3+1
        prev = padded
        e = 1
        while e**3 < m:
            e += 1
        q = (m+2)**2
        rows = (m+2)*(q+1)+1
        assert L(2**e+(rows+1)*m)**3 >= m
        assert m == 1 or 2*((L(m)+3)//4)+1 <= L(2*m)
    print("positive length checks", m)


if __name__ == "__main__":
    certificates()
    stress()
    blocks()
    lengths()
