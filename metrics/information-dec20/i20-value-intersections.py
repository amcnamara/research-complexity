"""Rational controls for i20-value-intersections.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product


def check_tables():
    n, m = 3, 3
    columns = list(permutations(range(n)))
    observed = Counter()
    duplicate_rows = rows = 0
    for table in product(columns, repeat=m):
        joint = Counter()
        for x, slot in product(range(n), range(m)):
            row = table[slot].index(x)
            joint[x, row] += 1
            decoys = tuple(col[row] for j, col in enumerate(table) if j != slot)
            observed[x, slot, row, decoys] += 1
        for row in range(n):
            contents = [col[row] for col in table]
            assert [joint[x, row] for x in range(n)] == [contents.count(x) for x in range(n)]
            duplicate_rows += int(len(set(contents)) < m)
            rows += 1
    assert len(observed) == n*m*n*n**(m-1)
    assert len(set(observed.values())) == 1
    return rows, duplicate_rows


def random_tests():
    # Mixed posterior and pairwise intersections at most one.
    sets = [{x, (x+1) % 7, (x+3) % 7} for x in range(7)]
    posterior = [F(i+1, 28) for i in range(7)]
    q = max(sum(w for w, g in zip(posterior, sets) if i in g) for i in range(7))
    lam = F(1, 16)
    count = 0
    for x, gx in enumerate(sets):
        weights = {i: sum(w for j, (w, g) in enumerate(zip(posterior, sets))
                          if j != x and i in g) for i in gx}
        assert sum(weights.values()) <= 1
        first = second = 0
        for bits in product(range(2), repeat=len(gx)):
            t = {i for i, b in zip(gx, bits) if b}
            prob = lam**len(t) * (1-lam)**(len(gx)-len(t))
            load = sum(weights[i] for i in t)
            hit = sum(w for w, g in zip(posterior, sets) if t & g)
            assert hit <= q + load
            first += prob * load
            second += prob * load**2
            count += 1
        assert first <= lam
        assert second-first**2 <= q*lam
    return count


def parameters():
    checks = 0
    for n in (64, 65, 80, 128, 1024):
        r = 2**n
        k = r*r
        states = 2**32*n**3*r**3
        threshold = 2**24*n**3*r
        stride = 4*threshold
        assert states <= r**4 and threshold <= k//2
        assert 2**24 >= 512*128*129
        assert 64*129**2 <= 2**21
        assert 32**2 <= 2**14
        for t in (1, threshold-1, threshold, 2*threshold-1, 2*threshold, k//2):
            p = F(t, k)
            active = 2*max(t, threshold)
            decoys = active//stride
            if decoys:
                assert t > threshold
                assert decoys * (2048*n*p/r) <= p*p/(2**14*n*n)
            up = p/(2048*r) + F(1, r**5) + F(1, 8*r**3)
            down = F(1, 2048*r) + F(1, r**5) + F(1, 8*r**3)
            assert (r-1)*up <= p and (r-1)*down <= 1-p
            checks += 1
    return checks


if __name__ == "__main__":
    print("posterior rows and repeated rows", check_tables())
    print("subset tests", random_tests())
    print("parameter checks", parameters())
