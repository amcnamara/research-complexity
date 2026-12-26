"""An overlapping five-plane example and exact checks of the half restrictions."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random


def dot(a, x):
    return (a & x).bit_count() % 2


def example():
    s = {0, 1, 2, 3, 4, 8, 12, 20, 25, 30}
    planes = [set(h) for h in combinations(sorted(s), 4) if h[0] ^ h[1] ^ h[2] ^ h[3] == 0]
    assert len(planes) == 5
    assert Counter(i for h in planes for i in h) == Counter({x: 2 for x in s})
    hits = Counter()
    for h in planes:
        for y in s - h:
            span = h | {x ^ min(h) ^ y for x in h}
            assert len(span) == 8 and len(span & s) == 5
            hits.update(span)
    assert Fraction(sum(hits[i] for i in s), hits.total()) == Fraction(5, 8)
    assert len({hits[i] for i in s}) == 1
    counts = Counter()
    for d in range(1, 32):
        def pi(x):
            return min(x, x ^ d)

        target = Counter(pi(i) for h in planes for i in h)
        q = Counter()
        assert sum(1 for i in s if i ^ d in s) <= 4
        for h in planes:
            face = {pi(i) for i in h}
            if len(face) == 2:
                i, j = face
                k = next(pi(x) for x in range(32) if pi(x) not in face)
                face |= {k, k ^ i ^ j}
            assert len(face) == 4 and all(i ^ j ^ k in face for i, j, k in product(face, repeat=3))
            q.update(face)
        tv = Fraction(sum(abs(target[i]-q[i]) for i in q.keys() | target.keys()), 40)
        assert tv <= Fraction(1, 10)
        counts[tv] += 1
    # In direction 1 delete the low bit. Positives 0 and 1.
    quotient = Counter(i >> 1 for i in s)
    positives = {i for i in quotient if quotient[i] == 2}
    mixed = {i for i in quotient if quotient[i] == 1}
    assert positives == {0, 1} and mixed == {2, 4, 6, 10, 12, 15}
    full = {i: (2 if i in positives | {6, 15} else int(i in mixed)) for i in range(16)}
    clipped = {i: 2 * int(i in positives) for i in range(16)}
    assert sum(full.values()) == 12 and max(full.values()) == 2
    for a in range(1, 16):
        for side in range(2):
            h = {x for x in range(16) if dot(a, x) == side}
            for i in h:
                assert clipped[i] <= sum(full[j] for j in h - {i})
            if len(h & positives) == 1:
                assert h & mixed
    assert 3 * sum(clipped.values()) > sum(full[i] for i in mixed)
    assert clipped[0]*clipped[1] > sum(full[i]*full[i ^ 1] for i in range(2, 16, 2))
    return planes, counts


def conditional(bits, rng):
    size = 1 << bits
    weights = {i: [rng.randrange(80), rng.randrange(80)] for i in range(1, size)}
    total = sum(sum(pair) for pair in weights.values())
    squares = sum(sum(w*w for w in pair) for pair in weights.values())
    sums = [sum(pair[dot(a, i)] for i, pair in weights.items()) for a in range(size)]
    assert 2 * sum(sums) == total*size
    assert sum((2*u-total)**2 for u in sums) == size * sum((m-b)**2 for m, b in weights.values())
    hi = {i: int(pair[1] > pair[0]) for i, pair in weights.items()}
    for i, pair in weights.items():
        m, b = max(pair), min(pair)
        choices = [a for a in range(size) if dot(a, i) != hi[i]]
        assert 2*sum(sums[a] for a in choices) == len(choices)*(total-m+b)
        selected = sum(w[dot(a, j)]**2 for a in choices for j, w in weights.items())
        assert 2*selected == len(choices)*(squares-m*m+b*b)
    for i, j in combinations(weights, 2):
        first = [sums[a] for a in range(size) if dot(a, i) != hi[i] and dot(a, j) != hi[j]]
        second = [total-sums[a] for a in range(size) if dot(a, i) == hi[i] and dot(a, j) == hi[j]]
        assert len(first) == len(second) == size//4
        assert sum(first)+sum(second) == len(first)*(
            total - abs(weights[i][0]-weights[i][1]) - abs(weights[j][0]-weights[j][1])
        )
    return (size-1)*(size-2)//2


if __name__ == "__main__":
    print("planes and quotient errors:", example())
    random = Random(20261226)
    print("double exclusions:", sum(conditional(bits, random) for bits in range(2, 7) for _ in range(5)))
