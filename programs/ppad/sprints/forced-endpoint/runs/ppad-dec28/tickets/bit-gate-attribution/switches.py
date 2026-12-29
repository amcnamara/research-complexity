"""Finite checks of the switched two-pin restrictions, on synthetic prints only."""
from itertools import combinations, product

Z = (0, 0, 0, 0)  # arity, two one-based names, four truth bits
ONE = (0, 0, 0, 8)
bits = (0, 1)


def copy(i):
    return 1, i, 0, 4


def gate(i, j, table=1):
    # Bits in 00, 01, 10, 11 order. Argument positions matter for AND-NOT.
    assert i != j
    if i > j:
        i, j = j, i
        table = (table & 9) | ((table & 4) >> 1) | ((table & 2) << 1)
    return 2, i, j, table


def value(rows, x):
    return [0] + [t >> (3 - 2*x[i] - x[j]) & 1 if arity == 2 else
                  t >> (3 - x[i]) & 1 for arity, i, j, t in rows[1:]]


def pulse(t, e, low, high):
    if low == high:
        return copy(t) if low else Z
    return gate(t, e, 2 if low else 1)


def build(r, switch, pair, signs, fixed):
    # Use the same three free rows at two widths. Coordinates 1 to 24 are fixed.
    D, B = 1 << r, 28
    m = B + 8*D - 1
    assert B % D == 0
    S, P = [Z]*(m+1), [Z]*(m+1)
    maps = [S, P]
    c, t1, t2, t3, t4, t5 = range(1, 7)
    S[1:7] = [copy(t4), ONE, copy(t1), gate(t1,t2), gate(t2,t3), gate(t3,t4)]
    P[2:6] = [copy(i) for i in range(3, 7)]
    for d in range(25, B):
        S[d] = P[d] = gate(B, B+7*D, 7)
    _, e, fld, bit = switch
    S[e] = gate(B+D, B+7*D, 7) if not fld else gate(B, B+D, 7)
    P[e] = gate(B+2*D, B+7*D, 7)
    for z in range(D):
        if not fixed and z >> bit & 1:
            S[B+D+z], P[B+D+z] = ONE, copy(t2)
        S[B+2*D+z], P[B+2*D+z] = gate(t2,e), gate(t4,e)
    for literal in bits:
        a, v, g, u = range(7+4*literal, 11+4*literal)
        S[a], P[v] = gate(t2,u,2), copy(a)
        S[g], P[u] = gate(v,e,1+literal), gate(g,e,2-literal)
        S[v], P[a], P[g] = copy(t1), copy(t4), gate(t4,e,1+literal)
    block = [3, 5]
    for index, d in enumerate(sorted({pin[1] for pin in pair})):
        assert d != e
        for side in bits:
            obs = [(f, j, a) for (s, row, f, j), a in zip(pair, signs)
                   if (s, row) == (side, d)]
            slots = sorted({f for f, _, _ in obs}) or [0]
            names = [B, B+7*D]
            for f in slots:
                addr = B+block[side]*D
                names[f] = addr
                block[side] += 1
                for z in range(D):
                    lo, hi = (int(all((z >> j & 1) ^ a ^ k for slot, j, a in obs
                                      if slot == f)) for k in bits)
                    S[addr+z] = pulse(t4 if side else t2, e, lo, hi)
                    if not side:
                        P[addr+z] = pulse(t4, e, lo, hi)
            maps[side][d] = gate(*names, 1 if len(slots) == 2 else 7)
        h, w, u, g, v = range(15+5*index, 20+5*index)
        S[h], P[h] = gate(t4,h,2), gate(h,d,2)
        S[w], P[u], S[g], P[v], S[u] = gate(t4,v,2), copy(w), gate(u,d,2), copy(g), copy(t3)
    assert block[0] <= 5 and block[1] <= 7
    return maps


def print_rows(maps, r):
    m = len(maps[0])-1
    width = m.bit_length()
    records = []
    for rows in maps:
        for a, i, j, t in rows[1:]:
            assert (a == 0 and i == j == 0 and t % 8 == 0 or
                    a == 1 and 1 <= i <= m and j == 0 and t % 4 == 0 or
                    a == 2 and 1 <= i < j <= m)
            records.append(f"{a:02b}{i:0{width}b}{j:0{width}b}{t:04b}")
    raw = "".join(records)
    assert len(raw) == 2*m*(6+2*width)
    free = {(s,d,f,k):(s*m+d-1)*(6+2*width)+2+(f+1)*width-1-k
            for s,d,f,k in product(bits,range(25,28),bits,range(r))}
    assert len(set(free.values())) == len(free) and all(raw[i] == '0' for i in free.values())
    return raw, free


def decode(raw, m):
    w = m.bit_length()
    records = [raw[i:i+6+2*w] for i in range(0,len(raw),6+2*w)]
    rows = [(int(s[:2],2), int(s[2:2+w],2), int(s[2+w:-4],2), int(s[-4:],2))
            for s in records]
    return [Z]+rows[:m], [Z]+rows[m:]


def test(r):
    pins = list(product(bits,range(25,28),bits,range(r)))
    count = 0
    for k in pins:
        if k[0]:
            continue
        for pair in combinations([i for i in pins if i[1] != k[1]], 2):
            for a, b in product(bits, repeat=2):
                # Exercise both the dynamic and the fixed test.
                for fixed in bits:
                    maps = build(r,k,pair,(a,b),fixed)
                    m = len(maps[0])-1
                    raw, free = print_rows(maps,r)
                    for x, y, z in product(bits, repeat=3):
                        sample = dict(zip((*pair,k), (x,y,z)))
                        data = list(raw)
                        for idx, p in enumerate(pins):
                            data[free[p]] = str(sample.get(p,(idx ^ x ^ y ^ z) & 1))
                        S,P = decode(''.join(data),m)
                        bit = (x ^ a ^ (z & (1-fixed))) & (y ^ b ^ (z & (1-fixed)))
                        v = [0]*(m+1)
                        assert value(P,v) == v
                        for step in range(1, 5+bit):
                            w = value(S,v)
                            assert value(P,w) == v
                            assert w[2:7] == [int(i <= step) for i in range(1,6)]
                            v = w
                        assert v[1] == bit and value(P,value(S,v)) != v
                        count += 1
    return count


def widths():
    cases = 0
    for j in range(6,257):
        for m in ((1 << j)-1,1 << j,(1 << j)+1):
            ell = m.bit_length()
            r = max(1,ell-(ell-1).bit_length()-4)
            D = 1 << r
            B = ((24+D)//D)*D
            n, N = 2*r*(m-24-8*D), 2*m*(6+2*ell)
            assert B >= 25 and B+8*D-1 <= m and m-24-8*D >= 3
            assert 11*N - 4*(11*n//2-4*r-2) == 44*(m*(ell-r+3)+r*(24+8*D))+16*r+8
            cases += 1
    return cases


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    print("printed path cases", test(1), test(2))
    print("width checks", widths())
