"""Exact hidden-posterior tests at tilt two and fair masks."""
from fractions import Fraction as F
from itertools import product
from math import comb


def tv(a, b):
    return sum(abs(s-t) for s, t in zip(a, b))/2


def tilt(valid, t=2):
    w = [t if ok else 1 for ok in valid]
    return [F(u, sum(w)) for u in w]


def control(q, other):
    symbols = range(q)
    valid = [[(x != z) == other for x in symbols] for z in symbols]
    p = F(sum(valid[0]), q)
    h = (1-p)/(1+p*p)
    delta = p*(1-p)/(1+p)
    beta = sum(F(comb(2, e), 4)*2*p**e/(1+p**e) for e in range(3))
    assert beta > ((1+p)/2)**2
    checks = positive = 0
    # All posteriors with entries multiples of one third, including zeros.
    # Fix proposed letters (0,0) at two blanks by symmetry.
    pairs = list(product(symbols, repeat=2))
    R = tilt([valid[0][x] and valid[0][y] for x, y in pairs])
    assert sum(r for r, (x, y) in zip(R, pairs) if not valid[0][x]) == h
    for row in product(range(4), repeat=q*q):
        if sum(row) != 3:
            continue
        P = [F(z, 3) for z in row]
        xloss = tv(P, R)
        for guesses in product(symbols, repeat=q):
            yloss = F(0)
            for x in symbols:
                part = P[x*q:(x+1)*q]
                goal = tilt(valid[guesses[x]])
                yloss += tv(part, [u*sum(part) for u in goal])
                if not valid[0][x]:
                    sl = R[x*q:(x+1)*q]
                    assert tv([v/sum(sl) for v in sl], goal) == delta
            assert h*delta <= 2*xloss + yloss
            assert (h*delta)**2 <= 5*(xloss**2 + yloss**2)
            positive += yloss > 0
            checks += 1
    print(q, "floor", beta, "block penalty strictly above", (h*delta)**2/10,
          "checks", checks, "positive partial losses", positive)


def masks():
    # Conditional score greater than 1/L forces every baseline hit.
    L = 4
    checks = 0
    for base, extra in product(product((0, 1), repeat=L), repeat=2):
        hits = sum(extra[i]*all(base[j] for j in range(L) if j != i)
                   for i in range(L))
        for m in range(1, L):
            assert max(0, hits-m) == all(base)*max(0, sum(extra)-m)
            checks += 1
    print("conditional score identities", checks)


if __name__ == "__main__":
    control(2, False)
    control(3, True)
    masks()
