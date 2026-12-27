"""Finite controls for the dense obstruction and pruned computation."""
from random import Random
from fractions import Fraction as F


def weight(x, b):
    return sum(bool((x >> (i*b)) % (1 << b))
               for i in range((x.bit_length()+b-1)//b))


def space(basis):
    vals = {0}
    for row in basis:
        vals |= {x ^ row for x in vals}
    return vals


def dense():
    # A small instance testing the cancellation step with h=1.
    m, b, r = 16, 8, 7
    rng = Random(775)
    basis = [rng.getrandbits(m*b) for _ in range(2*r)]
    blocks = [space(basis[:r])-{0}, space(basis[r:])-{0}]
    assert all(len(V) == (1 << r)-1 for V in blocks)
    total = space(basis)
    assert len(total) == 1 << (2*r)
    dist = min(weight(x, b) for x in total if x)
    assert dist > m//4
    trials = 0
    for v in sorted(blocks[0] | blocks[1]):
        for i in range(m):
            mask = v ^ (1 << (b*i))
            cheap = [any(weight(row ^ mask, b) <= m//8 for row in V) for V in blocks]
            assert sum(cheap) == 1
            trials += 1
    print(f"independent rows {len(basis)}, minimum block weight {dist}, "
          f"{trials} masks near one space")


def pruning():
    # All truth tables on four address bits, with the standard query order.
    depth = 4
    count = 0
    for truth in range(1 << (1 << depth)):
        rare = min(truth.bit_count(), (1 << depth)-truth.bit_count())
        current = [truth]
        for step in range(depth):
            size = 1 << (depth-step)
            full = (1 << size)-1
            living = [x for x in current if x not in (0, full)]
            assert len(living) <= rare
            mask = (1 << (size//2))-1
            current = [y for x in living for y in (x & mask, x >> (size//2))]
        count += 1
    print(f"{count} pruned truth tables")


def exposure():
    # Window in which the asymptotic parameter bound fits.
    for w in (64, 128, 256, 512, 1024, 4096):
        m, r = 1 << w, 2*w-1
        delta = F(w**7, m)
        assert delta < F(1, 2)
        k = ((w**4+4)*m + w**7-1)//w**7
        t = w + (w**7-1).bit_length()
        assert k*delta >= w**4 + 4
        assert delta * (1 << r) <= 1 << (t-1)
        cost = w**4 + 2 + k*r
        bound = F((w-1)*m+1-cost, m*(t+8))
        assert 0 < bound < 1
        print(f"w={w}, W/m lower estimate {float(bound):.6f}")


if __name__ == "__main__":
    dense()
    pruning()
    exposure()
