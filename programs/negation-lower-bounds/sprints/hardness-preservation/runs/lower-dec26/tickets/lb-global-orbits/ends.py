"""Finite replay of the compressed endpoint tests and the two native embeddings."""
from itertools import combinations, product
from math import comb


def gate_count_and_read(Ks, ranks, f, width, top):
    # The inputs to this DAG are fixed cuts, charged separately in the proof.
    assert width & (width - 1) == 0 and all(k >= width for k in Ks)
    gates, spent = 0, 0

    def both(x, y):
        nonlocal gates
        gates += 1
        return x & y

    def either(x, y):
        nonlocal gates
        gates += 1
        return x | y

    def invert(x):
        nonlocal gates, spent
        gates += 1
        spent += 1
        return 1 - x

    def fold(bits, op):
        first, *more = bits
        for bit in more:
            first = op(first, bit)
        return first

    # Deliberately leave gaps in the source transcript.
    def raw(k, i):
        return i*i + 3*i + k

    def wire(j, parity):
        return fold([int(2*raw(k, r) + f >=
                         2*raw(k, j + (k-width if top else 0)) + parity)
                     for k, r in zip(Ks, ranks, strict=True)],
                    either if top else both)

    odd = [wire(j, 1) for j in range(width)]
    even = [1] + [wire(j, 0) for j in range(1, width)]
    active, step, rank = [1], width, 0
    while step > 1:
        step //= 2
        bit = fold([both(a, even[(2*i+1)*step])
                    for i, a in enumerate(active)], either)
        rank = 2*rank + bit
        neg = invert(bit)
        active = [both(a, b) for a in active for b in (neg, bit)]
    out = fold([both(a, x) for a, x in zip(active, odd, strict=True)], either)
    assert 2**spent == width
    assert gates == (2*width-1)*(len(Ks)-1) + 4*(width-1) + 2*width-1
    m = min(k-1-r if top else r for k, r in zip(Ks, ranks, strict=True))
    assert rank == (max(0, width-1-m) if top else min(width-1, m))
    assert out == ((f and m < width) if top else (f or m >= width))


def clipping():
    count = 0
    for width in (1, 2, 4, 8):
        for size in (1, 2, 3):
            for ks in product((width, width+1, 2*width+1), repeat=size):
                for ranks in product(*(range(k) for k in ks)):
                    for f, top in product(range(2), repeat=2):
                        gate_count_and_read(ks, ranks, f, width, top)
                        count += 1
    return count


def capacity(v, u):
    n = comb(v, 2)
    b = n // 64
    k, p = (v+1)//2, (u+1)//2
    c = k-p
    base, slots = comb(c, 2) + c*u, (v-u-c)*c
    assert p >= 2 and c > 0
    assert 3*(base+comb(u, 2)+b) <= n
    assert 3*(base+slots-b) >= 2*n
    assert slots >= 2*b


def direct():
    # Tiny graphs test truth both with and without the optional edges.
    count = 0
    for u, v in ((3, 7), (4, 8), (4, 9), (5, 9)):
        k, p = (v+1)//2, (u+1)//2
        c = k-p
        data = list(combinations(range(u), 2))
        main = range(u, u+c)
        fixed = set(combinations(main, 2)) | set(product(range(u), main))
        slots = set(product(main, range(u+c, v)))
        def terms(vertices, goal):
            return [set(combinations(s, 2)) for s in combinations(range(vertices), goal)]
        small, large = terms(u, p), terms(v, k)
        for bits in product(range(2), repeat=len(data)):
            g = {e for bit, e in zip(bits, data, strict=True) if bit}
            answer = any(t <= g for t in small)
            for extension in (set(), slots):
                image = fixed | g | extension
                assert any(t <= image for t in large) == answer
                count += 1
    return count


if __name__ == '__main__':
    for v in range(256, 100001):
        capacity(v, v//64)
    print("capacity orders", 100001-256)
    print("tiny graph projections", direct())
    print("compressed readouts", clipping())
