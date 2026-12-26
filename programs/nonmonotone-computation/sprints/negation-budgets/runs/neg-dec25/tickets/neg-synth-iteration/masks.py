"""Exact finite controls for masks.md. All parameters are integers."""
from functools import lru_cache
from itertools import product
from math import comb


def masks(m, s, a):
    """Actual columns at an a-threshold with avoidance contexts.

    Include all mask sizes through s, even zero. The threshold gate in
    the proof needs only the s-sets. Adding all smaller sets tests that
    none spoils the minimality argument.
    """
    sub = [x for x in range(1 << m) if x.bit_count() <= s]
    full = [x for x in sub if x.bit_count() == s]
    proofs = [x for x in range(1 << m) if x.bit_count() == a]
    cols = {A: frozenset(x for x in proofs if not A & x) for A in sub}
    assert len(set(cols.values())) == len(sub)
    for A in full:
        assert cols[A] and not any(cols[B] < cols[A] for B in sub)
    assert len(full) == comb(m, s)

    # Adjoin a product of two independent reads of that very gate.
    # For a fixed mask A the two factors are actual columns since either
    # sibling can be fixed to a proof avoiding A.
    primes = set()
    for c in cols.values():
        combined = frozenset().union(*(d for d in cols.values() if d < c))
        if c != combined:
            primes.add(c)
    pairs = 0
    for A, c in cols.items():
        covered = frozenset().union(*(d for d in primes if d <= c))
        assert c == covered
        for x, y in product(proofs, repeat=2):
            assert (not A & (x | y)) == (x in covered and y in covered)
            pairs += 1
    return len(full), pairs


def monotone(m):
    for bits in range(1 << (1 << m)):
        if all((bits >> x & 1) <= (bits >> (x | (1 << i)) & 1)
               for x in range(1 << m) for i in range(m)):
            yield frozenset(x for x in range(1 << m) if bits >> x & 1)


def clips(m, f, r, s, c):
    # A signed test with one complete term per accepted word. All raw
    # supports of lower proofs are stored, retaining nonminimal ones too.
    a = 2*r-s
    all_bits = (1 << m)-1
    units = [1 << i for i in range(m)]

    def threshold(live, cut):
        return {x for x in range(1 << m) if x & live == x and x.bit_count() == cut}

    @lru_cache(None)
    def lower(depth, erased):
        live = all_bits ^ erased
        if not depth:
            return threshold(live, c)
        high = threshold(live, c+depth)
        low = threshold(live, c)
        for word in f:
            if word & erased:
                continue
            term = {word | x for x in low}
            for bit in units:
                if not word & bit:
                    term = {x | y for x in term for y in lower(depth-1, erased | bit)}
            high.update(term)
        return high

    root = lower(a, 0)

    def through_cut(raw, erased, remaining, drop):
        if not remaining:
            possible = raw if drop else raw & ~erased
            return any(v & possible == v for v in root)
        live = raw & ~erased
        bank = sum(bit for bit in units
                   if through_cut(raw, erased | bit, remaining-1, drop))
        signed = any((live & w == w) and (bank | w == all_bits) for w in f)
        # Add the alternative x_i AND y_i only above the cut.
        signed |= bool(live & bank)
        k = live.bit_count()
        return k >= c+a+remaining or (k >= c and signed)

    bad = 0
    for raw in range(1 << m):
        k = raw.bit_count()
        expected = k >= c+2*r or (k >= c and raw in f)
        assert through_cut(raw, 0, s, False) == expected
        bad += through_cut(raw, 0, s, True) != expected
    return bad


def split(p, j, L):
    K = 1 << p
    D = L//(8*(p+1))
    T = 6*(K-1)+1
    M = T*((K*K*D-1)//T)
    r = D << j
    q = 2*p-j
    floor = ((M**(r-4)).bit_length()-1)//(q+2)
    s0 = max(0, 2*r-floor)
    low, s1 = 0, r
    need = M**(r+3)
    while s1-low > 1:
        mid = (low+s1)//2
        if comb(M, mid)**3 >= need:
            s1 = mid
        else:
            low = mid
    assert comb(M, low)**3 < need <= comb(M, s1)**3
    s = max(s0, s1)
    a = 2*r-s
    assert 1 <= s <= r <= a
    assert comb(M, s)**3 >= need
    assert (1 << (a*(q+2))) <= M**(r-4)
    assert (M <= r << q) and a+s <= M
    return int(s0 > s1)


if __name__ == '__main__':
    prime = relations = 0
    for size in range(2, 8):
        for width in range(1, size):
            for cut in range(1, size-width+1):
                hits, pairs = masks(size, width, cut)
                prime += hits
                relations += pairs
    print('minimal columns, pair checks', prime, relations)
    words = mismatches = 0
    for size in range(2, 5):
        for truth in monotone(size):
            for radius in range(1, size//2+1):
                for top in range(1, radius+1):
                    for offset in range(size+1):
                        words += 1 << size
                        mismatches += clips(size, truth, radius, top, offset)
    assert mismatches
    print('clipped word checks, errors on dropping avoidance', words, mismatches)
    splits = [split(p, j, L) for p in [13, 14] for j in range(6)
              for L in [1 << p, (1 << (p+1))-1]]
    splits.append(split(13, 8, 1 << 13))
    assert min(splits) == 0 and max(splits) == 1
    print('integer splits, s0 > s1', len(splits), sum(splits))
