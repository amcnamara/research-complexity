"""Exact independent controls for the literal one-bit separation."""
from fractions import Fraction as F
from itertools import product
from math import comb


def fibers(q, r):
    # Three total blanks on the coarse side. Two blanks on the fine side.
    # A coarse success must pass all three letters. For every revealed
    # pair on site three, maximize over all fine guesses on sites one and two.
    # Revealed fine letters can be served perfectly.
    valid = lambda x, z, k: (x != z) if k == 3 else (x == z)
    coarse = list(product(range(q), repeat=3))
    fine = list(product(range(r), repeat=2))
    checks = 0
    for report in coarse:
        best = 0
        for x, y in product(range(q), range(r)):
            base = sum(u[2] == x and all(valid(v, z, q) for v, z in zip(u, report))
                       for u in coarse)
            scores = [base*sum(all(valid(v, z, r) for v, z in zip(w, guess))
                               for w in fine) for guess in fine]
            best += max(scores)
            checks += len(scores)
        assert F(best, (q*r)**3) == F(q-1, q)**3 * F(r-1, r)**2
    return checks


def cycles():
    # Explicit three-cycle prefixes under all ternary slot outcomes.
    # Symbols stand for A, B outside A, and outside B.
    a, b = F(1, 4), F(3, 4)
    weights = (a, b-a, 1-b)
    for M in range(1, 4):
        exact = F()
        for word in product(range(3), repeat=3*M):
            if 0 not in word:
                continue
            i = word.index(0)
            if all(word[j] == 2 for j in range(i % M, i, M)):
                p = F(1)
                for z in word:
                    p *= weights[z]
                exact += p
        t = (1-a)**(M-1)*(1-b)
        s = (1-(1-a)**M)/(1-t)
        assert exact == s*(1-t**3) and (1-s)*M*a <= (b-a)*s
    # Mask-dependent messages can violate the crossed bound.
    # E first two, G all four. Send both missing pairs at E,
    # or all first components at G. Message count 16 in either case.
    assert 1 > 0+16*2*F(1, 2)**6


def compare(a, b, bits):
    n = 400
    M = 1 << bits
    p = [F(comb(n, e), 1 << n) for e in range(n+1)]
    # Count a full tail, dropping negative terms. No asymptotics.
    lower = sum(p[e]*max(0, 1-M*(a**e+b**e)) for e in range(n+1))
    upper = 2*n*M/a*((a+b)/2)**n
    assert lower > upper > 0
    # One bit reports a single blank count. Use the elementary odds
    # estimate and a coarser min bound on all primary failures.
    gate = max(e for e in range(n+1) if M*(a*b)**e >= 2)
    gain = p[gate]/3
    loss = sum(p[e]*min(1, b**(-e)/M) for e in range(n+1))
    assert gain > loss
    # Parentheses on the number of messages are significant for ternary.
    if a == b:
        assert M//2 < a**(-280) <= M
    print("bits, gate, hidden ratio, feedback ratio",
          bits, gate, float(lower/upper), float(gain/loss))


if __name__ == "__main__":
    print("crossed fiber tests", sum(fibers(i, j) for i, j in product((2, 3), repeat=2)))
    cycles()
    compare(F(1, 2), F(1, 2), 280)
    compare(F(2, 3), F(2, 3), 164)
    compare(F(1, 32), F(1, 64), 1600)
