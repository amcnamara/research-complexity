"""Exact anchor comparison on a cube with a two-dimensional winning face."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

r, k, m = 6, 18, 3
active = range(9)
pin, left, right = 12, 9, 10
anchor = sum(1 << i for i in range(12, 18))
fill = 1 << 13
face = list(product(range(2), repeat=2))


def loss(j):
    return (j-1)*(j-2)//2


def uniform(size):
    return sum(F(comb(size, j)*comb(k-size, r-j), comb(k, r))*loss(j)
               for j in range(min(size, r)+1))


def point(i):
    return 1 << i


def test():
    maps = []
    for v, s, t in product(range(512), range(2), range(2)):
        word = point(pin) | v | (point(left)*s) | (point(right)*(1-t))
        assert loss((anchor & word).bit_count()) == 0
        maps.append((v, s, t, word))
    background = {j: uniform(j) for j in range(1, 13)}
    assert min(background.values()) > 0
    assert m == (2*r-2)//3 and k == 3*r
    pure = zeros = contacts = losses = 0
    for choice in combinations(active, m):
        mask = sum(map(point, choice))
        big = mask | point(left) | point(right) | fill
        assert big.bit_count() == r and not (big & point(pin))
        scores = [(int(0 in choice)-int(1 in choice))*a +
                  (int(2 in choice)-int(3 in choice))*b for a, b in face]
        gaps = [max(scores)-s for s in scores]
        for v, s, t, word in maps:
            small = loss((mask & v).bit_count()+s+1-t)
            assert small == loss((big & word).bit_count())
            pure += 1
            zeros += small == 0
            contacts += gaps.count(0)
            losses += 4-gaps.count(0)
    # Actual radius t. The direction mixes one smaller mask with the uniform
    # law on all large masks. Every mask has positive probability.
    entries = strict = ignored = 0
    for power, noise in product((20, 47), (4, 32, 90)):
        theta, eta = F(1, 2**power), F(1, 2**noise)
        # Active smaller mask is {0,2,4}. Its two contrasts both equal 1.
        z = (1-theta)+theta*eta*F(r*(r-1), k*(k-1))
        contrast = theta*(1-eta)
        values = {(c, a, b): c*z+(a+b)*contrast
                  for c, a, b in product(range(2), repeat=3)}
        top = max(values.values())
        for v, s, t, word in maps:
            orig = loss(((point(0) | point(2) | point(4)) & v).bit_count()+s+1-t)
            w = theta*((1-eta)*orig + eta*background[word.bit_count()])
            for (c, a, b), score in values.items():
                raw = w+top-score
                if c == 0:
                    assert raw*raw > theta
                    ignored += 1
                    continue
                assert raw > 0 and raw*raw <= theta
                want = orig+2-a-b
                assert raw/theta == (1-eta)*want + eta*background[word.bit_count()]
                assert abs(raw/theta-want) <= 16*eta
                entries += 1
                strict += top > score
    print("pure entries, pure word zeros, contacts, losses", pure, zeros, contacts, losses)
    print("positive band entries, strict losses, excluded far cells", entries, strict, ignored)
    # Four distinct pure rows in the zero-body version of the full test can
    # already force a nontrivial rank. A single sampled direction has width 1.
    rows = [point(i) | point(4) | point(5) for i in range(4)]
    words = [sum(point(j) for j in range(4) if j != i) for i in range(4)]
    assert all(loss((a & b).bit_count()) == int(i == j)
               for i, a in enumerate(rows) for j, b in enumerate(words))


if __name__ == "__main__":
    test()
