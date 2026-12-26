"""Finite checks for the one-conjunction estimate, using only the standard library."""
from itertools import combinations_with_replacement
from math import comb, log

EPS = 1e-10


def domains(n):
    return range(1 << n)


def bits(x):
    while x:
        b = x & -x
        yield b
        x -= b


def conservative(outputs):
    for x, fx in enumerate(outputs):
        assert fx.bit_count() == 2*x.bit_count()
        for i in bits(x):
            # Count output occurrences, including repeated coordinates.
            sub = outputs[x ^ i]
            assert (fx | sub) == fx and (fx ^ sub).bit_count() == 2


def all_three_bit_vectors():
    """Remove constants, then order coordinates up to permutation."""
    hs = [h for h in domains(8) if h & 128 and not h & 1
          and all(not h >> (x ^ i) & 1 or h >> x & 1
                  for x in domains(3) for i in bits(x))]
    assert len(hs) == 18
    for entries in combinations_with_replacement(hs, 6):
        if any(sum((h >> x) & 1 for h in entries) != 2*x.bit_count()
               for x in range(1, 7)):
            continue
        yield [sum(((h >> x) & 1) << j for j, h in enumerate(entries))
               for x in domains(3)]


def check_fibers(words, loss, free):
    """(3), (4), and the two separate mean comparisons in (7)."""
    n, l = 3, free.bit_count()
    by = {}
    for x in words:
        by.setdefault(x & ~free, []).append(x)
    d = log(8/len(words))
    projected = residual = average = 0
    for y, group in by.items():
        w = len(group)/len(words)
        cost = log(w * 2**(n-l))
        dy = log(2**l/len(group))
        projected += w*cost
        residual += w*dy
        g = sum(loss[x] for x in domains(n) if x & ~free == y)/2**l
        average += w*g
        assert abs(d - dy - cost) < EPS
        assert g*g <= 2*l*dy + EPS
    assert abs(d-projected-residual) < EPS
    assert (sum(loss)/8-average)**2 <= 2*(n-l)*projected + EPS
    return 1


def small():
    maps = requirements = families = fibers = 0
    for out in all_three_bit_vectors():
        maps += 1
        conservative(out)
        for w in domains(6):
            requirements += 1
            loss = [(w & ~x).bit_count() for x in out]
            piv = [sum(loss[x ^ i] > 0 for i in bits(x)) if loss[x] == 0
                   else 0 for x in domains(3)]
            # Biased total change at 1/2 and at the two biases 1/2 ± 1/8.
            def slope(u):
                return sum((loss[x ^ i] - loss[x]) *
                           u**(x.bit_count()-1)*(8-u)**(3-x.bit_count())
                           for x in domains(3) for i in bits(x))
            assert sum(piv)*16 <= slope(4)
            assert slope(4)**2 <= 4*slope(3)*slope(5)
            assert all(0 <= slope(u) <= 6*64 for u in range(9))
            for cutoff in range(1, 4):
                words = [x for x in domains(3) if piv[x] >= cutoff]
                if words:
                    families += 1
                    for free in domains(3):
                        fibers += check_fibers(words, loss, free)
    return maps, requirements, families, fibers


def sorted_grid(k):
    """One sorted copy by row and one by column. Impose all those majorities."""
    rows = [((1 << k)-1) << (i*k) for i in range(k)]
    cols = [sum(1 << (i*k+j) for i in range(k)) for j in range(k)]
    def pack(x):
        return sum(((1 << (x & group).bit_count())-1) << (k*i)
                   for i, group in enumerate(rows+cols))
    out = [pack(x) for x in domains(k*k)]
    conservative(out)
    h = (k+1)//2
    required = sum(1 << (i*k+h-1) for i in range(2*k))
    high = event = 0
    for x, fx in enumerate(out):
        if fx & required != required:
            continue
        high += 1
        tight = [group for group in rows+cols if (x & group).bit_count() == h]
        union = 0
        for group in tight:
            union |= group
        piv = sum((out[x ^ i] & required) != required for i in bits(x))
        assert piv == (union & x).bit_count()
        event += 8*piv >= k*k
    return len(out), high, event


def common_inputs(k):
    """One long conjunction used as the root of a branching comparison tree."""
    n = k*k
    def evaluate(x):
        carry = x & 1
        residuals = []
        for i in range(1, k):
            b = (x >> i) & 1
            residuals.append(carry | b)
            carry &= b
        frontier = [carry]
        for i in range(k, n):
            a = frontier.pop(0)
            b = (x >> i) & 1
            frontier.extend((a & b, a | b))
        packed = sum(v << i for i, v in enumerate(frontier+residuals))
        return packed | (packed << n)
    out = [evaluate(x) for x in domains(n)]
    conservative(out)
    load = []
    for i in range(k):
        relevant = 0
        for x in domains(n):
            relevant |= out[x] ^ out[x ^ (1 << i)]
        assert relevant & ((1 << (n-k+1))-1) == (1 << (n-k+1))-1
        load.append(relevant.bit_count())
    return min(load)


def sorted_blocks(k):
    h = (k+1)//2
    exact = comb(k, h)
    above = sum(comb(k, i) for i in range(h+1, k+1))
    total = sum(comb(k, j)*exact**j*above**(k-j)
                for j in range(k+1) if 8*j*h >= k*k)
    boundary = 0
    if k <= 4:
        for x in domains(k*k):
            ranks = [(x >> (i*k) & ((1 << k)-1)).bit_count() for i in range(k)]
            boundary += min(ranks) >= h and 8*h*ranks.count(h) >= k*k
        assert total == boundary
    assert exact**k <= total <= (above+exact)**k
    return k*k*log(2) - log(total)


if __name__ == "__main__":
    print("vectors, conjunctions, families, splits", small())
    for side in (2, 3, 4):
        print("grid", side, sorted_grid(side), "common load", common_inputs(side))
    for side in (2, 3, 4, 16, 64, 128):
        print("blocks", side, "negative log mass", round(sorted_blocks(side), 5))
