"""Exact controls for core interpolation, including its support cutoff."""
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial, perm, prod


def weights(nodes):
    """Cardinal polynomials evaluated at zero."""
    return [prod(Fraction(y, y-x) for y in nodes if y != x) for x in nodes]


def placement(edges, core, positions, n):
    """Probability of meeting literals given core set and order of all labels."""
    fair = 0
    assert len(positions) == n
    for a, b in edges:
        if a in core and b in core:
            fair += 1
        elif positions[a] > positions[b]:
            return Fraction()
    return Fraction(1, 1 << fair)


def direct(edges, n, u, s):
    total = Fraction()
    for pos in permutations(range(n), u):
        core = {a for a, p in enumerate(pos) if p < s}
        total += placement(edges, core, pos, u)
    return total/perm(n, u)


def grouped(edges, n, u, s):
    total = Fraction()
    for k in range(u+1):
        for group in combinations(range(u), k):
            core = set(group)
            order = set(range(u)) - core
            freq = perm(s, k)*perm(n-s, u-k)
            if not freq:
                continue
            value = Fraction()
            for tail in permutations(order):
                ranks = {a: 0 for a in core}
                ranks.update({a: j+1 for j, a in enumerate(tail)})
                value += placement(edges, core, ranks, u)
            total += value * freq/factorial(u-k)
    return total/perm(n, u)


def placements():
    nodes = [1, 4, 9, 16]
    tri = {(0, 1), (1, 2), (2, 0)}
    for edges, u in [(tri, 3), (tri-{(2, 0)}, 3), (tri | {(0, 3)}, 4)]:
        observations = []
        for s in [0, *nodes]:
            p = direct(edges, nodes[-1], u, s)
            assert p == grouped(edges, nodes[-1], u, s)
            observations.append(p)
        prediction = sum(w*p for w, p in zip(weights(nodes), observations[1:]))
        assert (prediction == observations[0]) == (u < len(nodes))
        print("active", u, "empty", observations[0], "interpolated", prediction)


def source():
    # Large enough that all four node sizes admit a triangle.
    nodes = [10*i*i for i in range(1, 5)]
    m = 2*nodes[-1]
    main = [Fraction(comb(s, 3), 8*comb(m, 3)*(m-3)) for s in nodes]
    error = [p*Fraction(s-3, 2**(s-3)) for p, s in zip(main, nodes)]
    assert sum(a*b for a, b in zip(weights(nodes), main)) == 0
    response = sum(a*(b-c) for a, b, c in zip(weights(nodes), error, main))
    assert response != 0 and abs(response) <= 2*sum(error)
    print("source tail", float(response), "single", float(error[-1]-main[-1]))


def constants():
    for r in range(4, 21):
        nodes = [3*i*i for i in range(1, r+1)]
        w = weights(nodes)
        for i, x in enumerate(w, 1):
            assert x == Fraction((-1)**(i-1)*2*factorial(r)**2,
                                 factorial(r-i)*factorial(r+i))
        for k in range(r):
            assert sum(a*b**k for a, b in zip(w, nodes)) == int(k == 0)
    for d in (4, 5, 8, 16, 40):
        for r in (4, d, 2**d):
            m = 10**5*d*d*r*r
            t = 64*d*r*r
            b = m//(2*d)
            h = m//(2*r*r)
            assert h*t >= 16*d*m and 4*h*r*r >= m
            assert 32*(16*d*t+d) <= b*d
            # Weaken exp(-8d) to 2^(-8d).
            assert 2*r*2**d * 32*d * 4**d <= 2**(8*d)
            assert 2*r*4**d <= 32**d
    print("square weights and inequalities passed")


if __name__ == "__main__":
    placements()
    source()
    constants()
