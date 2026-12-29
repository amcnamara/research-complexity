"""Explicit K=3 two-map descriptions for the paired-bit separation.
Read positions are zero-based. The print format uses ordered names.
"""

from itertools import product
from operator import and_, or_, xor


def passes(j, r):
    return int(all(((j >> (2 * i)) & 3) in (1, 2) for i in range(r)))


def trace(q, r, address):
    """Return gates as (function, ordered inputs), plus the two count flags."""
    p = 4**r
    assert q >= 2 and q & (q - 1) == 0
    assert r >= 1 and len(address) == 2*q - 1 and all(0 <= x < p for x in address)
    gates = []

    def gate(f, *parents):
        pos = 2*p + len(gates)
        assert 0 < len(parents) <= 2 and all(0 < j < pos for j in parents)
        gates.append((f, parents))
        return pos

    # Coordinate p is the bank value at the all-zero address. Coordinate 2
    # is constant padding. Use them as two distinct sources of zero.
    words = [[gate(lambda x: x, p + x)] for x in address] + [[p]]
    while len(words) > 1:
        level = []
        for u, v in zip(words[::2], words[1::2]):
            carry = 2
            out = []
            for a, b in zip(u, v, strict=True):
                temp = gate(xor, a, b)
                out.append(gate(xor, temp, carry))
                carry = gate(or_, gate(and_, a, b), gate(and_, temp, carry))
            level.append(out + [carry])
        words = level
    count = words[0]
    k = q.bit_length() - 1
    assert len(count) == k + 2
    low = count[0]
    for j in range(1, k):
        low = gate(or_, low, count[j])
    equal = gate(lambda bit, other: bit & (1 - other), count[k], low)
    some = gate(or_, count[k], low)
    gate(xor, equal, gate(and_, 1, some))
    assert len(gates) == 2*q - 1 + 5 * (4*q - k - 3) + k + 3
    return gates, equal, some


def print_maps(q, r, address):
    p = 4**r
    gates, _, _ = trace(q, r, address)
    g = len(gates)
    t = list(range(2*p+g, 2*p+2*g+2))
    m = 2*p+2*g+2
    w = (m - 1).bit_length()

    def row(f, *parents):
        assert len(parents) <= 3 and len(set(parents)) == len(parents)
        names = list(parents)
        for pos in range(3):
            if len(names) < 3 and pos not in names:
                names.append(pos)
        bits = ''.join(str(f(*x[:len(parents)])) for x in product((0, 1), repeat=3))
        return ''.join(f'{i:0{w}b}' for i in names) + bits

    zero, one = row(lambda: 0), row(lambda: 1)
    S, P = [zero] * m, [zero] * m
    S[1] = P[1] = row(lambda z: z, 1)
    S[0] = row(and_, t[g], 2*p + g - 1)
    S[t[0]] = one
    S[t[1]] = row(or_, 1, t[0])
    for j in range(1, g+1):
        S[t[j+1]] = row(lambda tag, a, b: tag | (a & b), 1, t[j], t[j-1])
    for j in range(g+1):
        P[t[j]] = row(lambda tag, a, b: a if tag else b, 1, t[j], t[j+1])
    P[t[-1]] = row(and_, 1, t[-1])
    for j in range(p):
        S[p+j] = one if passes(j, r) else zero
    for j, (f, inputs) in enumerate(gates, 1):
        S[2*p+j-1] = row(lambda active, *x: active & f(*x), t[j-1], *inputs)
    for pos in range(p, 2*p+g):
        stage = max(0, pos - 2*p + 1)
        P[pos] = row(lambda tag, active, bit: (tag | active) & bit, 1, t[stage+1], pos)
    text = ''.join(S + P)
    assert len(text) == 2*m*(3*w+8)
    return text, m, g


def parse(text, m):
    w = (m - 1).bit_length()
    size = 3*w + 8
    entries = []
    for start in range(0, len(text), size):
        row = text[start:start+size]
        i, j, k = [int(row[a:a+w], 2) for a in (0, w, 2*w)]
        assert len({i, j, k}) == 3 and max(i, j, k) < m
        entries.append((i, j, k, tuple(map(int, row[-8:]))))
    assert len(entries) == 2*m

    def apply(rows, v):
        return tuple(table[4*v[i] + 2*v[j] + v[k]] for i, j, k, table in rows)

    return (lambda v: apply(entries[:m], v)), (lambda v: apply(entries[m:], v))


def audit(q, r, address, all_steps):
    text, m, g = print_maps(q, r, address)
    S, P = parse(text, m)
    gates, equal, some = trace(q, r, address)
    p = 4**r
    s = sum(passes(j, r) for j in address)
    for tag in (0, 1):
        full = [0, tag] + [0]*(p-2) + [passes(j, r) for j in range(p)]
        for f, parents in gates:
            full.append(f(*(full[i] for i in parents)))
        assert full[equal] == (s == q) and full[some] == (s > 0)
        if tag == 1:
            tail = tuple(full + [1]*(g+2))
            head = S(tail)
            assert P(head) == tail
            assert head[1:] == tail[1:] and head[0] == (s not in (0, q))
            if head != tail:
                assert P(S(head)) != head and S(P(tail)) != tail
            continue
        path = []
        for length in (range(g+3) if all_steps else (0, 1, g+1, g+2)):
            data = full.copy()
            data[0] = full[-1] * (length == g+2)
            cutoff = (2*p+length-1) if length else p
            for i in range(cutoff, len(data)):
                data[i] = 0
            path.append(tuple(data + [1]*length + [0]*(g+2-length)))
        assert path[0] == (0,)*m and P(path[0]) == path[0]
        assert path[-1][0] == (s == q) and P(S(path[-1])) != path[-1]
        for i in (range(len(path)-1) if all_steps else (0, 2)):
            assert S(path[i]) == path[i+1] and P(path[i+1]) == path[i]
    return text


def names(q, r):
    """Flip each address bit separately. Its only effect must be the named field."""
    n = 2*q - 1
    base, m, _ = print_maps(q, r, [0]*n)
    w = (m - 1).bit_length()
    for i in range(n):
        for bit in range(2*r):
            choices = [0]*n
            choices[i] = 1 << bit
            changed, _, _ = print_maps(q, r, choices)
            at = (2*4**r + i)*(3*w + 8) + 2*w - 1 - bit
            assert base[at] == '0' and changed == base[:at] + '1' + base[at+1:]


if __name__ == '__main__':
    for q, r in ((2, 1), (4, 2)):
        names(q, r)
        if q == 2:
            choices = list(product(range(4), repeat=3))
        else:
            # All possible pass patterns, one actual name tuple for each.
            choices = list(product((0, 5), repeat=7))
        printed = [audit(q, r, a, True) for a in choices]
        assert len(set(printed)) == len(choices)
        print(f'q={q}, r={r}, N={len(printed[0])}: {len(choices)} full paths and tag-one edges')
    for s in (0, 63, 64, 127):
        text = audit(64, 3, [21]*s + [0]*(127-s), False)
    print(f'q=64, r=3, N={len(text)}: path ends and tag-one edges for counts 0, 63, 64, 127')
