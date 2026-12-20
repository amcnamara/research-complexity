"""Binary symmetric orbit checks and exhaustive one-letter superposition lists."""
from fractions import Fraction as Q
from itertools import product
from math import log2

bits = (0, 1)
states = [(x,s,z) for x,s in product(bits, repeat=2)
          for z in (bits if s else (2,))]


def kernel(i, g, x, s, z):
    # Probabilities in units 1/4 and 1/8, with a dummy at nonmembership.
    r = 1+2*i
    cross = 1+i
    return ((r if s else 4-r), (cross if x != g else 8-cross),
            (8 if not s else (cross if z != g else 8-cross)))


def check_books():
    # One seed value, two outer words and two inner words per outer word.
    # Each row is (D,G_0,G_1). The ideal law first chooses uniform indices.
    count = 0
    for book in product(tuple(product(bits, repeat=3)), repeat=2):
        ideal_sum = real_sum = variation = Q(0)
        err_s = abs(Q(sum(1+2*d for d,_,_ in book),8)-Q(1,2))
        err_x = sum(abs(Q(sum(kernel(d,g,0,0,2)[1] for g in (g0,g1)),16)
                        - Q(1,2)) for d,g0,g1 in book)/2
        for x,s,z in states:
            ideal, operational = Q(0), Q(0)
            norm_s = sum(kernel(d,0,x,s,z)[0] for d,_,_ in book)
            for d,g0,g1 in book:
                norm_x = sum(kernel(d,g,x,s,z)[1] for g in (g0,g1))
                for g in (g0,g1):
                    a,b,c = kernel(d,g,x,s,z)
                    ideal += Q(a*b*c, 4*4*8*8)
                    operational += Q(a*b*c, 4*norm_s*norm_x*8)
            assert ideal > 0 and operational > 0
            variation += abs(ideal-operational)/2
            ideal_sum += ideal
            real_sum += operational
        assert ideal_sum == real_sum == 1
        assert variation <= err_s+err_x
        count += 1
    return count


def entropy(row):
    return -sum(y*log2(y) for y in row if y)


def prices():
    probs = {}
    for y in states:
        row = [prod(kernel(i,g,*y)) for i,g in product(bits, repeat=2)]
        probs[y] = Q(sum(row), 4*4*8*8)
        assert probs[y] == probs.get((1-y[0], y[1], 1-y[2] if y[1] else 2), probs[y])
    assert sum(probs.values()) == 1
    error = sum(v*2 for (x,s,z),v in probs.items() if s and z!=x)
    assert error == Q(43,128)
    h = lambda x: entropy((x, 1-x))
    F = 1-(h(1/8)+h(1/4))/2
    R = 1-h(1/4)
    C = h(error)/2-(h(1/8)+3*h(1/4))/8
    by_d = [[sum(prod(kernel(d,g,*y)) for g in bits)/(2*4*8*8)
             for y in states] for d in bits]
    outer = entropy(probs.values())-sum(entropy(row)/2 for row in by_d)
    assert R < outer < R+C
    print("BSC crossover, forward, reverse, conditional noise, outer:", error,F,R,C,outer)


def prod(items):
    a,b,c = items
    return a*b*c


if __name__ == '__main__':
    prices()
    print("Full lists:", check_books())
