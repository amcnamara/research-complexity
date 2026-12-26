"""Check query weighting and two-direction coupling on adaptive paths."""
from fractions import Fraction as F
from itertools import product
from math import factorial


def path(x, mask):
    read = 0

    def bit(j):
        nonlocal read
        read |= mask & (1 << j)
        return bool(x & (1 << j))

    # The two tests are increasing after the first answer is fixed.
    # The order of questions and the stopping point are input dependent.
    a = (bit(0) and bit(1)) or bit(2)
    b = (bit(1) or bit(3)) if not a else (bit(1) and bit(3))
    return 2*a+b, read


def cont(t, x):
    return int([x.bit_count() >= 2, x & 1 != 0,
                x.bit_count() >= 3, (x & 6) == 6][t])


def test():
    words = range(16)
    bits = [1 << j for j in range(4)]
    t = [path(x, 0)[0] for x in words]
    y = [cont(t[x], x) for x in words]
    masks = {(x, m): path(x, m)[1] for x, m in product(words, repeat=2)}
    paired = couplings = 0
    for x, m, b in product(words, words, bits):
        read = masks[x, m]
        assert read & ~m == 0 and (read & b) == (masks[x ^ b, m] & b)
        if t[x] != t[x ^ b] and m & b:
            assert read & b
        paired += 1
    # A complete slice of selected weights, varying p. The same mask
    # is used when both bit settings are examined.
    for a in (1, 2, 3, 5, 6, 7):
        p = F(a, 8)
        score = signed = variance = queries = 0
        both = actual = 0
        for x in words:
            prob = p**x.bit_count()*(1-p)**(4-x.bit_count())
            for m in words:
                r = masks[x, m]
                z = (x & r).bit_count()-p*r.bit_count()
                score += prob*z*y[x]
                variance += prob*z*z
                queries += prob*r.bit_count()
                signed += prob*sum(y[x | b]-y[x & ~b] for b in bits if r & b)
            for add in words:
                plus, minus = x | add, x & ~add
                gap = cont(t[x], plus)-cont(t[x], minus)
                assert 0 <= gap <= (y[plus]-y[minus] +
                                    (t[plus] != t[x]) + (t[minus] != t[x]))
                for b in bits:
                    freq = sum(bool(masks[x, m] & b) for m in words)
                    sub = add & ~b
                    def effect(w):
                        return cont(t[w], w | sub)-cont(t[w], w & ~sub)
                    assert 0 <= effect(x) <= gap
                    both += prob*freq*(effect(x | b)+effect(x & ~b))
                    actual += prob*freq*effect(x)
                    couplings += 1
        assert score == p*(1-p)*signed
        assert variance == p*(1-p)*queries
        assert both <= 8*actual
    # Integrate total influence over [0,1] by factorial moments.
    changes = 0
    for x in words:
        for b in bits:
            if x & b == 0 and t[x] != t[x | b]:
                w = x.bit_count()
                changes += F(factorial(w)*factorial(3-w), factorial(4))
    from itertools import permutations
    seen = 0
    for order in permutations(bits):
        x = 0
        for b in order:
            seen += t[x] != t[x | b]
            x |= b
    assert seen == factorial(4)*changes
    return paired, couplings, changes


if __name__ == "__main__":
    print("paired read tests, sprinkled pairs, mean transitions", *test())
