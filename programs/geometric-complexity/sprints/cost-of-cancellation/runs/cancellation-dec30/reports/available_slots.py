"""Finite checks for the projected two-bank lift. All arithmetic is exact."""
from itertools import combinations, product
from math import comb
from collections import Counter


def caps():
    cases = 0
    for m in (128, 256, 512, 1024, 2048):
        mass = [0]*(m+2)
        for j in reversed(range(m+1)):
            mass[j] = mass[j+1] + comb(m, j)
        j = 1
        s = 1
        for group in range(1, m+1):
            while 24**(s+1) <= group:
                s += 1
            while mass[j]*256*group > 2**m:
                j += 1
            assert (2*j-m) > 0 and 4*(2*j-m)**2 >= s*m
            assert j*4 <= 3*m
            assert mass[j]*1024*group > 2**m
            assert mass[j]*256*group <= 2**m < mass[j-1]*256*group
            cases += 1
    return cases


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def moments():
    count = 0
    for m in range(2, 9):
        words = list(product((-1, 1), repeat=m))
        for j in range(m//2+1, m+1):
            for a in words:
                active = [x for x in words if dot(a, x) >= 2*j-m]
                total = sum(dot(a, x) for x in active)
                assert all(m*sum(x[i] for x in active) == a[i]*total
                           for i in range(m))
                count += 1
    return count


def minor(a, i, j):
    return [r[:j]+r[j+1:] for r in a[:i]+a[i+1:]]


def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * t * det(minor(a, 0, j)) for j, t in enumerate(a[0]))


def survive():
    # At four signs the cap is a singleton. Use all sign pairs. Every
    # group of three selector tests deletes rows or columns of this grid.
    m = 4
    words = list(product((-1, 1), repeat=m))
    coords = range(m)
    grams = {}
    for k in range(4):
        for erased in combinations(range(16), k):
            keep = [v for i, v in enumerate(words) if i not in erased]
            gram = [[sum(v[i]*v[j] for v in keep) for j in coords]
                    for i in coords]
            delta = det(gram)
            adj = [[(-1)**(i+j)*det(minor(gram, j, i)) for j in coords]
                   for i in coords]
            assert delta > 0
            assert all(dot(adj[i], gram[j]) == delta*int(i == j)
                       for i in coords for j in coords)
            # The inverse frame trace equals the sum of squared dual lengths.
            assert sum(dot(r, v)**2 for r in adj for v in keep) == (
                delta*sum(adj[i][i] for i in coords))
            grams[frozenset(erased)] = delta
    count = 0
    for tests in product(range(32), repeat=3):
        removed = [frozenset(t%16 for t in tests if t//16 == bank)
                   for bank in range(2)]
        # The two surviving Gram matrices form a tensor product.
        assert grams[removed[0]]*grams[removed[1]] > 0
        count += 1
    return len(grams), count


def hidden():
    # Integer coefficients of eight times each perturbed cell.
    # Mask multiplication is symmetric difference for sign characters.
    m, k, h = 16, 4, 8
    used = set()
    cells = 0
    for a, b, left, right in product(range(m), range(m), (-1, 1), (-1, 1)):
        mask = next(t for t in combinations(range(m), h)
                    if a not in t and t not in used)
        used.add(mask)
        z = sum(1 << i for i in mask)
        x, y = 1 << a, 1 << (m+b)
        base = {0: 2, x: 2*left, y: 2*right, x+y: 2*left*right}
        new = Counter(base)
        for t, v in base.items():
            new[t ^ z] += v//2
        assert {t: v for t, v in new.items() if t.bit_count() < h} == base
        assert {t: v for t, v in new.items() if t.bit_count() == h} == {z: 1}
        assert (z % (1 << m)).bit_count() > k
        for u, v, w in product((-1, 1), repeat=3):
            value = int((u, v) == (left, right))
            assert (value*(2+w) > 0) == bool(value)
        cells += 1
    # Here the pattern is (Xbit,Ybit) and the price specifies one bit.
    tests = 0
    for side, bit, x, y in product((0, 1), repeat=4):
        term = (x-bit)*y if side == 0 else x*(y-bit)
        pattern = (1-bit, 1) if side == 0 else (1, 1-bit)
        assert term == (1-2*bit)*int((x, y) == pattern)
        assert pattern[side] != bit
        tests += 1
    return cells, tests


if __name__ == "__main__":
    print("binomial thresholds", caps())
    print("sign cap moments", moments())
    print("surviving Grams, tests", *survive())
    print("private parities, exact cell identities", *hidden())
