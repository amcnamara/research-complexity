"""Finite controls for endpoint-dependent faults and two positive decoders."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def threshold_tail(p, n, k):
    return sum(comb(n, j)*p**j*(1-p)**(n-j) for j in range(k, n+1))


def law():
    # Three centers, three leaves each. A failed center takes all its leaves.
    # Ordered path failures between good leaves depend on the entire set
    # of surviving endpoints via the number of potential receivers.
    centers, leaves, threshold = 3, 3, 2
    beta, local, pair = F(1, 13), F(1, 20), F(1, 100)
    one = [comb(leaves, j)*local**j*(1-local)**(leaves-j)*(1-beta)
           for j in range(leaves+1)]
    one[-1] += beta
    early = beta+(1-beta)*threshold_tail(local, leaves, threshold)
    late = threshold_tail(1-(1-pair)**(centers*leaves-1), leaves, threshold)
    assert one[-1] > (beta+(1-beta)*local)**leaves
    moments = [F(0) for _ in range(centers+1)]
    counts = [F(0) for _ in range(centers+1)]
    for lost in product(range(leaves+1), repeat=centers):
        mass = prod(one[j] for j in lost)
        receivers = sum(leaves-j for j in lost if j < threshold)
        cost = 1-(1-pair)**max(0, receivers-1)
        risk = [1 if j >= threshold else threshold_tail(cost, leaves-j, threshold)
                for j in lost]
        for i in range(centers+1):
            moments[i] += mass*prod(risk[:i])
        for event in product((0, 1), repeat=centers):
            counts[sum(event)] += mass*prod(q if b else 1-q for b, q in zip(event, risk))
    assert sum(counts) == 1
    for j in range(1, centers+1):
        assert moments[j] <= (early+late)**j
        assert sum(counts[j:]) <= comb(centers, j)*(early+late)**j
    print("all three lost coherently vs independent",
          round(float(one[-1]), 6), round(float((beta+(1-beta)*local)**3), 6))
    print("endpoint-dependent subset tails", *(round(float(x), 7) for x in moments))


def encode(x, y):
    return x, x, y, y, x ^ y


def decode(flags):
    out = [0, 0]
    for x, y in product((0, 1), repeat=2):
        if sum(bool(f & (1 << b)) for f, b in zip(flags, encode(x, y))) >= 4:
            out[0] |= 1 << x
            out[1] |= 1 << y
    return tuple(out)


def decoder():
    # Flag subsets are 0 (silence), 1 (zero), 2 (one), 3 (both).
    checks = 0
    for x, y in product((0, 1), repeat=2):
        word = tuple(1 << a for a in encode(x, y))
        assert decode(word) == (1 << x, 1 << y)
        for faults in combinations(range(5), 1):
            for flags in product(range(4), repeat=5):
                safe = all(i in faults or f in (0, b)
                           for i, (f, b) in enumerate(zip(flags, word)))
                if safe:
                    left, right = decode(flags)
                    assert left in (0, 1 << x) and right in (0, 1 << y)
                    if all(i in faults or f for i, f in enumerate(flags)):
                        assert (left, right) == (1 << x, 1 << y)
                    checks += 1
    print("admissible local reply sets", checks)
    # Read one recovered symbol of an outer word. The preceding exhaustive
    # test permits replacing each retained center by a true flag or silence.
    tensor = 0
    for message in product((0, 1), repeat=4):
        outer = list(zip(encode(*message[:2]), encode(*message[2:])))
        for center in range(5):
            for bad in product(range(4), repeat=2):
                for exact in (True, False):
                    values = [bad if i == center else
                              tuple((1 << x) if exact or (i+j) % 2 else 0
                                    for j, x in enumerate(pair))
                              for i, pair in enumerate(outer)]
                    answer = sum((decode(row) for row in zip(*values)), ())
                    assert all(f in (0, 1 << x) for f, x in zip(answer, message))
                    if exact:
                        assert answer == tuple(1 << x for x in message)
                    tensor += 1
    print("two-level reply checks", tensor)


def growth():
    # n = s^3, exponent bounds using beta <= 20(n+1) 2^-s.
    for j in (128, 144, 160, 240):
        s = 2**j
        n, S, p, u = s**3, s**2, 2**64*s, 3*j+1
        a = (s+u-1)//u
        assert p*p <= n
        assert 7*(u-1)*a >= 6*s
        # beta and both leaf terms together <= 2^(u+6-s).
        # Sum with coarse risk, upper bound on log2 failure.
        exponent = 1+max(u+3-S, s*(j+64+u+6-s))
        assert 2*exponent <= -S
        for k in (1, (s+u-1)//u, s):
            Fmin = (128*3*n+s*k-1)//(s*k)
            assert s*k*Fmin >= 128*3*n
            assert Fmin*p*p <= (128*3+1)*2**128*n*s//k
        print("log n", 3*j, "log leaf count per trial", 128+2*j)


if __name__ == "__main__":
    law()
    decoder()
    growth()
