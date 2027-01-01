"""Finite checks of the one-or-two hit lemma, using no fitted data."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def fixed_side(t):
    count = 0
    for c in range(3):
        for ab in product(range(3), repeat=2*t):
            a, b = ab[:t], ab[t:]
            if min(a)+min(b)+c < 1 or max(a)+max(b)+c > 2:
                continue
            assert any(set(side) in ({0}, {1}) for side in (a, b))
            count += 1
    return count


def sharp(l):
    # Every mask is two entire blocks. The graph includes all pairs.
    masks = [set(range(3*i, 3*i+3)) | set(range(3*j, 3*j+3))
             for i, j in combinations(range(l), 2)]
    assert all(any({i, j} <= mask for mask in masks)
               for i, j in combinations(range(3*l), 2))
    for word in product(range(3), repeat=l):
        bits = {3*i+j for i, j in enumerate(word)}
        assert all(len(bits & mask) == 2 for mask in masks)
    return len(masks) * 3**l


def sampling():
    # Private positions of pairs in a cyclic array. Include pairs sharing a
    # private position. The private bits are indexed separately from endpoints.
    v = 8
    edges = {(i, j): {(i+j) % v, (i+j+1) % v}
             for i, j in combinations(range(v), 2)}
    p = Fraction(1, 3)
    mean, second = [Fraction(0) for _ in range(v)], [Fraction(0) for _ in range(v)]
    for bits in product((0, 1), repeat=v):
        sample = {i for i, a in enumerate(bits) if a}
        wt = p**len(sample) * (1-p)**(v-len(sample))
        deg = [0]*v
        for (i, j), private in edges.items():
            if private <= sample:
                deg[i] += 1
                deg[j] += 1
        for i, x in enumerate(deg):
            mean[i] += wt*x
            second[i] += wt*x*x
    for i in range(v):
        inc = [s for e, s in edges.items() if i in e]
        load = max(sum(bit in s for s in inc) for bit in range(v))
        var = second[i] - mean[i]**2
        assert mean[i] == p**2*(v-1)
        assert var == sum(p**len(s | t) - p**4 for s in inc for t in inc)
        assert 0 < var <= sum(bool(s & t) for s in inc for t in inc) <= 2*load*v
    return 2**v


def rates():
    # H_2(1/10) > 0.468, with base two and no rounding in the test.
    assert 10**1000 > 2**468 * 9**900
    assert Fraction(468, 1000) - Fraction(13, 40) == Fraction(143, 1000)
    assert 3**5 < 2**8
    for n in range(32, 201):
        assert (1+n+comb(n, 2))**2 <= 2**n
    for sizes in ((1,)*90, (3,)*90, tuple(range(1, 91))):
        assert (4*prod(sizes))**9 <= 2**(5*sum(sizes))


if __name__ == "__main__":
    print("tight block-count tuples", sum(fixed_side(t) for t in range(1, 6)))
    print("one-hot tight mask cells", sum(sharp(l) for l in range(2, 8)))
    print("private-coordinate samples", sampling())
    rates()
    print("rate and discount bounds passed")
