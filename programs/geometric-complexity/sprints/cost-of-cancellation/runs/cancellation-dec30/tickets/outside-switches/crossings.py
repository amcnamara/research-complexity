"""Exact coordinate tests for switches.md, with a tied outside bit."""
from itertools import combinations, product
from random import Random

rng = Random(20261230)
cells = list(product(range(2), repeat=2))
s, f = 8, 4
B = [(i,) for i in range(s)] + list(combinations(range(s), 2))
F = [(i,) for i in range(s, s+f)] + list(combinations(range(s, s+f), 2))
D = B + F + list(product(range(s), range(s, s+f)))
assert len(set(D)) == 78


def display(word, coordinates):
    return tuple(word[p[0]] * word[p[-1]] for p in coordinates)


def dot(p, q):
    return sum(x*y for x, y in zip(p, q, strict=True))


def outside(j, k, digits, tied):
    return (j, int(k == 0), int(k == 1), *(x >> bit & 1 for x in digits
                                          for bit in range(2)), tied)


def crossing(A):
    price = {}
    for j, i in product(range(2), repeat=2):
        y = s+2*j+i
        for bit in range(2):
            price[3+2*i+bit, y] = 2**bit
        for k in range(2):
            price[1+k, y] = -A[j, k][i]
    return tuple(price.get(p, 0) for p in D)


def correlated():
    tests = 0
    words = {x: display(x, B) for x in product(range(2), repeat=s)}
    for j, k in cells:
        for digits in product(range(4), repeat=2):
            winners = {outside(j, k, digits, i) for i in range(2)}
            x = outside(j, k, digits, 0)
            # Scale the all-positive outside test by 8s, leaving the last bit tied.
            a = [0 if s-1 in p else
                 8*s*(1+x[p[0]]) if len(p) == 1 else
                 -1 if all(x[t] for t in p) else -32*s*s for p in B]
            value = dot(a, words[x])
            for w, v in words.items():
                if w in winners:
                    assert dot(a, v) == value
                else:
                    assert dot(a, v) < value
                tests += 1
            # The sign graph reads every selector as one. The unselected
            # selector contributes zero at every true outside winner.
            assert a[1+(1-k)] > 0 and all(w[1+(1-k)] == 0 for w in winners)
    print("correlated word comparisons", tests)


def comparisons():
    trials = rows = ties = 0
    background = tuple(rng.randrange(-19, 20) for _ in D)
    for case in range(40):
        A, other = [{e: (rng.randrange(4), rng.randrange(4)) for e in cells}
                    for _ in range(2)]
        if case == 0:
            A = {e: (0, 0) for e in cells}
        if case == 1:
            A = {e: (3, 3) for e in cells}
        z = crossing(A)
        p, q = [tuple((rng.randrange(-100, 101)*10**40 if c in B else 0)+b+r
                      for c, b, r in zip(D, background, reading, strict=True))
                for reading in (z, crossing(other))]
        mixture = [0]*len(D)
        expected = 0
        for j, k in cells:
            e = j, k
            for tied, fixed in product(range(2), product(range(2), repeat=2)):
                x = outside(j, k, A[e], tied)
                vertices = {}
                for free in product(range(2), repeat=2):
                    bits = fixed+free if j else free+fixed
                    vertices[free] = display(x+bits, D)
                assert len(set(dot(z, v) for v in vertices.values())) == 1
                ties += 1
                for a, b in combinations(vertices, 2):
                    delta = [u-v for u, v in zip(vertices[a], vertices[b], strict=True)]
                    assert not any(delta[:len(B)])
                    reading = sum((other[e][i]-A[e][i])*(a[i]-b[i]) for i in range(2))
                    assert dot(p, delta)-dot(q, delta) == reading
                    scale = rng.randrange(-8, 9)
                    expected += scale*reading
                    for i, v in enumerate(delta):
                        mixture[i] += scale*v
                    rows += 1
        assert dot(p, mixture)-dot(q, mixture) == expected
        trials += 1
    print("free group ties, individual readings, signed mixtures", ties, rows, trials)


if __name__ == "__main__":
    correlated()
    comparisons()
