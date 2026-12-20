"""Finite directed-cycle, near-collision, leakage and support-section controls."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random


def forward():
    pairs = moves = 0
    for h, l in [(2, 5), (3, 4), (4, 3), (5, 3)]:
        words = list(product(range(h), repeat=l))
        weights = [3**i-2*i for i in range(l)]
        for x, y in product(words, repeat=2):
            factors = []
            for a, b in zip(x, y):
                # Delete one basis coordinate using zero row sum.
                factors.append(sum(((a == j)-((a+1) % h == j))*((j == b)-(b == h-1))
                                   for j in range(h-1)))
            diff = [(b-a) % h for a, b in zip(x, y)]
            ok = max(diff) <= 1
            assert prod(factors) == ((-1)**sum(diff) if ok else 0)
            pairs += 1
            if not ok:
                continue
            moves += 1
            def sums(z, mask):
                return [sum(w for w, label, on in zip(weights, z, mask)
                            if on and label == c) for c in range(h)]
            left, right = (sums(z, [1]*l) for z in (x, y))
            moved = sums(x, diff)
            assert all(right[c]-left[c] == moved[c-1]-moved[c] for c in range(h))
    print("tensor entries, transfer identities", pairs, moves)


def letters(d):
    # Encode all t-bit subwords of a (2t+1)-bit input by separate one-hot vectors.
    t = d//2
    groups = [[], []]
    for x in product((0, 1), repeat=d):
        s = tuple(int(tuple(x[i] for i in I) == a)
                  for I in combinations(range(d), t) for a in product((0, 1), repeat=t))
        groups[sum(x) % 2].append(s)
    u, v = groups
    def moments(words):
        return [sum(w[i]*w[j] for w in words)
                for i in range(len(words[0])) for j in range(i+1)]
    assert moments(u) == moments(v)
    assert set(u).isdisjoint(v)
    return u, v


def centers():
    rng = Random(1612)
    trials = 0
    for d in (3, 5):
        u, v = letters(d)
        h, bits = len(u), len(u[0])
        for digits in (1, 50, 200):
            for _ in range(8):
                B = 10**digits
                def vec(b):
                    return [rng.randint(-b, b) for _ in range(bits)]
                def dot(x, y):
                    return sum(a*b for a, b in zip(x, y, strict=True))
                # Every color has two changed locations, with arbitrary
                # large summands and an aggregate perturbed by small errors.
                common = vec(B)
                sites = []
                for color in range(h):
                    first = vec(B)
                    second = [b-a+r for a, b, r in zip(first, common, vec(1))]
                    sites.extend([(color, first), (color, second)])
                rng.shuffle(sites)
                def images(words):
                    return [sum(dot(site, words[(color+j) % h]) for color, site in sites)
                            for j in range(h)]
                x, y = images(u), images(v)
                z = sum(dot(common, s) for s in u)
                delta = [b-a for a, b in zip(x, y)]
                assert sum(delta) == 0
                assert max(map(abs, delta)) <= h*bits
                R = max(abs(a-z) for a in x)
                change = sum(b*b-a*a for a, b in zip(x, y))
                assert change == sum(2*(a-z)*r+r*r for a, r in zip(x, delta))
                assert abs(change) <= 2*h**2*R*bits + h**3*bits**2
                trials += 1
    print("rotation lengths 4 and 16, centers through 200 digits", trials)


def leakage():
    # 0,1 are supported and 2 is an outsider. Correlated arbitrary competitor.
    n, m = 6, 3
    raw = {x: 1+sum((i+2)*a*b for i, (a, b) in enumerate(zip(x, x[1:])))
           for x in product(range(3), repeat=n)}
    z = sum(raw.values())
    loc = list(combinations(range(n), m))
    tests = 0
    for inside in product(range(3), repeat=m):
        d = inside.count(2)
        mass = 0
        for J in loc:
            for outside in product(range(2), repeat=n-m):
                word = list(outside)
                for i, a in zip(J, inside):
                    word.insert(i, a)
                mass += raw[tuple(word)]
        # Summation over the outside equals expectation of q divided by its
        # outside reference. Independent of the supported reference weights.
        assert F(mass, z*len(loc)) <= F(m, n)**d
        tests += 1
    print("fixed-subset leakage inequalities", tests)


def records():
    n, k = 7, 2
    fibers = defaultdict(list)
    for word in product(range(3), repeat=n):
        prefix = word[:k]
        support = set(prefix)
        pins = tuple((i, word[i]) for i in range(k, n) if word[i] not in support)
        total = sum(a for a in word[k:] if a in support)
        fibers[prefix, pins, total].append(word)
    for (prefix, pins, total), words in fibers.items():
        remain = n-k-len(pins)
        choices = [y for y in product(set(prefix), repeat=remain) if sum(y) == total]
        assert len(words) == len(choices)
    assert sum(map(len, fibers.values())) == 3**n
    print("disjoint prefix, outsider and remaining margin records", len(fibers))


if __name__ == "__main__":
    forward()
    centers()
    leakage()
    records()
