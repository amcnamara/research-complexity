"""Finite regression tests for the literal map, including all mixed data words."""
from itertools import product

ZERO, ONE = -1, -2


def family(s, r):
    """Print one constant or one selected copy per unary coordinate.

    Data order is x, y, a, b. A triple (j, l, h) uses the record l or h
    according to data bit j. A negative j denotes a fixed record.
    """
    q = 4*(s+r)
    m = 1 + 3*r + 2*q
    t, w, f, z, buf = 1, 1+r, 1+2*r, 1+3*r, 1+3*r+q
    S = [(-1, ZERO, ZERO)] * m
    P = S.copy()

    def fixed(name):
        return (-1, name, name)

    S[0] = fixed(t)
    P[0] = fixed(buf)
    for j in range(r):
        prev = t + (j-1) % r
        S[t+j] = fixed(ONE)
        S[w+j] = fixed(prev)
        S[f+j] = (2*s+j, prev, ZERO)
        P[t+j] = (2*s+r+j, w+j, f+j)
    # The root is X_1^0. Only accepted leaves refer back to it.
    for i in range(s+r):
        for p in (0, 1):
            j = 4*i+p
            nxt = z + 4*(i+1)+p if i+1 < s+r else (z if p == 0 else ZERO)
            if i < s:
                high = z + 4*(i+1)+(1-p)
                left, right = i, s+i
            else:
                high = z if p == 1 else ZERO
                left, right = s+i, s+r+i
            S[buf+j] = (left, nxt, z+j+2)
            S[buf+j+2] = (right, nxt, high)
    for j in range(q):
        P[z+j] = fixed(buf+j)
    return S + P


def serialize(spec, data):
    m = len(spec)//2
    ell = m.bit_length()
    records = []
    for i, low, high in spec:
        name = high if i >= 0 and data[i] else low
        if name < 0:
            records.append('0' + '0'*ell + ('10' if name == ONE else '00'))
        else:
            assert name < m
            records.append('1' + format(name+1, f'0{ell}b') + '01')
    return ''.join(records)


def decode(m, bits):
    """Recover records from the full binary names, arities and tables."""
    width = 3 + m.bit_length()
    assert len(bits) == 2*m*width
    out = []
    for i in range(0, len(bits), width):
        rec = bits[i:i+width]
        name = int(rec[1:-2], 2)
        if rec[0] == '0':
            assert name == 0 and rec[-1] == '0'
            out.append(ONE if rec[-2] == '1' else ZERO)
        else:
            assert 1 <= name <= m and rec[-2:] == '01'
            out.append(name-1)
    return out[:m], out[m:]


def apply(records, point):
    ext = point + (1, 0)
    return tuple(ext[i] for i in records)


def all_small_tails(S, P):
    """All 2^20 vertices at s=r=1, in parallel, independent of the path proof."""
    m = len(S)
    assert m == 20
    cols = []
    for i in range(m):
        step = 1 << i
        mask = ((1 << step)-1) << step
        for j in range(i+1, m):
            mask |= mask << (1 << j)
        cols.append(mask)
    full = (1 << (1 << m))-1
    ext = cols + [full, 0]
    succ = [ext[i] for i in S] + [full, 0]
    ok = full
    for j, i in enumerate(P):
        ok &= full ^ (succ[i] ^ cols[j])
    points = set()
    while ok:
        at = (ok & -ok).bit_length()-1
        points.add(tuple(at >> i & 1 for i in range(m)))
        ok &= ok-1
    return points


def check(s, r, data, S, P):
    m, q, z = len(S), 4*(s+r), 1+3*r
    assert m == 1+3*r+2*q
    root = (0,)*m
    u = apply(S, root)
    assert u != root and apply(P, root) == root == apply(P, u)
    ip = sum(data[i]*data[s+i] for i in range(s)) % 2
    disj = int(not any(data[2*s+j] and data[2*s+r+j] for j in range(r)))
    bad = ip ^ disj

    # On a tail, z equals the buffer updates, whose names are either
    # forward in this list, the root, or the constant zero.
    lab = [0]*q
    for j in reversed(range(q)):
        source = S[z+q+j]
        assert source in (ZERO, z) or z+j < source < z+q
        lab[j] = 0 if source == ZERO else 1 if source == z else lab[source-z]
    assert lab[0] == bad
    tails = {}
    for live, returned in product((0, 1), repeat=2):
        nodes = tuple(returned*x for x in lab)
        a = (returned,) + (live,)*r + (0,)*(2*r) + nodes + (0,)*q
        b = apply(S, a)
        mutual = apply(P, b) == a
        assert mutual == ((not live or disj) and (not returned or bad))
        if mutual:
            tails[a] = b
    if s == r == 1:
        assert set(tails) == all_small_tails(S, P)
    assert len(tails) == len(set(tails.values())) == (1+disj)*(1+bad)
    sources = set(tails)-set(tails.values())-{root}
    sinks = set(tails.values())-set(tails)
    assert len(sources) == bad*(1+disj)
    assert len(sinks) == 1 + bad*(1+disj)
    assert all(a[0] for a in sources)
    assert {a[0] for a in sources | sinks} == ({0, 1} if bad else {disj})
    for vertex in sources | sinks:
        assert ((apply(P, apply(S, vertex)) == vertex) !=
                (apply(S, apply(P, vertex)) == vertex))
    return ip, disj


def run(s, r):
    spec = family(s, r)
    m, n = len(spec)//2, 2*(s+r)
    base = serialize(spec, [0]*n)
    changes = []
    for j in range(n):
        word = serialize(spec, [int(i == j) for i in range(n)])
        changed = {i for i, (a, b) in enumerate(zip(base, word)) if a != b}
        assert changed and all(changed.isdisjoint(other) for other in changes)
        changes.append(changed)
    hist = [0]*4
    for data in product((0, 1), repeat=n):
        word = serialize(spec, data)
        diff = {i for i, (a, b) in enumerate(zip(base, word)) if a != b}
        assert diff == set().union(*(changes[i] for i in range(n) if data[i]))
        ip, disj = check(s, r, data, *decode(m, word))
        hist[2*ip+disj] += 1
    odd = (4**s-2**s)//2
    allowed = 3**r
    assert hist == [i*j for i in (4**s-odd, odd) for j in (4**r-allowed, allowed)]
    print(s, r, m, len(base), hist)
    return sum(hist)


if __name__ == '__main__':
    assert __debug__
    print("s r vertex-bits printed-bits counts[00,01,10,11]")
    count = sum(run(s, r) for s in range(1, 4) for r in range(1, 7-s))
    print(count, "assignments checked")
