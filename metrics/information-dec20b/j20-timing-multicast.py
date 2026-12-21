"""Independent finite controls for group announcements. No full pilot run."""
from fractions import Fraction as F
from itertools import product
from math import comb


def corners():
    # All positive compositions of small batch sizes into groups and digits.
    total = tight = 0
    for m in range(1, 10):
        for left, right in product(range(1 << (m-1)), repeat=2):
            cells = set()
            g = k = 0
            for i in range(m):
                cells.add((g, k))
                g += (left >> i) & 1
                k += (right >> i) & 1
            assert len(cells) == 1 + (left | right).bit_count()
            assert len({i+j for i,j in cells}) == len(cells)
            assert len(cells) <= g+k+1
            tight += len(cells) == g+k+1
            total += 1
    return total, tight


def allocation():
    # Reserved tail is maximally interleaved. Only assignments are sorted.
    total = 0
    for d in (2, 3, 4, 5, 8, 15, 16, 17, 64, 65, 256, 1025):
        L = ((d-1).bit_length()+1)//2
        assert 4**(L-1) < d <= 4**L
        for n in (1280, 1440, 2520):
            m = [n//(10*(1 << j)) for j in range(1, L+1)]
            assert sum(m) <= n//10
            assert sum(F(n, a*4**j) for j,a in enumerate(m, 1)) <= 20
            for G in range(1, n+1):
                if n % G:
                    continue
                tail = list(range(n-n//10, n))
                for key in (lambda i: i % G, lambda i: i//(n//G)):
                    order = sorted(tail, key=key)
                    cells = set()
                    i = 0
                    for j,a in enumerate(m):
                        for user in order[i:i+a]:
                            cells.add((key(user),j))
                        i += a
                    H = d*len(cells)
                    assert H <= d*(G+L-1)
                    assert sum(d*(n//G) for _ in cells) == H*(n//G)
                    total += 1
    return total


def digits():
    tests = 0
    for d in range(2, 9):
        p = [F(i+1, comb(d+2, 2)) for i in range(d+1)]
        for offset in range(-4, 5):
            c = [F((i*i+offset) % 9-4, 4) for i in range(d+1)]
            residual = [v-c[0] for v in c]
            value = c[0]
            for k in range(1, 11):
                w = F(1, 2**k)
                z = [0]+[1 if x >= 0 else -1 for x in residual[1:]]
                residual = [x-2*w*y for x,y in zip(residual,z)]
                assert max(map(abs, residual)) <= 2*w
                for y in (-1, 1):
                    probs = [(1+F(y*u, 8))/2 for u in z]
                    assert max(probs)*7 <= min(probs)*9
                    value += 16*w*y*sum(x*r for x,r in zip(probs,p))
                assert value + sum(x*r for x,r in zip(residual,p)) == sum(
                    x*r for x,r in zip(c,p))
                tests += 1
    return tests


if __name__ == '__main__':
    print("partition pairs and sharp corners", corners())
    print("allocations", allocation())
    print("conditional identities", digits())
