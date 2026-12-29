"""Replay the single-path projection on synthetic tables (standard library)."""

ZERO, ONE, COPY, AND, OR = "0000", "1111", "0011", "0001", "0111"


def encode(gates, hint=0):
    """Target records in order S, P. Return the string and clock positions."""
    n = len(gates)
    k, m, d = n.bit_length() - 1, 11*n + 2, 4*n + 1
    assert n == 1 << k
    width = (m-1).bit_length()
    y = [n+j for j in range(n)] + [0]
    a = [None, *range(1, n), *range(2*n, 2*n + d-n+1)]
    assert len(a) == d+1
    S, P = {}, {}

    def reg(j, t, x, z, table):
        S[j] = (x, z, table)
        P[j] = (a[t+1], j, AND) if t < d else (0, 1, ZERO)

    for t in range(1, d+1):
        S[a[t]] = (a[t-1], 0, COPY) if t > 1 else (0, 1, ONE)
        P[a[t]] = (a[t], a[t+1], AND) if t < d else (hint, 2, ZERO)
    reg(y[0], 1, 0, 1, ZERO)
    for i, (l, r, h) in enumerate(gates, 1):
        assert 0 <= l < i and 0 <= r < i
        u, v, b0, b1, e0, e1 = range(m-6*n+6*(i-1), m-6*n+6*i)
        reg(u, 4*i-2, a[4*i-3], y[l], AND)
        reg(v, 4*i-2, a[4*i-3], y[r], AND)
        reg(b0, 4*i-1, a[4*i-2], v, "00"+h[:2])
        reg(b1, 4*i-1, a[4*i-2], v, "00"+h[2:])
        reg(e0, 4*i, b0, u, "0010")
        reg(e1, 4*i, b1, u, AND)
        reg(y[i], 4*i+1, e0, e1, OR)
    entries = [f"{x:0{width}b}{z:0{width}b}{table}"
               for F in (S, P) for x, z, table in (F[j] for j in range(m))]
    return "".join(entries), a[1:]


def decode(s, m):
    w = (m-1).bit_length()
    assert len(s) == 2*m*(2*w+4)
    rows = []
    for j in range(0, len(s), 2*w+4):
        x, z = int(s[j:j+w], 2), int(s[j+w:j+2*w], 2)
        assert 0 <= x < m and 0 <= z < m and x != z
        rows.append((x, z, tuple(map(int, s[j+2*w:j+2*w+4]))))

    def apply(table, state):
        return sum(h[2*((state >> x) & 1) + ((state >> z) & 1)] << j
                   for j, (x, z, h) in enumerate(table))

    return lambda v: apply(rows[:m], v), lambda v: apply(rows[m:], v)


def check(gates, expected, exhaustive=False):
    s, a = encode(gates)
    m = 11*len(gates)+2
    S, P = decode(s, m)
    path = [0]
    assert P(0) == 0
    for i in range(len(a)):
        x = path[-1]
        y = S(x)
        assert all((y >> bit) & 1 == (j <= i) for j, bit in enumerate(a))
        assert P(y) == x
        path.append(y)
    end = path[-1]
    assert end & 1 == expected and P(S(end)) != end
    if exhaustive:
        incoming = {y for y in range(1 << m) if S(P(y)) == y}
        assert incoming == set(path[1:])
    else:
        for x in path:
            for j in (0, a[0], a[-1], m-1):
                z = x ^ (1 << j)
                assert (S(P(z)) == z) == (z in path[1:])
    other, _ = encode(gates, 1)
    assert (int(s, 2) ^ int(other, 2)).bit_count() == 1
    assert decode_tables(s, m) == decode_tables(other, m)
    return int(s, 2)


def decode_tables(s, m):
    """Drop names only in constant rows, for semantic equality of both maps."""
    w = (m-1).bit_length()
    rows = [s[j:j+2*w+4] for j in range(0, len(s), 2*w+4)]
    return [r[-4:] if r[-4:] in (ZERO, ONE) else r for r in rows]


def dense(r, word):
    k = r.bit_length()-1
    constants = [(0, 0, ONE if j.bit_count() % 2 else ZERO) for j in range(1, r)]
    return constants + [(0, 0, ZERO)] + [
        (r+i, (word >> (k*i)) & (r-1), "0110") for i in range(r)]


if __name__ == "__main__":
    for table in range(16):
        h = f"{table:04b}"
        check([(0, 0, h)], int(h[0]), exhaustive=True)
    print("16 tables, 131072 vertex tests, all incoming edges accounted for")
    for r in (2, 4):
        size = r*(r.bit_length()-1)
        codes = [check(dense(r, w), w.bit_count() % 2) for w in range(1 << size)]
        for i in range(size):
            delta = codes[0] ^ codes[1 << i]
            assert delta.bit_count() == 1
            assert all((c ^ codes[w ^ (1 << i)]) == delta for w, c in enumerate(codes))
        assert len(set(codes)) == len(codes)
        print(f"{len(codes)} parity inputs, {size*len(codes)} directed single-bit flips")
