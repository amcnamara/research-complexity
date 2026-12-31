"""Exact finite witnesses for failure.md. Only the listed test prices are checked."""
from itertools import combinations
from math import isqrt

# First 65 primes, enough for every test below.
primes = [p for p in range(2, 314) if all(p % a for a in range(2, isqrt(p) + 1))]
assert len(primes) == 65
scales = (60, 30, 21, 20, 19, 15, 12, 6, 0)  # t = numerator / 60
for n in range(2, 9):
    r = n.bit_length() - 1
    k, d = 1 << r, n - r
    P = set(range(d))
    words = range(1 << n)
    ones = (1 << n) - 1
    S = {a << d for a in range(k)}
    pairs = list(combinations(range(n), 2))
    start = n + len(pairs)
    D = start
    offsets = {}
    for p in primes[:n*n + 1]:
        offsets[p] = D
        D += (n+1)*p
    indicators = {base + (n+1)*a for p, base in offsets.items() for a in range(p)}
    supports = {}
    for x in words:
        bits = {i for i in range(n) if x >> i & 1}
        col = bits | {n+j for j, (a, b) in enumerate(pairs) if {a, b} <= bits}
        for p, base in offsets.items():
            ind = base + (n+1)*(x % p)
            col.add(ind)
            col.update(ind+1+i for i in bits)
        supports[x] = col
    used = set.union(*(supports[x] for x in S))
    M = set(range(start, D)) - used
    assert M and P.isdisjoint(used)
    extra = {}
    for x in S:
        private = (supports[x] & indicators) - set.union(*(supports[y] for y in S - {x}))
        i = min(private)
        assert all((i+1+j in used) == bool(x >> j & 1) for j in range(n))
        extra[i] = D - len(supports[x])
    assert len(extra) == k and all(0 <= v < D for v in extra.values())
    # Check each Boolean union assertion directly for the entire word table.
    for x, col in supports.items():
        assert ((col & indicators).isdisjoint(M)) == (x in S)
        if x in S:
            assert len(col) + sum(extra.get(i, 0) for i in col) == D
        else:
            assert col & P and col & M

    # Dense prices are represented by integer numerators over 60*unit.
    unit = 32*D**2
    for a, bump in [(20, 1)] + [(a, 0) for a in scales]:
        T = max(a, 60-a)*unit
        z = -(a-bump)*unit
        s = min(T, max(0, 2*T+4*z))
        assert (s == 0) == (a >= 20 and not bump)
        assert (s == T) == (a <= 12)
        if bump:
            assert s == 4*unit and s <= T//2
        w = [-a*(1+extra.get(i, 0)) for i in range(D)]
        for i in P:
            w[i] = -(60-a)*unit
        for i in M:
            w[i] = z
        assert max(map(abs, w)) == T
        assert all(w[i] >= -T//32 for i in used)
        for i in range(start, D):
            assert min(T, max(0, 2*T + 4*w[i])) == (T if i in used else s)
        assert all(v <= 0 for v in w)
        if a == 0:
            silent_mask = {i for i in range(start, D) if min(T, max(0, 2*T + 4*w[i])) == T}
        if a == 20:
            assert all(v < 0 for v in w)
        true = -a*D
        ties = set()
        for x, col in supports.items():
            score = sum(w[i] for i in col)
            assert score <= true
            if score == true:
                ties.add(x)
        assert ties == S and len(ties) == k
        # Upper bound per slot, taking every possible Boolean starting member.
        # Use the forced prefix value and the smallest allowed true-feature
        # value. All other contributions are nonpositive.
        for x in S:
            bound = sum(max(-(T-s), min(T-s, w[i])) for i in supports[x])
            bound += sum(max(-s, min(s, w[i])) for i in P)
            if 2*s <= T:
                assert bound == true - d*s
            assert (bound == true) if s == 0 else (bound < true)
            if s == T:
                actual = sum(w[i] for i in supports[ones])
                assert actual <= bound
                if a == 0:
                    assert actual == -d*T
    # At both unit prefix signs all tag prices are zero. Verify the actual
    # readout and every bucket's all-ones candidate, including its checks.
    for i in indicators:
        assert i in silent_mask
        assert sum(1 << j for j in range(n) if i+1+j in silent_mask) == ones
    assert len(supports[ones] & indicators & silent_mask) == n*n+1
    for sign in (-1, 1):
        target = 0 if sign == -1 else d
        winners = S if sign == -1 else {x + (1 << d)-1 for x in S}
        for x, col in supports.items():
            true_score = sign*len(P & col)
            assert true_score <= target and (true_score == target) == (x in winners)
        assert len(winners) == k
        assert sign*len(P & supports[ones]) == sign*d
        if sign == 1:
            assert ones in winners and any(d not in supports[x] for x in winners)
    print(f"n={n} D={D} k={k} buckets={len(indicators)} zero-tag gap={-d}")
