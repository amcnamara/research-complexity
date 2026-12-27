"""Small read layouts, learned periods, stable splitting and edge outputs."""
from itertools import product
from math import isqrt

Q, M, D = 16, 4, 256
U, B = 32, 32*D


def mul(a, b):
    # GF(16) modulo X^4+X+1.
    result = 0
    while b:
        if b & 1:
            result ^= a
        a = (a << 1) ^ (19 if a & 8 else 0)
        b >>= 1
    return result


def planted(split, seed):
    def bit(u, v, x):
        if split:
            coefficients = (v & 3, u & 15, (v >> 2) | ((u >> 4) << 2))
        else:
            coefficients = (v, u & 15, u >> 4)
        a, b, c = coefficients
        y = a ^ mul(x, b ^ mul(x, c))
        return seed[x] >> y & 1
    return tuple(bit(u, v, x) for u in range(U) for v in range(Q) for x in range(Q))


def layout(word, lower=None, fold=M):
    # One lower-slab run has 2^lower consecutive slabs on each track.
    tracks = 1 if lower is None else fold
    width = B if lower is None else D << lower
    cells = [[] for _ in range(B//tracks)]
    head = -len(cells)
    cursor = moves = holds = 0

    def move(dx, advance=False):
        nonlocal moves, head, cursor, holds
        assert cursor < B and abs(dx) == 1
        letter = word[cursor]
        head += dx
        cursor += int(advance)
        if not advance:
            assert word[cursor] == letter
            holds += 1
        moves += 1

    while head < 0:
        move(1)
    while cursor < B:
        start = head
        for row in range(tracks):
            assert head == start
            for _ in range(width):
                assert len(cells[head]) == row
                cells[head].append((cursor, word[cursor]))
                move(1, True)
            if row+1 < tracks:
                for _ in range(width):
                    move(-1)
    assert cursor == B and moves == 2*B and head == len(cells) and holds == B
    return cells


def group(word):
    # A subblock has Q/2 rows. Keep original positions to test stability.
    segments = [list(enumerate(word))]
    budget = 0
    while sum(i < Q for i, _ in segments[0]) > 1:
        nxt = []
        for segment in segments:
            budget += len(segment)**2
            nxt.extend([segment[::2], segment[1::2]])
        segments = nxt
    assert budget < 2*len(word)**2 and len(segments) == Q
    seen = {}
    for segment in segments:
        x = segment[0][0]
        assert tuple(i for i, _ in segment) == tuple(range(x, len(word), Q))
        seen[x] = tuple(letter for _, letter in segment)
    return seen


def broadcast(positions, size):
    # A dictionary records sparse marks carrying zero or one.
    marks = dict(positions)
    edges = [[] for _ in range(size-1)]
    while True:
        carry = None
        for i in range(size):
            if carry is None and i in marks:
                carry = marks.pop(i)
        if carry is None:
            break
        for i in range(size-2, -1, -1):
            edges[i].append(carry)
    assert all(seq == [positions[t] for t in sorted(positions)] for seq in edges)
    return edges


def runs():
    seeds = [[0]*Q, [0xaaaa]*Q, [1 << i for i in range(Q)],
             [(5079*(i+33)**2+0xe43a) % (1 << Q) for i in range(Q)]]
    samples = accidental = cols = differing = 0
    for split, seed in product((False, True), seeds):
        ref = planted(split, seed)
        straight = layout(ref)
        assert all(slots == [(i, ref[i])] for i, slots in enumerate(straight))
        for a in range(0, B, D//2):
            part = ref[a:a+D//2]
            assert group(part) == {x: part[x::Q] for x in range(Q)}
        changed = list(ref)
        changed[-5] ^= 1
        assert tuple(changed[:Q*D]) == ref[:Q*D]
        for lower in (0, 2):
            tracks = layout(ref, lower)
            band = [i << lower for i in range(M)]
            lens = {}
            weights = {}
            for cells in tracks:
                pos = cells[0][0]
                u, idx = divmod(pos, D)
                assert not (u & band[-1])
                assert [p for p, _ in cells] == [(u+a)*D+idx for a in band]
                weights[u, idx] = sum(letter for _, letter in cells)
                cols += 1
            for x in range(1, Q):
                def agrees(h, a, check):
                    return all(ref[u*D+v*Q+x] == ref[(u^a)*D+(v^h)*Q+x]
                               for u in check for v in range(Q))
                periods = [(h, a) for h in range(Q) for a in band
                           if agrees(h, a, range(Q))]
                assert all(agrees(h, a, range(Q, U)) for h, a in periods)
                samples += 1
                accidental += len(periods) > M
                projection = sorted({h for h, _ in periods})
                assert len(projection) >= M
                # Select a 2-dimensional subspace and a 1-dimensional
                # subgroup preserving the leading bit of v.
                a, b = projection[1:3]
                assert a ^ b in projection
                h = min(a, b, a ^ b)
                assert 0 < h < Q//2
                lens[x] = h
                for u in range(U):
                    if u & band[-1]:
                        continue
                    for v in range(Q):
                        assert weights[u, v*Q+x] == weights[u, (v^h)*Q+x]

            def sums(word):
                marks = {}
                for v in range(Q):
                    for x in range(Q):
                        at = v*Q+x
                        idx = (U-1)*D+at
                        if not x:
                            marks[at] = word[idx]
                        elif v < v ^ lens[x]:
                            other = (v ^ lens[x])*Q+x
                            total = word[idx]+word[(U-1)*D+other]
                            marks[at], marks[other] = total & 1, total >> 1
                return marks

            old = broadcast(sums(ref), D)
            new = broadcast(sums(changed), D)
            assert all(x != y for x, y in zip(old, new))
            differing += len(old)
    print("layouts, direction and argument samples, extra symmetries, columns, changed edges",
          3*2*len(seeds), samples, accidental, cols, differing)


def combined():
    # A single reader with 16 tracks can give both earlier energy
    # observations while preserving each slab for a fresh test.
    for split in (False, True):
        ref = planted(split, [(1717*(i+1)**2) % 65536 for i in range(Q)])
        packed = layout(ref, 0, 16)
        assert all([pos for pos, _ in entries] ==
                   [(idx//D*16+track)*D + idx % D for track in range(16)]
                   for idx, entries in enumerate(packed))
        for lower in (0, 2):
            single = layout(ref, lower)
            direct = sum(sum(letter for _, letter in col)**2 for col in single)
            energy = 0
            for entries in packed:
                bits = [bit for _, bit in entries]
                for u in range(16):
                    if u & (3 << lower) == 0:
                        energy += sum(bits[u ^ (a << lower)] for a in range(4))**2
            assert energy == direct
        for track in range(16):
            for start in range(0, len(packed), D):
                piece = tuple(col[track][1] for col in packed[start:start+D])
                u = 16*(start//D)+track
                assert piece == ref[u*D:(u+1)*D]
                for v in (0, D//2):
                    group(piece[v:v+D//2])
    primes = (2, 3, 5, 7)
    for exps in product(range(2, 6), repeat=len(primes)):
        base, step = 1, 1
        for prime, ell in zip(primes, exps):
            base *= prime**(ell-2)
            step *= prime
        for b in range(1, 9):
            n = 2*base*(1+b*step)
            for prime, ell in zip(primes, exps):
                e, k = 2, n//2
                while k % prime == 0:
                    k //= prime
                    e += 1
                assert e == ell
    print("combined energy comparisons, progressions and exponents", 4, 4**4*8)


def spacing():
    tests = 0
    for size in range(2, 10):
        for word in product((None, 0, 1), repeat=size):
            marks = {i: t for i, t in enumerate(word) if t is not None}
            edges = broadcast(marks, size)
            for width in range(1, size):
                for shift in range(width):
                    cut = edges[shift::width]
                    assert cut and cut[0] == list(marks.values())
                    tests += 1
    print("marked regions with boundary shifts", tests)


def constants():
    # Exact leading coefficients. No simulation at these lengths.
    for ell in (2, 8, 24, 48, 96):
        g = 1 << ell
        p, k = g**5, 32*ell
        m = 1 << k
        r = isqrt(m)
        assert r**2 == m and 2+4*ell < g**2
        assert p * (k+1) * g**2 < r
        # Multiply the parenthesis in (4) by g^2*r.
        numerator = r+g*g+g*(r+p*(k+1)*g*g)
        assert numerator < 3*g*r
        assert p+1 > g*g**4
        if ell >= 24:
            assert g > 33*(1 << 18)
    print("coefficient checks", 5)


if __name__ == "__main__":
    runs()
    combined()
    spacing()
    constants()
