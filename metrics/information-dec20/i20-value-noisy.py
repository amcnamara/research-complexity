"""Finite exact checks of the reverse likelihood comparison and triggers."""
from fractions import Fraction as F
from itertools import product
from math import comb


def feedback(state, blank, seed):
    a, b = state
    return ((a & ~blank) + 2*(b & ~blank) + blank + seed) % 4


def encoder(state, received, seed):
    a, b = state
    return ((a + 2*b + 1) * (1 + received + seed)).bit_count() % 2


def mask_success(state, blank, message, seed):
    a, b = state
    x, y = a & ~blank, b & ~blank
    return ((a & blank) == ((x + 3*y + 5*message + seed) & blank),
            (b & blank) == ((x + y + 3*message + 2*seed) & blank))


def reverse(u, w):
    return F(3**(2-(u ^ w).bit_count()), 16)  # BSC(1/4), two uses


def nested_masks():
    # Three sites with binary component symbols. Both reverse inputs
    # may use all locally visible symbols along with the mask.
    tests = transfers = 0
    for seed, e, g in product(range(8), repeat=3):
        if e & ~g:
            continue
        joint = alternate = genuine = F(0)
        for a, b, w in product(range(8), range(8), range(4)):
            state = a, b
            fine = reverse(feedback(state, e, seed), w)
            coarse = reverse(feedback(state, g, seed), w)
            message = encoder(state, w, seed)
            if all(mask_success(state, e, message, seed)):
                joint += fine / 64
            if not any(mask_success(state, g, message, seed)):
                alternate += fine / 64
                genuine += coarse / 64
        assert joint <= alternate + F(4, 2**(e.bit_count()+g.bit_count()))
        assert alternate <= 9*genuine
        tests += 1
        transfers += (alternate > genuine)
    assert transfers > 0
    print("mask tests and strict increases", tests, transfers)


def tail(n, threshold, p):
    w, v = p.numerator, p.denominator
    return F(sum(comb(n, k)*w**k*(v-w)**(n-k) for k in range(threshold, n+1)), v**n)


def trigger(gamma, alpha):
    # d=1, R=7/10, n=3000, fair mask, 1/2 overlap floors.
    n = 3000
    rate_bits = 7*n//10
    M = 1 << (n*n*2**rate_bits - 1).bit_length()
    gate = rate_bits//2
    rare = tail(n, n-gate, F(1, 2))
    gain = gamma*rare
    loss = gain * F(2**(2*gate), M + 2**(2*gate))
    individual = F(3, 2)**n / M
    assert 2*loss + alpha + individual < gain
    assert 1 - individual - loss - alpha + gain - loss > 1
    return M.bit_length()-1


if __name__ == "__main__":
    nested_masks()
    print("forward bits with one certifying use", trigger(F(1, 2), F(0)))
    k = 660
    gamma = tail(k, 7*k//10, F(3, 4))
    alpha = tail(k, 7*k//10, F(1, 4))
    print("forward bits with 660 symmetric uses", trigger(gamma, alpha))
