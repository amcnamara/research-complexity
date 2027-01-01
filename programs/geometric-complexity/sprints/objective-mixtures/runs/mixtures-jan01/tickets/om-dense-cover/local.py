"""Direct geometry of the repeated-sign price face and tagged curve."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product


def word_face():
    # Positive and negative copies, an extra free bit, and both constants.
    labels = [(i, s) for i in range(7) for s in (1, 1, -1, -1)]
    labels += [(0, 1), (2, -1), (5, -1), (7, 1), (7, -1)]
    n = len(labels)
    pairs = tuple(combinations(range(n), 2))
    triples = tuple(combinations(range(n), 3))
    bits, signs = zip(*labels)
    words = list(product((-1, 1), repeat=7))
    all_words = (1 << len(words))-1
    ones = [sum(1 << i for i, w in enumerate(words) if (w+(1,))[b]*s > 0)
            for b, s in labels]
    mono = {(i, j, k): ((ones[i] & ones[j] & ones[k]) |
                        (all_words ^ (ones[i] | ones[j] | ones[k])))
            for i, j, k in triples}
    tight = [t for t in triples if mono[t] == 0]
    sums = Counter()
    for l, t in enumerate(tight):
        for e in combinations(t, 2):
            sums[e] += 1 << l
    assert set(sums) == set(pairs) and len(set(sums.values())) == len(pairs)
    on_face = count = 0
    for orient in product((-1, 1), repeat=6):
        rel = [s*(orient+(1, 1))[b] for b, s in labels]
        test = 0
        for l, w in enumerate(words):
            oriented = [a*b for a, b in zip(orient, w)]
            assigned = [oriented[k:k+2] for k in range(0, 6, 2)]
            if [1, 1] in assigned and [-1, -1] in assigned:
                test |= 1 << l
        # Vertex difference on the physical edges is the lift of one
        # positive and one negative coefficient on the bank bit pairs.
        coeff = {(0, 2): 1, (1, 2): -1}
        key = {(i, j): tuple(sorted((bits[i], bits[j]))) for i, j in pairs}
        d = {(i, j): rel[i]*rel[j]*coeff.get(key[i, j], 0) for i, j in pairs}
        assert sum(d[e]*sums[e] for e in pairs) == 0
        for t in triples:
            count += 1
            bank = ({bits[i]//2 for i in t} == {0, 1, 2}
                    and len({rel[i] for i in t}) == 1)
            assert (not (mono[t] & test)) == (not mono[t] or bank)
            if mono[t] & test:
                continue
            on_face += 1
            weights = Counter()
            for i, j in combinations(t, 2):
                a, b = key[i, j]
                if a//2 != b//2 and b < 6:
                    weights[a, b] += rel[i]*rel[j]
            expected = Counter(combinations(sorted(bits[i] for i in t), 2)) if bank else Counter()
            assert weights == expected
            assert sum(d[e] for e in combinations(t, 2)) == sum(
                expected[e]*v for e, v in coeff.items())
        rep = [next(i for i in range(n) if bits[i] == j and rel[i] == 1)
               for j in range(6)]
        a, b = [tuple(sorted((rep[i], rep[2], rep[4]))) for i in range(2)]
        assert [sum(d[e] for e in combinations(t, 2)) for t in (a, b)] == [1, -1]
        exact = Counter({e: 4*v for e, v in sums.items()})
        for t in (a, b):
            exact.update(combinations(t, 2))
        assert len(set(exact.values())) == len(pairs)
        assert sum(d[e]*exact[e] for e in pairs) == 0
    return n, len(tight), count, on_face


def curve():
    n = 6
    B = 4*n**3
    tags = [i+B*i*i+B*B*i**3 for i in range(1, n+1)]
    edges = list(combinations(range(n), 2))
    p = len(edges)
    L = [2*p*(tags[i]+tags[j]) for i, j in edges]
    points = [tuple(int(i in t and j in t) for i, j in edges)
              for t in combinations(range(n), 3)]

    def dot(u, v):
        return sum(a*b for a, b in zip(u, v))

    values = [dot(L, w) for w in points]
    assert len(set(values)) == len(values)
    assert all(x % (4*p) == 0 for x in values)

    def index(j):
        return min(j % (2*p), (-j) % (2*p))

    def direction(j):
        # Score difference multiplied by 24.
        return [48*x-8*(2*j+1)+3*(int(i == index(j+1))-int(i == index(j)))
                for i, x in enumerate(L, start=1)]

    m = p
    steps = 0
    while m <= max(values)+1:
        for j in range(min(m, 2*p)+1):
            assert index(2*m-j) == index(j)
            assert j*j+2*m*(2*m-2*j) == (2*m-j)**2
        # One fractional input and three positions on its reflected segment.
        u = (Q(1, 7), Q(2, 7), Q(4, 7))
        js = (0, m//2, m)
        x, y = sum(w*j for w, j in zip(u, js)), sum(w*j*j for w, j in zip(u, js))
        for a in (Q(0), Q(3, 11), Q(1)):
            h = 2*(m-x)*a
            assert x+h == sum(w*((1-a)*j+a*(2*m-j)) for w, j in zip(u, js))
            assert y+2*m*h == sum(w*((1-a)*j*j+a*(2*m-j)**2) for w, j in zip(u, js))
        steps += 1
        m *= 2

    checked = 0
    for i, j in combinations(range(len(points)), 2):
        if values[i] > values[j]:
            i, j = j, i
        x0, x1 = values[i], values[j]
        assert x1 >= x0+4*p
        vectors = []
        prev = 0
        for h in range(x0, x0+2*p+1):
            d = direction(h)
            assert all(v != 0 for v in d)
            lo = dot(d, points[i])
            hi = dot(d, points[j])
            assert lo < 0 < hi
            step = Q(-lo, hi-lo)
            assert prev < step < 1
            prev = step
            # All other levels are excluded by strict successive differences.
            for off in (-1, 1):
                other = direction(h+off)
                assert off*((1-step)*dot(other, points[i])+step*dot(other, points[j])) < 0
            vectors.append(d)
            checked += 1
        assert all(b-a == -32*p for a, b in zip(vectors[0], vectors[-1]))
        assert all(sum(v[c] for v in vectors[:-1]) ==
                   2*p*48*L[c]-8*((x0+2*p)**2-x0*x0) for c in range(p))
        # After removing the constant and L, the first p increments
        # give the unit basis by prefix sums.
        for c in range(p):
            acc = 0
            for j0, v in enumerate(vectors[:p], start=1):
                acc += v[c]-48*L[c]+8*(2*(x0+j0-1)+1)
                assert acc == 3*int(c+1 == j0)
    return len(points), steps, checked


if __name__ == "__main__":
    print("labels, tight triples, classifications, on face:", *word_face())
    print("pure prices, doubling steps, checked crossings:", *curve())
