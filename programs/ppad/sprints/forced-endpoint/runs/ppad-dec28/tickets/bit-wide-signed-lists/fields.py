"""Finite controls for the two operations and loss estimates. Exact integers."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product


def spaces(n):
    start = frozenset([0])
    known, pending = {start}, [start]
    while pending:
        u = pending.pop()
        for v in range(1 << n):
            if v in u:
                continue
            w = u.union(x ^ v for x in u)
            if w not in known:
                pending.append(w)
                known.add(w)
    return known


def dimension(u):
    return len(u).bit_length()-1


def project(u, i):
    return frozenset((x & ((1 << i)-1)) | ((x >> (i+1)) << i) for x in u)


def exercise(n, a, b):
    # u = a/b = exp(-δ/8). These larger fields make both moves observable
    # on five bits. For a=255 the field also allows a nonempty short set.
    u = Q(a, b)
    counts = Counter()
    states = spaces(n)
    assert len(states) == 374

    @cache
    def data(k, L):
        words = range(1 << k)
        weights = [a**(16*x.bit_count()) * b**(16*(k-x.bit_count())) for x in words]
        Z = [sum(weights[x ^ y] for x in L) for y in words]
        potential = Q(Z[0], len(L)*b**(16*k)) / u**dimension(L)
        assert 0 < potential <= 1  # exp(-Φ)
        low = [i for i in range(k) if
               8*sum(weights[x] for x in L if x >> i & 1) > Z[0]]
        close = [x for x in words if x not in L and Z[x]*b > a*Z[0]]
        for i in range(k):
            # A raw single flip has cost at most the cost of its clean copy.
            assert Z[1 << i]*b**16 >= Z[0]*a**16
        return Z, potential, low, close

    @cache
    def trace(k, L, first_add):
        Z, merit, remove, add = data(k, L)
        if not remove and not add:
            assert all(a*Z[0] >= b*z for i, z in enumerate(Z) if i not in L)
            return k, L, ""
        if add and (first_add or not remove):
            x = add[0]
            j, W, step = k, L.union(y ^ x for y in L), "+"
            assert dimension(W) == dimension(L)+1
        else:
            j, W, step = k-1, project(L, remove[0]), "-"
            assert dimension(W) in (dimension(L)-1, dimension(L))
        higher = data(j, W)[1]
        # Every move must improve exp(-Φ) by at least exp(δ/16).
        assert higher**2*u >= merit**2
        k2, L2, history = trace(j, W, first_add)
        return k2, L2, step+history

    for L in states:
        Z, _, remove, add = data(n, L)
        counts["both"] += bool(add and remove)
        for prefer in (True, False):
            k, W, steps = trace(n, L, prefer)
            counts["projections"] += steps.count("-")
            counts["additions"] += steps.count("+")
            counts["nontrivial_survivors"] += len(W) > 1
            counts["mixed"] += "+" in steps and "-" in steps
            assert u**len(steps) * 4**dimension(L) >= 1
            assert n-k == steps.count("-")
        # Check the dual character expression, monotonicity, and the
        # triangle inequality on all differences, with no independent bits.
        dual = [y for y in range(1 << n)
                if all(not ((x & y).bit_count() % 2) for x in L)]
        weights = {y: (b**16-a**16)**y.bit_count() *
                   (b**16+a**16)**(n-y.bit_count()) for y in dual}
        norm = sum(weights.values())
        doubled = [a**(32*x.bit_count()) * b**(32*(n-x.bit_count()))
                   for x in range(1 << n)]
        at2 = [sum(doubled[x ^ y] for x in L) for y in range(1 << n)]
        for x in range(1 << n):
            assert Z[x]*norm == Z[0]*sum((-1)**((x & y).bit_count())*v
                                        for y, v in weights.items())
            assert at2[x]*Z[0] <= Z[x]*at2[0]
            for y in range(1 << n):
                assert Z[0]-Z[x ^ y] <= 2*Z[0]-Z[x]-Z[y]
                counts["triangles"] += 1
    print("exp(-δ/8), spaces, controls", u, len(states), dict(counts))


def repeated():
    # Four blocks of 32 equal signs, with even parity across the four
    # block bits. β=8 log(1025/1024). Thus β*8 <= 1/16. Enumerate all
    # flip *multiplicities* by block, including 8 flips in just one block.
    a, b = 1024, 1025
    size, blocks = 32, 4
    # Increase the block length until all means are >= 3/4.
    words = [w for w in range(1 << blocks) if w.bit_count() % 2 == 0]
    while True:
        n = size*blocks
        weights = [a**(16*k)*b**(16*(n-k)) for k in range(n+1)]
        z = sum(weights[size*w.bit_count()] for w in words)
        if 8*sum(weights[size*w.bit_count()] for w in words if w & 1) <= z:
            break
        size *= 2
    tested = 0
    for flips in product(range(9), repeat=blocks):
        s = sum(flips)
        if not 1 <= s <= 8:
            continue
        after = sum(weights[sum(size-j if w >> i & 1 else j
                                for i, j in enumerate(flips))] for w in words)
        assert after*b**(8*s) <= z*a**(8*s)
        tested += 1
    print("repeated block length, short inversion profiles", size, tested)


def scales():
    for K in range(64, 4097):
        ell = K.bit_length()
        t = 64*K*ell
        N = 1 << ((t-1).bit_length()+24)
        h = N.bit_length()+13
        q = N//(64*4097)//8
        n, m = 1 << K, K+3
        M = 1 << m
        W = (m//h)*M//(16384*N)
        S = 512*(2*m-1)*(M//2)
        assert q >= 7*t and 4096*N <= n
        assert W*2**49*t*(39+t.bit_length()) >= S
        assert W*2**(t//(2*K)) > 1024*K*2112*S
        # For δ=1/d, β <= 2/d, ε=1/(128K), R* <= 32 log2(d) <= P.
        d = t << 80
        P = 32*d.bit_length()
        assert 48*2*128*K*2 <= d
        assert 12*2*P*128*K*128 <= d
        assert 512*(48*128*K)**2*128 <= d**7
        assert 64*2*P*128*K*2 <= d
        assert 16*d*64 <= t*2**90
        if K == 256:
            assert W == 2**205
    print("finite estimates for n=2^K, 64 <= K <= 4096, W at K=256 is 2^205")


if __name__ == "__main__":
    exercise(5, 31, 32)
    exercise(5, 255, 256)
    repeated()
    scales()
