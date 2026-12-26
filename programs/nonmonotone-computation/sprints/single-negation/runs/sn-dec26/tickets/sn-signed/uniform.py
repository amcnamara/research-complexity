"""Small exact-arithmetic controls for error.md. Only the proof treats growing d."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, isqrt


def subsets(s):
    t = s
    while t:
        yield t
        t = (t - 1) & s


def monotone(m):
    """Increasing truth tables, indexed by the support of a word."""
    for table in product((0, 1), repeat=1 << m):
        if all(table[s & (s-1)] <= table[s] and
               all(table[s ^ (1 << i)] <= table[s] for i in range(m) if s & (1 << i))
               for s in range(1, 1 << m)):
            yield table


def rank_tests():
    # Test both polarities of one shared switch, allowing different monotone
    # downstream functions on each wire. Include pairs of wires with rejoining uses.
    tables = list(monotone(3))
    assert len(tables) == 20
    tails = [(lo, hi) for lo in tables for hi in tables if all(x <= y for x, y in zip(lo, hi))]
    count = 0
    for guard in tables:
        for first, second in product(tails, repeat=2):
            h = [(first[1-guard[s]][s], second[1-guard[s]][s]) for s in range(8)]
            rho = [3*guard[s]+sum(h[s]) for s in range(8)]
            assert max(rho) < 6
            for s in range(1, 8):
                assert all(rho[t] < rho[s] or (rho[t] == rho[s] and h[t] == h[s])
                           for t in (*subsets(s), 0))
            # Compare each singleton group with the parent. If no rank
            # drops to a child, all nonempty unions have that same word.
            if all(rho[t] == rho[7] for t in (1, 2, 4)):
                assert len(set(h[1:])) == 1
            # Delete the last NOT. On independent helper tests (including
            # negatives), substitution selects exactly one decoded bank.
            for s in range(8):
                banks = (first[0][s], second[0][s], first[1][s], second[1][s], guard[s])
                assert h[s] == (banks[:2] if banks[4] else banks[2:4])
            count += 1
    print("one-NOT two-output rank and bank tables:", count)


def polynomial(a, b, d, eps):
    """Return p(t) as coefficients in t/d, low to high, over the rationals."""
    sq = Q(2*b, a) / eps
    m = isqrt(sq.numerator // sq.denominator)
    m += (m*m < sq)
    slope, bias = -Q(d, b), 1+Q(a, b)
    prev, cur = [Q(1)], [bias, slope]
    for _ in range(1, m):
        nxt = [Q(0)] * (len(cur)+1)
        for j, v in enumerate(cur):
            nxt[j] += 2*bias*v
            nxt[j+1] += 2*slope*v
        for j, v in enumerate(prev):
            nxt[j] -= v
        prev, cur = cur, nxt
    assert cur[0] >= 1 + m*m*Q(a, b)
    p = [-x/cur[0] for x in cur]
    p[0] += 1
    assert not p[0] and sum(map(abs, p)) <= 1+Q(7*d, b)**m
    return p


def apply_poly(p, x):
    y = 0
    for c in reversed(p):
        y = y*x+c
    return y


def chebyshev():
    tested = 0
    for eps in (Q(1, 3), Q(1, 10), Q(9, 10)):
        for d in range(1, 12):
            for a in range(1, d+1):
                for b in range(a, d+1):
                    p = polynomial(a, b, d, eps)
                    for t in range(a, b+1):
                        assert abs(apply_poly(p, Q(t, d))-1) <= eps/2
                        tested += 1
    # Check the precise four intervals when H = 16 and alpha = 4.
    endpoints = (1, 4, 16, 64, 65536)
    degrees = []
    for a, b in zip(endpoints, endpoints[1:]):
        p = polynomial(a, b, endpoints[-1], Q(1, 3))
        degrees.append(len(p)-1)
        for t in (a, (a+b)//2, b):
            assert abs(apply_poly(p, Q(t, endpoints[-1]))-1) <= Q(1, 6)
    print("rational count evaluations, four-bin degrees:", tested, degrees)


def merged():
    # Exercise actual signed coefficients on a small four-bin example.
    # Integer boundaries here are chosen for exhaustive testing.
    d = 10
    bins = ((1, 1), (2, 3), (4, 6), (7, 10))
    columns = {}
    for i, (a, b) in enumerate(bins):
        p = polynomial(a, b, d, Q(1, 3))
        # Multiplication by t/d adjoins a uniformly chosen pair to the raw set.
        power = {0: Q(1)}
        for c in p[1:]:
            nxt = {}
            for s, val in power.items():
                for j in range(d):
                    key = s | (1 << j)
                    nxt[key] = nxt.get(key, 0) + val/d
            power = nxt
            for s, val in power.items():
                columns[i, s] = columns.get((i, s), 0) + c*val
        assert sum(abs(v) for (code, _), v in columns.items() if code == i) <= sum(map(abs, p))
    columns = {key: v for key, v in columns.items() if v}
    assert all(s for _, s in columns)
    assert min(columns.values()) < 0
    for s in range(1 << d):
        t = s.bit_count()
        b1, b2, b3 = (t >= a for a, _ in bins[1:])
        i = 2*b2 + (b3 or (b1 and not b2))
        output = sum(columns.get((i, z), 0) for z in subsets(s))
        assert abs(output - bool(t)) <= Q(1, 6)
    print("merged columns, graph evaluations:", len(columns), 1 << d)


def false_inputs():
    # Fixed y. The raw tests can have either polarity and need not imply a hit.
    tests = 0
    for d in range(1, 5):
        bases = [sum(1 << (2*i+bit) for i, bit in enumerate(bits))
                 for bits in product((0, 1), repeat=d)]
        for literals in product((None, 0, 1), repeat=2*d):
            pos = sum(1 << i for i, v in enumerate(literals) if v == 1)
            neg = sum(1 << i for i, v in enumerate(literals) if v == 0)
            touched = sum(bool((pos | neg) & (3 << (2*i))) for i in range(d))
            def accepts(x):
                return (x & pos == pos) and not (x & neg)
            diff = sum(accepts(x) != accepts(x | (3 << (2*i)))
                       for x in bases for i in range(d))
            assert diff <= len(bases)
            if touched:
                assert diff <= touched * (1 << (d-touched+1))
            tests += 1
    for u, v in product((0, 1), repeat=2):
        assert u - u*(1-v) == u*v
    print("unrestricted literal columns at common false bases:", tests)


def tree():
    samples = 0
    for k in (2, 3, 4):
        for depth in range(1, 4):
            leaves = k**depth
            for d in (4*leaves, 5*leaves+1):
                for i in range(depth+1):
                    count = k**i
                    m = leaves // count
                    for w in range(d+1):
                        # Average of (1/2+2P I) over the uniform node set.
                        upper = sum(comb(w, j)*comb(d-w, m-j)*(4*count+1)**j
                                    for j in range(min(m, w)+1))
                        assert upper <= comb(d, m)*2**w
                        samples += 1
    assert all(k**(k-1) <= 3**k * factorial(k-1) for k in range(1, 101))
    print("node expectation bounds:", samples)


if __name__ == "__main__":
    tree()
    false_inputs()
    chebyshev()
    merged()
    rank_tests()
