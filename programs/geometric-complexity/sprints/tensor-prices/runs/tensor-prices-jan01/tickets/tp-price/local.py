"""Rational tests of the two localizations in limit.md. Fillers are exchangeable."""
from fractions import Fraction as F
from itertools import combinations, product


def loss(j):
    return (j-1)*(j-2)//2


def test(r, twin):
    u = (2*r-5)//6 if twin else (2*r-3)//3
    count = 3*u+2
    size = count*(2 if twin else 1)
    fillers = 3*r-size-2
    assert fillers >= r-1
    q = u+2
    gamma = F(1, 4 if twin else 3)
    theta = gamma/(2*size)
    pins = (size, size+1)
    labels = set(range(size))

    def law(a, t):
        for pin in pins:
            yield (pin,), (gamma+(q-2)*t)/2
            for j in labels:
                yield (pin, j), (
                    gamma/size-int(j in a)*t)/2
        yield pins, gamma+t
        if twin:
            for j in range(count):
                for k in labels-{j, j+count}:
                    yield (j, j+count, k), gamma/count/(size-2)
        if t:
            yield tuple(a), t

    def inspect(l):
        one = [F(0)]*(size+2)
        pairs = set()
        assert sum(v for _, v in l) == 1
        extra = 0
        for mask, v in l:
            assert 0 < r-len(mask)+1 <= fillers+1 and v > 0
            extra += (r-len(mask))*v
            for i in mask:
                one[i] += v
            pairs.update(combinations(sorted(mask), 2))
        assert 0 < extra < fillers and all(0 < z < 1 for z in one)
        if twin:
            assert len(pairs) == (size+2)*(size+1)//2
        return one+[extra/fillers]

    center = list(law(set(), F(0)))
    freq = inspect(center)
    masks = [set(a) | {count-2, count-1} for a in combinations(range(3*u), u)]
    for a in masks:
        assert inspect(list(law(a, theta))) == freq
    checked = 0
    for bitmask, shift in product(range(2**(3*u)), range(3)):
        chosen = {i for i in range(3*u) if (bitmask >> i) & 1}
        chosen.update(range(count-2, count-2+shift))
        word = chosen | set(pins)
        if twin:
            word.update(i+count for i in range(count) if i not in chosen)
        assert all(loss(len(word.intersection(mask))) == 0 for mask, _ in center)
        for a in masks:
            # All masks other than the added one are already in the center.
            assert len(word & a) == len(chosen & (a-{count-2, count-1}))+shift
            checked += 1
    return checked


if __name__ == "__main__":
    print("word and mask checks", test(6, False), test(12, True))
