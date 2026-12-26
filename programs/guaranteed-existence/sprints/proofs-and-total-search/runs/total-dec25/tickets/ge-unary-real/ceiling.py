"""Rank inversion at the terminal link, with exact signed weights for every matching."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial

from count import fall


def pricing(n):
    delta = F(1, 2**n)
    H = n+delta
    weights = ([F(1)] + [F(0)]*(n-1), [F(1, n)]*n, [F(2, 2*n-1)]*(n-1)+[F(1, 2*n-1)])
    # Group by the activity and actual partner at each end of each tested edge.
    # Use −1 for an inactive left port and −2 for an unmatched active one.
    table = Counter()
    norm = F(0)
    count = 0
    for a in range(2*n+1):
        act = F(fall(H, a)*fall(2*n-H, 2*n-a), factorial(2*n))
        for s in range(min(a, n)+1):
            inv = sum(F((-1)**j*comb(a-s, j)*fall(n-s, j), fall(H, s+j))
                      for j in range(min(a-s, n-s)+1))
            cells = Counter()
            num = 0
            for active in combinations(range(2*n), a):
                for left in combinations(active, s):
                    for right in permutations(range(n), s):
                        num += 1
                        row = [-2 if u in active else -1 for u in range(2*n)]
                        col = [0]*n  # right default slot is the first
                        for u, v in zip(left, right):
                            row[u], col[v] = v, u
                        for u, p in enumerate(row):
                            for v, q in enumerate(col):
                                cells[u, v, p, q] += 1
            count += num
            norm += num*act*inv
            for z, freq in cells.items():
                table[z] += freq*act*inv
    assert norm == 1
    for j, pi in enumerate(weights):
        values = Counter()
        for (u, v, left, right), w in table.items():
            for slot, factor in (enumerate(pi) if left == -2 else [(left, F(1))]):
                if (slot == v) == (right == u):
                    continue
                pattern = (slot >= v, slot > v, right >= u, right > u)
                values[u, v, pattern] += w*factor
        peak = F(0)
        for u in range(2*n):
            for v in range(n):
                target = delta*pi[v]/(2*n)
                assert sum(z for (p, q, _), z in values.items() if (p, q) == (u, v)) == target
                if u in (0, 2*n-1):
                    pattern = (True, False, u == 0, u == 0)
                    assert values[u, v, pattern] == target
        for (u, v, bits), z in values.items():
            if not z:
                continue
            assert bits[:2] == (True, False) and bits[2] == bits[3]
            r = 4-int(v == n-1)-int(u in (0, 2*n-1))
            peak = max(peak, abs(z)/2**r)
        prediction = delta*max(*pi[:-1], 2*pi[-1])/(16*n)
        assert peak == prediction
        print('n, latent assignments, law, bare peak', n, count, j, peak)


def scalar():
    for n in range(256, 260):
        assert 16*n*n*F(3, 4)**(n//4-4) < 1
        assert 3*(n+4)**2 < 4*n*n
    for n in (32, 128, 256, 513):
        H, delta = n+F(1, 2**n), F(1, 2**n)
        for k in (1, n//8, n//4):
            # Worst record sum using s ≤ k−d separately at every d.
            mass = sum(comb(k-1, d-1)*abs(fall(delta, d)/fall(H-k+d, d))
                       for d in range(1, k+1))
            assert mass*H/(2*n) <= delta/n
    print('scalar checks passed')


if __name__ == '__main__':
    for m in (2, 3, 4):
        pricing(m)
    scalar()
