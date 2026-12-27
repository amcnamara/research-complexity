"""Finite incidence, polynomial support, and price checks. No machine simulation."""
from math import comb, isqrt


def dim(d, k):
    return sum(comb(d, i) for i in range(k + 1))


def delannoy(k):
    # A second formula, separate from the recurrence in Travel.lean.
    return sum(comb(k, i)**2 << i for i in range(k + 1))


def counts():
    trials = 0
    for d in range(1, 12):
        for k in range(1, d + 1):
            by_node = {}
            for i in range(1 << d):
                sites = [j for j in range(d) if (i >> j) & 1]
                for t in range(min(k, len(sites)) + 1):
                    T = tuple(sites[:t])
                    by_node.setdefault(T, []).append(i)
            assert len(by_node) == dim(d, k)
            mass = 0
            for r, T in enumerate(sorted(by_node, key=lambda T: (max(T, default=-1), T)), 1):
                m = 1 + max(T, default=-1)
                start = sum(1 << j for j in T)
                assert by_node[T] == list(range(start, 1 << d, 1 << m))
                assert r <= dim(m, k)
                if T:
                    parent = by_node[T[:-1]]
                    h = T[-1] - max(T[:-1], default=-1) - 1
                    assert parent[1 << h::2 << h] == by_node[T]
                mass += r * len(by_node[T])
                trials += 1
            cost = sum(dim(m, k)**2 << (d-m) for m in range(d + 1))
            assert mass <= cost <= (delannoy(k+1)-1) << d
    return trials


def monomials():
    trials = 0
    for d in range(1, 9):
        for h in range(d):
            for support in range(1 << d):
                degree = support.bit_count()
                low = support % (1 << (h+1))
                high = support >> (h+1)
                coefficient = int(low & (1 << h) == 0) ^ int(low & ((1 << h)-1) == 0)
                if coefficient:
                    assert high.bit_count() < degree
                for t in range(1 << (d-h-1)):
                    j = (2*t+1) << h
                    left = ((j-1) & support) == support
                    right = (j & support) == support
                    assert int(left ^ right) == coefficient * int((t & high) == high)
                    trials += 1
    return trials


def scaled_profile(d, k, q):
    # Chord formula with denominator 2^d. No dyadic recurrence used.
    if q == 0:
        return 0
    u = q.bit_length()-1
    n = 1 << u
    a, b = dim(u, k), dim(u+1, k)
    return ((2*n-q)*a+(q-n)*b) << (d-u)


def splits():
    trials = 0
    for d in range(1, 10):
        P = 1 << d
        for k in range(1, d+1):
            cur = [scaled_profile(d, k, q) for q in range(P+1)]
            low = [scaled_profile(d, k-1, q) for q in range(P+1)]
            for a in range(P//2+1):
                for b in range(a+1):
                    assert cur[a] + low[b] >= cur[a+b] >= (a+b)*dim(d, k)
                    trials += 1
    return trials


def budget(n, k, m, H, L):
    N = 1 << n
    R, P = dim(m, k), 1 << m
    assert R >= 1024 and 2*P*H <= N*R
    assert 32768*P*(L+N) <= N*R*R
    b, u = n*R//64, n*P//2
    U, V = (L+N)//b, N//u
    loss = 19*n + 68*n*U + (74*n+2*b)*V
    assert P*(H+loss) < R*N


def parameters():
    state_tests = window_tests = peak_tests = 0
    for p in range(6, 13):
        n = 1 << p
        d, N = n-p, 1 << n
        lo, hi = (1 << 21)*n**3, N//(64*n)
        assert lo <= hi and 7*n*dim(d, 2) <= lo
        for k in range(1, n//32+1):
            B = dim(d, k)
            assert ((1 << 12)*n**3*B**2 << (n//8)) <= N
            state_tests += 1
            L = N*4**k//(1 << 18)
            h = 3*n*hi
            if k < 9:
                assert L+h < N
            else:
                budget(n, k, 2*k, h, L)
                window_tests += 1
                m = 2*k + isqrt(2*k*k)
                P, R = 1 << m, dim(m, k)
                cutoff = N*R**2//(32768*P) - N
                assert cutoff >= 0
                budget(n, k, m, n*B, cutoff)
                peak_tests += 1
    return state_tests, window_tests, peak_tests


def full_family():
    trials = 0
    for p in range(6, 13):
        n, d = 1 << p, (1 << p)-p
        N = 1 << n
        counts = [0]
        for i in range(d+1):
            counts.append(counts[-1]*(d-i+1)//i if i else 1)
        for i in range(1, len(counts)):
            counts[i] += counts[i-1]
        assert counts[-1]*n == N
        lo, hi = (1 << 21)*n**3, N//(64*n)
        for f in range(lo.bit_length()-1, hi.bit_length()):
            for S in {max(lo, 1 << f), min(hi, (1 << (f+1))-1)}:
                r = S//(64*n*n)
                K = (r.bit_length()-1)*r
                l = K.bit_length()-1
                H = (2*f+6)*S+f+2
                assert p <= l < d
                assert n*counts[l+1] > H
                assert 2*H < N
                trials += 1
    return trials


if __name__ == "__main__":
    for check in (counts, monomials, splits, parameters, full_family):
        print(check.__name__, check())
