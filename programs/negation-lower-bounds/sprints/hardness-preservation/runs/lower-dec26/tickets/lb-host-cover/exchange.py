"""Check the exact-weight exchange in small set systems and a prime field."""

from collections import Counter
from itertools import combinations, product
from random import Random


def subsets(s, size):
    return map(frozenset, combinations(sorted(s), size))


def check_one(witnesses, k, p, S, R, B, stats, exact):
    P, live = B | R, S | R
    assert S in witnesses and len(R) == 2*k and not (B & live) and len(B) == p-k
    if any(W <= P for W in witnesses):
        stats['pool already true'] += 1
        return
    stats['good pool'] += 1
    stats['overlap'] += bool(R & S)
    # Collect every possible exterior part, then test inclusion minimality.
    options = {W - P for W in witnesses if W <= P | S}
    minimal = {K for K in options if not any(J < K for J in options)}
    assert minimal and all(K and K <= S - P for K in minimal)
    stats['proper minimization'] += (S - P) not in minimal
    stats['multiple minima'] += len(minimal) > 1
    for K in minimal:
        assert all(W - P == K for W in witnesses if W <= P | K)
        stats['two or more necessary'] += len(K) >= 2
        for W in witnesses:
            if not W <= P | K:
                continue
            choices = subsets((R | K) - W, k - len(W - B))
            for extra in choices:
                X = B | (W - B) | extra
                free = R - X
                assert len(X) == p and len(free) >= k and K <= W <= X
                assert X - live == B
                stats['padded winners'] += 1
                changes = []
                for v in K:
                    assert not any(T <= X - {v} for T in witnesses)
                    for w in free:
                        Y = (X - {v}) | {w}
                        assert len(Y) == p and Y - live == B and W - Y == {v}
                        assert not any(T <= Y for T in witnesses)
                        changes.append(X ^ Y)
                        stats['promised exchanges'] += 1
                if exact:
                    # Every set of indices read on an accepting path must hit
                    # every change. Try all supports, even irrelevant live bits.
                    for r in range(len(live) + 1):
                        for read in subsets(live, r):
                            distinguishes = all(read & z for z in changes)
                            assert distinguishes == (K <= read or free <= read)
                            if distinguishes:
                                assert len(read) >= min(len(K), len(free))
                            stats['supports'] += 1
                else:
                    break  # one padding for each choice of W on the larger field


def small():
    m, k, p = 8, 2, 3
    domain = frozenset(range(m))
    stats = Counter()
    for edges in (((0, 1), (1, 2), (2, 3)),
                  ((0, 1), (1, 2), (0, 2), (3, 4)),
                  ((0,), (1, 2), (3, 4), (3, 5))):
        witnesses = tuple(map(frozenset, edges))
        for S in witnesses:
            for R in subsets(domain, 2*k):
                for B in subsets(domain - (S | R), p-k):
                    check_one(witnesses, k, p, S, R, B, stats, True)
    for key in ('pool already true', 'proper minimization', 'multiple minima',
                'two or more necessary', 'overlap', 'supports'):
        assert stats[key] > 0, key
    print('three systems', dict(stats))


def polynomial():
    # A finite model of the witness definition, outside the asymptotic regime.
    m, k, c, p = 43, 5, 2, 8
    domain = frozenset(range(m))
    images = [frozenset(sum(a*x**j for j, a in enumerate(coeffs)) % m
                        for x in range(1, k+1))
              for coeffs in product(range(m), repeat=c)]
    for r in range(1, c+1):
        hits = Counter(J for S in images for J in subsets(S, r))
        assert max(hits.values()) * m**r <= len(images) * k**r
    witnesses = sorted({S for S in images if 2*len(S) >= k}, key=sorted)
    rng = Random(9026)
    stats = Counter()
    for _ in range(160):
        S = rng.choice(images)
        if 2*len(S) < k:
            stats['invalid'] += 1
            continue
        R = frozenset(rng.sample(sorted(domain), 2*k))
        B = frozenset(rng.sample(sorted(domain - (S | R)), p-k))
        check_one(witnesses, k, p, S, R, B, stats, False)
    for key in ('pool already true', 'overlap', 'two or more necessary',
                'proper minimization', 'promised exchanges'):
        assert stats[key] > 0, key
    print('prime', m, 'images', len(images), 'witnesses', len(witnesses), dict(stats))


if __name__ == '__main__':
    small()
    polynomial()
