"""Exact tests of overlapping thresholds, hybrid losses and low-mean slices."""
from collections import Counter
from functools import cache
from math import comb


def ones(x):
    while x:
        b = x & -x
        yield b
        x -= b


@cache
def carry(q, a):
    # The first q inputs supply one root bit and a fresh bit per fork.
    queue = [a & 1]
    for i in range(1, q):
        b, c = (a >> i) & 1, queue.pop(0)
        queue.extend((c & b, c | b))
    mask = sum(b << i for i, b in enumerate(queue))
    assert mask.bit_count() == a.bit_count()
    return mask


def descent(q, a):
    """Every present control loses one carry. The destination need not be unique."""
    c = carry(q, a)
    dest = [0]*q
    for bit in ones(a):
        new = carry(q, a ^ bit)
        changed = c ^ new
        assert changed.bit_count() == 1 and c & changed
        dest[changed.bit_length()-1] += 1
    assert sum(dest) == a.bit_count()
    return dest


def counts(q):
    # Require the middle positive rank in every block and its duplicate.
    # For a tight block, all private ones and exactly the controls routed
    # to its carry are pivotal. Count their union without overcounting.
    P = q*(q+1)
    h, need = q//2+1, (P+7)//8
    both = accepted = collisions = max_load = 0
    for a in range(1 << q):
        mask = carry(q, a)
        load = descent(q, a)
        collisions += max(load) > 1
        max_load = max(max_load, max(load))
        hist = [1]+[0]*need
        for i, w in enumerate(load):
            at = h-((mask >> i) & 1)
            tight = comb(q, at)
            above = sum(comb(q, j) for j in range(at+1, q+1))
            new = [v*above for v in hist]
            for j, v in enumerate(hist):
                new[min(need, j+at+w)] += v*tight
            hist = new
        accepted += sum(hist)
        both += hist[need]
    # With suitable siblings, toggling the root can change any carry.
    directions = {carry(q, a) ^ carry(q, a+1) for a in range(0, 1 << q, 2)}
    assert directions == {1 << j for j in range(q)}
    assert collisions and max_load == q.bit_length()
    return accepted, both, collisions, max_load


def brute(q):
    P, h = q*(q+1), q//2+1
    ok = bytearray(1 << P)
    block = (1 << q)-1
    for x in range(1 << P):
        mask = carry(q, x & block)
        ok[x] = all(((x >> (q*(j+1))) & block).bit_count()+((mask >> j)&1) >= h
                    for j in range(q))
    total = sum(8*sum(not ok[x ^ b] for b in ones(x)) >= P
                for x in range(1 << P) if ok[x])
    return sum(ok), total


def fair_cube(q, fixed):
    """Keep all controls and one private bit per block free."""
    h = q//2+1
    block = (1 << q)-1
    out = []
    for x in range(1 << (2*q)):
        c = carry(q, x & block)
        ranks = [fixed[j]+((x >> (q+j)) & 1)+((c >> j) & 1) for j in range(q)]
        f = sum(((1 << r)-1) << (j*(q+1)) for j, r in enumerate(ranks))
        P = q*(q+1)
        # Two identical copies, a constant one and a constant zero.
        out.append(f | (f << P) | (1 << (2*P)))
    for x, fx in enumerate(out):
        assert fx.bit_count() == 2*x.bit_count()+2*sum(fixed)+1
        for b in ones(x):
            g = out[x ^ b]
            assert fx & g == g and (fx ^ g).bit_count() == 2
    ranks = sum(1 << (j*(q+1)+h-1) for j in range(q))
    return out, (0, 1 << (2*P+1), ranks, ranks | (ranks << P),
                 ranks | (ranks >> 1) | (1 << (2*P)))


def hybrid(n, G, order, stats):
    """All weights share denominator 16**n. Use 9/16 and 7/16 on a prefix."""
    prev = 0
    W = [8**n] * len(G)
    V = W.copy()
    start = loss = sum(G)*8**n
    minus = plus = fair = 0
    for i in order:
        bit = 1 << i
        assert not prev & bit
        delta = [(x, G[x] - G[x | bit]) for x in range(len(G)) if not x & bit]
        assert all(0 <= d <= 2 for _, d in delta)
        a = sum(W[x]//8 * d for x, d in delta)
        b = sum(V[x]//8 * d for x, d in delta)
        f = sum(d for _, d in delta)*8**(n-1)
        assert f*f <= 4*a*b and b <= 2*16**(n-1)
        plus += a
        minus += b
        fair += f
        for x in range(len(G)):
            W[x] = W[x]//8 * (9 if x & bit else 7)
            V[x] = V[x]//8 * (7 if x & bit else 9)
        now = sum(w*y for w, y in zip(W, G))
        assert loss-now == a
        loss = now
        prev |= bit
        stats['hybrid steps'] += 1
    assert prev == (1 << n)-1 and fair*fair <= 4*plus*minus
    assert plus == start-loss


def tail(num, den, a, b):
    """Prove num/den <= exp(-a/b) via a rational lower bound."""
    m = 16
    assert 0 <= a <= m*b
    assert num*(m*b)**m <= den*(m*b-a)**m


def slices(n, G, stats):
    total = sum(G)
    size = 1 << n
    if not total:
        return
    # Use L = total / size, M = n, p = l/(2n). Compare both tails
    # before invoking any large-parameter assumptions.
    for keep in range(1, size):
        l = keep.bit_count()
        cells = {}
        for x, value in enumerate(G):
            y = x & ~keep
            loss, zero = cells.get(y, (0, 0))
            cells[y] = (loss+value, zero+(value == 0))
        low = 0
        for loss, zero in cells.values():
            if 3*loss*size <= total*(1 << l):
                low += 1
            else:
                tail(zero, 1 << l, total**2, 18*l*size**2)
                stats['high fibers'] += 1
        tail(low, len(cells), total**2, 9*n*size**2)
        stats['outer tails'] += 1
        stats['low fibers'] += low


def check():
    stats = Counter()
    for q in (2, 4, 8, 16):
        a, b, collisions, load = counts(q)
        assert a == 1 << (q*q) and 0 < b <= a
        if q <= 4:
            assert brute(q) == (a, b)
        print('q, accepts, event, colliding control words, maximum load',
              q, a, b, collisions, load)
    for q in (2, 4):
        n = 2*q
        for fixed in ((q//2,)*q, tuple(range(q)), (q//2-1,)*q, (q-1,)*q):
            vector, tests = fair_cube(q, fixed)
            for R in tests:
                G = [(R & ~x).bit_count() for x in vector]
                for order in (range(n), reversed(range(n)),
                              [i for j in range(q) for i in (j, q+j)]):
                    hybrid(n, G, order, stats)
                slices(n, G, stats)
                stats['restricted tests'] += 1
    print(dict(stats))


if __name__ == '__main__':
    check()
