"""Finite checks of local feasibility and the binary cycle construction.

All table sets are literal bit masks on the small finite domains below.
No graph or circuit search is used.
"""
from itertools import product


def one_port(n, m):
    rows = list(product(range(m), repeat=n))
    words = range(1 << n)
    tables = range(1 << (n * m))
    misses = range(1, 1 << len(words))
    bits = (1 << n) - 1
    fixed = {}
    for X in misses:
        ones = zeros = bits
        for x in words:
            if X >> x & 1:
                ones &= x
                zeros &= ~x
        fixed[X] = ones, zeros
    picked = {}
    for a in rows:
        masks = [0] * len(words)
        for b in tables:
            z = sum(((b >> (m*i + a[i])) & 1) << i for i in range(n))
            masks[z] |= 1 << b
        picked[a] = [0] + [sum(masks[x] for x in words if X >> x & 1)
                            for X in misses]

    # A bit set here means that some row of the given sign forces agreement
    # on this table. Opposite demands on the same table are the only obstruction.
    def demands(side):
        need = [0] * (len(misses) + 1)
        for a in side:
            need = [x | y for x, y in zip(need, picked[a])]
        return need

    checked = legal = 0
    for split in range(1, (1 << len(rows)) - 1):
        pos = {a for j, a in enumerate(rows) if split >> j & 1}
        plus = demands(pos)
        minus = demands(set(rows) - pos)
        symmetric = m == 2 and all(tuple(1-j for j in a) in pos for a in pos)
        support = 0
        if symmetric:
            for i in range(n):
                if any(a[:i] + (1-a[i],) + a[i+1:] not in pos for a in pos):
                    support |= 1 << i
        for X in misses:
            p1, p0 = fixed[X]
            for Y in misses:
                q1, q0 = fixed[Y]
                actual = not (plus[X] & minus[Y])
                forced = (p1 & q0) | (p0 & q1)
                assert actual == (symmetric and not (support & ~forced))
                legal += actual
                checked += 1
    print("local (n,m) pairs feasible", (n,m), checked, legal)
    return checked, legal


def cycle(k):
    # One edge of odd parity, the rest even. Duplicate even-indexed edges.
    edges = [(i, (i+1) % k, 0, int(i == 0)) for i in range(k)]
    ports = [(e, pol) for i,e in enumerate(edges)
             for pol in ([1,0] if i % 2 == 0 else [1])]
    assert len(ports) == k + (k+1)//2
    pairs = differences = 0
    for b in product(list(product((0,1), repeat=2)), repeat=k):
        q = []
        for (i,j,u,v),pol in ports:
            if b[i][0] == b[i][1]:
                q.append(pol ^ u ^ b[i][0])
            elif b[j][0] == b[j][1]:
                q.append(pol ^ v ^ b[j][0])
            else:
                q.append(u ^ v ^ b[i][0] ^ b[j][0])
        for a in product((0,1), repeat=k):
            z = [tab[r] for tab,r in zip(b,a)]
            p = [a[i] ^ a[j] for (i,j,_,_),_ in ports]
            assert p != q
            for r, ((i,j,u,v),pol) in enumerate(ports):
                if p[r] != q[r]:
                    # For this extremal relation the indicated pattern is
                    # exactly the set where the signed singleton label fails.
                    assert (z[i],z[j]) != (u ^ pol ^ p[r], v ^ pol ^ p[r])
                    differences += 1
            pairs += 1
    print("cycle k ports pairs signed differences", k, len(ports), pairs, differences)


if __name__ == "__main__":
    for nm, expected in [((2,2),(3150,8)), ((2,3),(114750,0)),
                         ((3,2),(16516350,280))]:
        assert one_port(*nm) == expected
    for k in range(2,6):
        cycle(k)
