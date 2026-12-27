"""Small adaptive supports and exact checks of the short-interval argument."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def run(r, switch, t, d):
    """One permanently popular first address. Later queries branch or repeat."""
    old, ones, out = {}, 0, 0
    i = 0
    for step in range(t):
        if i not in old:
            old[i] = switch(i)
            ones += old[i]
            if ones > d:
                return 1, set(old), True
        z = old[i]
        out ^= z
        if step == 1 and r % 3 == 0 and z == 0:
            break
        if step == 2 and z:
            continue
        i = 1+4*(r % 2)+((2*i+r+step+3*z) % 4)
    return (-1)**out, set(old), False


def weight(bits, p):
    return p**sum(bits)*(1-p)**bits.count(0)


def check(t, d):
    ranks = range(11)
    domain = list(product((0, 1), repeat=9))
    possible = []
    for r in ranks:
        support = set()
        for bits in domain:
            support.update(run(r, bits.__getitem__, t, d)[1])
        assert len(support) <= (t+1)**(d+2)
        possible.append(support)
    hits = [sum(i in a for a in possible) for i in range(9)]
    frozen = {i for i in range(9) if hits[i] == len(ranks)}
    assert 0 in frozen and len(frozen) < 9
    variables = [i for i in range(9) if i not in frozen]
    overlap = sum(bool((a & b)-frozen) for a in possible for b in possible)
    assert 0 < overlap < len(ranks)**2
    assert overlap <= sum(hits[i]**2 for i in variables)
    p = Q(1, 5)
    actual = second = exits = Q(0)
    for bits in product((0, 1), repeat=len(variables)):
        table = dict.fromkeys(frozen, 0)
        table.update(zip(variables, bits))
        s = stop = 0
        for r in ranks:
            sign, addresses, flag = run(r, table.__getitem__, t, d)
            assert addresses <= possible[r]
            s += sign
            stop += flag
        a = Q(s, len(ranks))
        actual += weight(bits, p)*a
        second += weight(bits, p)*a*a
        exits += weight(bits, p)*stop/len(ranks)
    assert second-actual**2 <= Q(overlap, len(ranks)**2)
    assert exits <= comb(t, d+1)*p**(d+1)
    # Redraw only on the first visit to an unfrozen address. Pad the bit stream.
    P = [Q(0) for _ in range(t+1)]
    for bits in product((0, 1), repeat=t):
        s = 0
        for r in ranks:
            stream = iter(bits)
            s += run(r, lambda i: 0 if i in frozen else next(stream), t, d)[0]
        j = sum(bits)
        for k in range(j, t+1):
            P[k] += Q(s*(-1)**(k-j)*comb(t-j, k-j), len(ranks))
    assert sum(c*p**k for k, c in enumerate(P)) == actual
    assert all(abs(c) <= 2**k*comb(t, k) for k, c in enumerate(P))
    return len(frozen), overlap, exits


def witness(d):
    # Fourier weights in one lobe, the two symmetric lobes contribute equally.
    terms = [(2*d+j, Q(d-abs(j), d)) for j in range(1-d, d)]
    assert min(j for j, w in terms) > d and sum(w for j, w in terms) == d
    value = sum(2*w/(4*j*j-1) for j, w in terms)  # absolute pairing times pi
    assert value >= Q(1, 18*d)


if __name__ == "__main__":
    for t, d in ((3, 1), (5, 1), (5, 2), (5, 5)):
        print(t, d, check(t, d))
    for d in range(1, 257):
        witness(d)
    for n in range(4097):
        # Finite truncation in (6), checked without rounding a root.
        partial = sum(min(n, 4**j) << (12-j) for j in range(1, 13))
        assert partial**2 <= (16*n) << 24
    print("256 Fourier tests, 4097 truncated moment sums")
