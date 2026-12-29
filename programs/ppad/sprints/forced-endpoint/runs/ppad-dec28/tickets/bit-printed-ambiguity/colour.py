"""Direct checks of the signed clocks, all small mutual edges and print costs."""
from itertools import product
from random import Random

from compact import decode, parity, record


def layout(bits, words):
    n = len(words[0])
    h = n.bit_length()-1
    D = h+3
    B = 1 << bits
    m = 4*n+3*B+2*D-2
    assert n == 1 << h and n >= B >= 2
    w = (m-1).bit_length()
    other = iter(k for k in range(1, m) if k < B or k >= 4*B)
    c = next(other)
    X, Y = [[None]+[next(other) for _ in range(D)] for _ in range(2)]
    A, E = [[[next(other) for _ in range(n >> j)] for j in range(h)] for _ in range(2)]
    assert list(other) == []
    S, P = [None]*m, [None]*m

    def two(a, b, t):
        return record(w, a, b, t)

    def one(a, t="0011"):
        return two(a, 0, t)

    S[c] = P[c] = one(c)
    for i in range(1, D+1):
        S[X[i]] = one(Y[1], "1100") if i == 1 else one(X[i-1])
        P[Y[i]] = two(c, X[1], "0010") if i == 1 else one(Y[i-1])
        for clock, out in ((X, P), (Y, S)):
            out[clock[i]] = (one(clock[i], "0000") if i == D
                             else two(clock[i], clock[i+1], "0001"))
    for j in range(B):
        t = parity(j)
        for i, out in ((1, S), (3, P)):
            out[B+j] = two(X[i], c, "0010" if t else "0000")
            out[2*B+j] = two(X[i], c, "0001" if t else "0000")
        S[3*B+j] = one(Y[3], "0011" if t else "0000")
        P[3*B+j] = one(Y[1], "0011" if t else "0000")
    stride = 2*w + 4
    offsets = {}
    for i, (x, y, z) in enumerate(zip(*words)):
        S[A[0][i]] = two(B+x, 2*B+z, "0111")
        P[E[0][i]] = one(3*B+y)
        ends = (A[0][i]*stride+w, (m+E[0][i])*stride+w, A[0][i]*stride+2*w)
        for role, end in enumerate(ends):
            for k in range(bits):
                assert end-1-k not in offsets
                offsets[end-1-k] = (role, i, k)
    assert len(offsets) == 3*n*bits
    for F, fw, bw, clock in ((A, S, P, X), (E, P, S, Y)):
        for j in range(h):
            for i, f in enumerate(F[j]):
                bw[f] = two(clock[j+4], f, "0001")
                if j:
                    fw[f] = two(F[j-1][2*i], F[j-1][2*i+1], "0110")
        fw[0] = two(*F[-1], "0110")

    def vertex(channel, time):
        v = [0]*m
        v[c] = channel
        for i in range(1, D+1):
            v[X[i]], v[Y[i]] = int(time >= i), int(time <= -i)
        if abs(time) >= 2:
            base = 3*B if time < 0 else (channel+1)*B
            v[base:base+B] = [parity(j) for j in range(B)]
        role = 1 if time < 0 else 2*channel
        data = [parity(u) for u in words[role]]
        for j, level in enumerate(E if time < 0 else A):
            if abs(time) >= j+3:
                for i, pos in enumerate(level):
                    v[pos] = sum(data[i << j:(i+1) << j]) % 2
        if abs(time) == D:
            v[0] = sum(data) % 2
        return tuple(v)

    paths = tuple(tuple(vertex(b, t) for t in range(-D*b, D+1)) for b in range(2))
    return "".join(S+P), offsets, paths


def edges_and_roles(paths):
    edges = {(a, b) for path in paths for a, b in zip(path, path[1:])}
    roles = paths[0][-1], paths[1][0], paths[1][-1]
    assert len(set(paths[0]+paths[1])) == len(edges)+2
    return edges, roles


def check_path(text, paths):
    s = paths[0][0]
    S, P = decode(text, len(s))
    assert not any(s) and P(s) == s and S(s) == paths[0][1]
    edges, roles = edges_and_roles(paths)
    assert all(S(a) == b and P(b) == a for a, b in edges)
    assert all(S(P(v)) != v and P(S(v)) == v for v in (s, roles[1]))
    assert all(S(P(v)) == v and P(S(v)) != v for v in roles[::2])
    return roles


def full_check():
    # Evaluate every vertex in parallel. Bit x in column i is vertex x's digit i.
    m = 20
    w = (m-1).bit_length()
    stride = 2*w+4
    length = 1 << m
    mask = (1 << length)-1
    cols = [mask // ((1 << (1 << i))+1) << (1 << i) for i in range(m)]

    def apply(rows, source):
        out = []
        for i in range(0, len(rows), stride):
            a = source[int(rows[i:i+w], 2)]
            b = source[int(rows[i+w:i+2*w], 2)]
            parts = ((~a & ~b), (~a & b), (a & ~b), (a & b))
            val = 0
            for pos, bit in enumerate(rows[i+2*w:i+stride]):
                if bit == "1":
                    val |= parts[pos]
            out.append(val & mask)
        return out

    profiles = set()
    count = 0
    for flat in product(range(2), repeat=6):
        words = flat[:2], flat[2:4], flat[4:]
        text, _, paths = layout(1, words)
        assert len(paths[0][0]) == m
        roles = check_path(text, paths)
        profiles.add(tuple(v[0] for v in roles))
        S = apply(text[:m*stride], cols)
        PS = apply(text[m*stride:], S)
        good = mask
        for x, y in zip(cols, PS):
            good &= ~(x ^ y)
        # Every listed edge was checked already. Count all possible tails.
        assert good.bit_count() == 12
        count += length
    assert len(profiles) == 8
    print("Small print and possible tail pairs", count)


def mutations(n, bits):
    rng = Random(n+bits)
    words = [[rng.randrange(2**bits) for _ in range(n)] for _ in range(3)]
    for w in words:
        w[-1] ^= sum(map(parity, w)) % 2
    base, offsets, paths = layout(bits, words)
    orig = check_path(base, paths)
    assert all(v[0] == 0 for v in orig)
    groups = [[], [], []]
    for pos, (role, digit, k) in offsets.items():
        groups[role].append(pos)
        words[role][digit] ^= 1 << k
        text, off, test = layout(bits, words)
        words[role][digit] ^= 1 << k
        assert off == offsets and test[0][1] == paths[0][1]
        assert text[:pos] == base[:pos] and text[pos] != base[pos] and text[pos+1:] == base[pos+1:]
        alt = check_path(text, test)
        assert all((alt[i] != orig[i]) == (i == role) == bool(alt[i][0]) for i in range(3))
    for j in range(n*bits):
        text = list(base)
        for i in range(3):
            pos = groups[i][(j*(i+1)+i) % len(groups[i])]
            text[pos] = str(1-int(text[pos]))
        S, P = decode("".join(text), len(orig[0]))
        h = len(paths[0])-1
        for channel, step in ((0, S), (1, P), (1, S)):
            x = paths[channel][h*channel]
            for _ in range(h):
                x = step(x)
            assert x[0] == 1
    print("Width, single flips, simultaneous flips", n, len(offsets), n*bits)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    full_check()
    mutations(4, 2)
    mutations(8, 2)
    mutations(16, 3)
