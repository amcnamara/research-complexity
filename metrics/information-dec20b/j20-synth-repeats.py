"""Noisy count checks. Exact comparisons except the phase controls."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import comb, pi, prod


def binomial(n, p):
    return [comb(n, i)*p**i*(1-p)**(n-i) for i in range(n+1)]


def laws(n, q):
    for k in range(n+1):
        v = [0]*(n+1)
        for i, x in enumerate(binomial(k, 1-q)):
            for j, y in enumerate(binomial(n-k, q)):
                v[i+j] += x*y
        assert sum(v) == 1
        yield v


def phases():
    count = 0
    for n, q, r in product((2, 5, 8), (1/8, 1/4), (1, 3, 8, 12)):
        for k, law in enumerate(laws(n, q)):
            for j in range(-n//2, n//2+1):
                t = 2*pi*j/(n+1)
                w = exp(1j*t/r)
                z = ((1-q)*w-q)/(1-q-q*w)
                a = 1-q+q*z
                observed = sum(x*z**i for i, x in enumerate(law))
                assert abs((observed/a**n)**r-exp(1j*k*t)) < 1e-10
                assert abs(1/a)**(n*r) <= exp(q*(1-q)*t*t*n/(2*(1-2*q)**2*r)).real+1e-11
                count += 1
    return count


def adjacent():
    count = 0
    for n, q in product(range(1, 17), (F(1, 8), F(1, 4), F(3, 8))):
        cols = list(laws(n, q))
        for i in range(n):
            s = max(i, n-i-1)
            loss = sum((u-v)**2/(u+v) for u, v in zip(cols[i], cols[i+1]))
            assert loss <= (1-2*q)**2/((s+1)*q*(1-q))
            count += 1
    return count


def vote():
    count = 0
    for r in range(1, 41):
        for q in (F(1, 8), F(1, 4), F(3, 8)):
            law = binomial(r, q)
            risk = sum(law[r//2+1:]) + (0 if r%2 else law[r//2]/2)
            assert sum(min(a, b) for a, b in zip(law, reversed(law))) == 2*risk
            count += 1
    return count


def identity(n=4, q=F(1, 4), p=F(1, 4)):
    # Compare observation TV for the pair of parity-conditioned populations.
    def parity(groups, repeater):
        weights = binomial(n, p)
        total = [sum(weights[i::2]) for i in (0, 1)]
        acc = 0
        for path in product(range(len(groups[0])), repeat=repeater):
            gap = sum((-1)**k * v / total[k % 2] * prod(groups[k][j] for j in path)
                      for k, v in enumerate(weights))
            acc += abs(gap)
        return acc/2

    def labeled(r):
        # TV via the mean absolute deviation of the clean posterior parity.
        law = binomial(r, q)
        u = [(1-p)*a+p*b for a, b in zip(law, reversed(law))]
        signed = [(1-p)*a-p*b for a, b in zip(law, reversed(law))]
        mean = (1-2*p)**n
        return sum(abs(prod(signed[j] for j in x)-mean*prod(u[j] for j in x))
                   for x in product(range(r+1), repeat=n))/(1-mean**2)

    for r in range(1, 5):
        anonymous = parity(list(laws(n, q)), r)
        linked = labeled(r)
        assert anonymous == linked if r == 1 else anonymous < linked
        print("repeats", r, "anonymous, aligned TV", anonymous, linked)


if __name__ == "__main__":
    print("Fourier, adjacent and vote checks", phases(), adjacent(), vote())
    identity()
