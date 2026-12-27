"""Finite translation, coordinate, occupancy and lookup checks for patch.md."""
from itertools import combinations
from random import Random


def counts():
    tests = enough = 0
    for mask in range(1 << 16):
        loads = [sum((mask >> (4*i + j)) & 1 for i in range(4)) for j in range(4)]
        pairs = [sum((mask >> (4*i+j)) & (mask >> (4*(i ^ r)+j)) & 1
                     for i in range(4) if i < (i ^ r) for j in range(4))
                 for r in range(1, 4)]
        z = sum(loads)
        assert sum(t*(t-1) for t in loads) == 2*sum(pairs)
        if z >= 8:
            assert 4*4*4*max(pairs) >= z*z
            enough += 1
        if mask == 0x1111:  # All free positions can lie in one suffix.
            assert pairs == [2, 2, 2]
        if mask == 0x8421:  # One free per column yields no pair.
            assert pairs == [0, 0, 0]
        tests += 1
    print("translation supports, mean at least two", tests, enough)


def embeddings():
    # Three-bit prefixes. The image has dimension two. A basis is ordered
    # with its first vector equal to the desired translation.
    cubes = [(b, a, c) for b in range(8) for a in range(1, 8)
             for c in range(1, 8) if c != a]
    images = []
    recovered = 0
    for b, a, c in cubes:
        P = [b, b ^ a, b ^ c, b ^ a ^ c]
        images.append(P)
        bits = next((1 << i) + (1 << j) for i, j in combinations(range(3), 2)
                    if len({p & ((1 << i) + (1 << j)) for p in P}) == 4)
        inv = {p & bits: k for k, p in enumerate(P)}
        for x in range(8):
            i = inv[x & bits]
            assert (P[i] == x) == (x in P)
            assert (P[i] ^ a) == P[i ^ 1]
            assert P[i ^ 1] >> 3 == 0
            assert i//2 == (i ^ 1)//2
            recovered += 1

    for i, j in combinations(range(4), 2):
        n = {}
        for P in images:
            item = P[i], P[j]
            n[item] = n.get(item, 0) + 1
        assert len(n) == 8*7 and len(set(n.values())) == 1

    rng = Random(544)
    for _ in range(128):
        rows = [rng.randrange(5) for _ in range(8)]
        costs = [rng.randrange(12) for _ in range(8)]
        mean_num = sum(rows)
        size = len(images)
        totals = [sum(rows[i] for i in P) for P in images]
        assert 2*sum(totals) == mean_num * size
        assert 7 * sum((2*t-mean_num)**2 for t in totals) == (
            size * (8*sum(x*x for x in rows) - mean_num**2))
        assert 2*sum(sum(costs[i] for i in P) for P in images) == size*sum(costs)
    print("embeddings, input recoveries, joint experiments", len(images), recovered, 128)


def lookup():
    # Explicit conservative bill. The examples are scaled to show the
    # row-width loss, not to yield a uniform threshold for the theorem.
    for ell in (128, 256, 512, 1024, 2048, 4096, 8192, 16384):
        logell = ell.bit_length()-1
        m, a = 2*ell+logell, ell
        s = 1 << ell
        n = 1 << (ell//2)
        u, R = ell-2*logell, ell**2
        M = (s*(u-24)//(m*R))*R
        h = (R+u-1)//u
        bill = 20*(n*a+(a-1+m)**2) + (M//R+R)*a + 1 + h*(1 << u)
        bill += m*(M//R)*(h+1)
        assert 0 < M < s and bill <= s
        # density s^(-3/8), with B=s^2 ell
        mean = s*(1 << (ell//4))*ell//16
        p = (M-(4*M+mean-1)//mean)*(mean.bit_length()-2)
        charge = 2*p-s*ell-10*s
        assert (charge > 0) == (ell >= 256)
        print("log s, bill/s, forced/H per mille", ell,
              (1000*bill)//s, (1000*charge)//(s*ell))


if __name__ == "__main__":
    counts()
    embeddings()
    lookup()
