"""Compare actual permutation sums with the successive-difference bound."""

from collections import Counter
from itertools import permutations
from math import factorial, prod

from gaps import ordinary, step


def direct_terms(m, t, law):
    # First t labels are marked in that order. Make the unmarked gap word
    # for each permutation and weight it by the value on the actual ranks.
    terms = Counter()
    for rank in permutations(range(m)):
        marked = rank[:t]
        if marked in law:
            word = tuple(sum(x < y for x in marked) for y in rank[t:])
            terms[word] += law[marked]
    assert sum(terms.values()) * factorial(t) == factorial(m)
    return terms


def polarized_terms(coeff):
    # All assignments of the factors of a monomial to argument slots.
    # Leave p! in both expressions for exact integer arithmetic.
    terms = Counter()
    for alpha, weight in coeff.items():
        factors = [i for i, a in enumerate(alpha) for _ in range(a)]
        for word in permutations(factors):
            terms[word] += weight
    return terms


def diff(v):
    return (v[0],) + tuple(y-x for x, y in zip(v, v[1:]))


def evaluate(terms, vectors, absolute=False):
    def term(word, c):
        return c * prod(v[i] for i, v in zip(word, vectors))

    return sum(abs(term(w, c)) if absolute else term(w, c)
               for w, c in terms.items())


def test(m, t, coeff, special, pool):
    # Every pool profile has been scaled by four.
    assert all(len(f) == t+1 for f in special + pool)
    assert all(min(diff(f)) >= 0 and f[-1] <= 4 for f in pool)
    law = ordinary(coeff)
    direct = direct_terms(m, t, law)
    terms = polarized_terms(coeff)
    p = m-t
    h = len(special)
    r = p-h
    net = restricted = 0
    count = 0
    for draw in permutations(pool, r):
        vecs = special + list(draw)
        value = evaluate(direct, vecs)
        increments = list(map(diff, vecs))
        assert value == evaluate(terms, increments)
        net += value
        restricted += evaluate(terms, increments, True)
        count += 1
    # Drop collisions only after expanding the difference polynomial.
    total = tuple(map(sum, zip(*map(diff, pool))))
    envelope = evaluate(terms, list(map(diff, special)) + [total]*r, True)
    assert 0 < abs(net) <= restricted <= envelope
    cap = (6*m)**t * factorial(t)
    assert envelope <= factorial(p) * (p+1)*cap * (2*(t+1))**h * sum(total)**r
    print(m, t, h, count, net, restricted, envelope)


if __name__ == '__main__':
    print("m t special injections signed distinct_abs unrestricted_abs")
    q1 = step({(8,): 1}, 1, 4, 8)
    q2 = step(q1, 2, 2, 8)
    q3 = step(q2, 3, 1, 8)
    test(8, 2, q2, [(1, -1, 1), (0, -1, 1)],
         [(4, 4, 4), (0, 0, 3), (0, 2, 2), (1, 2, 3), (0, 0, 4)])
    test(8, 3, q3, [(-1, 1, -1, 1), (0, -1, 1, 0)],
         [(1, 2, 3, 4), (0, 1, 2, 2), (0, 0, 0, 4), (2, 2, 3, 3)])
    # Adverse case. Testing a full incoming star on the only marked label
    # gives the decreasing profile (1,0), whose last entry is zero.
    sink = ordinary(q1)[(7,)]
    assert sink and diff((1, 0)) == (1, -1)
    print("incoming-only sink numerator with denominator 8", sink)
