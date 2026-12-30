"""Local insertion identities, a failed shortcut, and square budget checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb, isqrt, log, sqrt


def words(rows, size):
    for selected in combinations(range(rows), size):
        for labels in product((0, 1), repeat=size):
            yield frozenset(2*i+b for i, b in zip(selected, labels, strict=True))


def local_pairs():
    # First six rows are high-leverage. Ask for axes 0,...,10 and one
    # orthogonal direction, then report with axis 11 adjoined. On the last
    # two rows that direction has four entries of magnitude 1/16. It has
    # 252 additional entries of magnitude 1/16 outside the tested block.
    n, M, p = 8, 2, 2
    rho, mu = F(1, 64), 3
    counts = Counter()
    for first_reply, last_reply in product((-1, 0, 1), repeat=2):
        sign = -1 if first_reply < 0 else 1
        w = {12: F(1, 16), 13: F(sign, 16), 14: F(-1, 16), 15: F(-sign, 16)}
        assert sum(x*x for x in w.values()) + F(252, 256) == 1
        assert max(abs(x*y) for x in w.values() for y in w.values()) <= rho/p
        valid = set()
        unguarded = Counter()
        for theta in words(6, n//2):
            # All these old words lie in the same reported space.
            empty = sorted(set(range(n)) - {e//2 for e in theta})
            for i, j in combinations(empty, p):
                for a, b in product((0, 1), repeat=p):
                    J = (2*i+a, 2*j+b)
                    enlarged = theta.union(J)
                    unguarded[enlarged] += 1
                    if min(J) < 12:
                        continue
                    assert enlarged not in valid
                    valid.add(enlarged)
                    assert all(abs(last_reply*w[e]) <= F(1, 8) for e in J)
                    col = sum(w[e] for e in J)
                    assert col**2 <= 2*rho*p
                    # All other conditional mean shifts vanish on this history.
                    cost = ((last_reply-mu*col)**2-last_reply**2)/2
                    assert cost == -mu*last_reply*col + mu**2*col**2/2
                    assert cost <= p*(F(mu, 8)+rho*mu**2)
                    counts['valid'] += 1
                    counts['negative'] += cost < 0
                    counts['nonzero mixed term'] += col**2 != sum(w[e]**2 for e in J)
        counts['ambiguous without screening'] += sum(x > 1 for x in unguarded.values())
        assert len(valid) == comb(6, 4)*M**(n//2+p)
        assert len(valid) <= comb(n, 6)*M**6
    assert all(counts.values())
    return dict(counts)


def diagonal_only():
    # Two disjoint p-sets in distinct rows, on top of a common part.
    # The plane spanned by the two old words on the differing coordinates
    # contains their difference. Each axis still has diagonal 1/p.
    p = 64
    a, b = set(range(p)), set(range(p, 2*p))
    assert a != b and a | b == b | a and a.isdisjoint(b)
    rho = F(1, 64)
    diagonal = F(1, p)
    assert diagonal <= rho and diagonal > rho/p
    assert p*p*diagonal == p > 2*rho*p
    # Extend by any common occupied rows and include their sum in the space.
    assert len(a-b) + len(b-a) == 2*p
    return p, diagonal


def budgets():
    cases = []
    for a in (32, 64, 128, 256):
        n = 2**a
        m, g = n*n, n
        M = m-2
        N, d = n*M, m*M
        rho, p = F(1, 65536), isqrt(n)
        tau = rho*N/128
        mu = 32*ceil(sqrt(log(2*d)))
        assert tau >= 1 and p*M+p**3/rho <= N/8
        assert g*tau/4 == F(m*(m-2), 2**25)
        assert 32*N-4*N-N-8*N >= 16*N
        z = F(mu, 256)+rho*mu**2
        # e^z <= 2^(2z); both summands admit a dyadic upper estimate.
        loss = a//2-2-ceil(2*z)
        for degree in (1, 8, 50):
            L, V, R = d**degree, d**degree, 64*d
            E = (2*V+1)**2
            assert g-((4*L-1).bit_length()) >= g//2
            prefactor = 2*L*g*(d+1)*n*(1+2*R*d)*(1+E)
            assert prefactor.bit_length()+1 < min(tau, loss*p)
            cases.append((a, degree, loss))
    return cases


if __name__ == "__main__":
    print("fixed-history pairs", local_pairs())
    print("diagonal-only ambiguity", diagonal_only())
    print("square scales, degrees, exponent margins", budgets())
