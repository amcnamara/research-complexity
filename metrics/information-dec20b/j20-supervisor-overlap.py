"""Exact controls for retained overlap, including illegal proposal mass."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod

E = (0, 3, 5, 6)
rows = [(1, 1, 1, 1), (6, 2, 1, 1), (93, 4, 2, 1), (5, 4, 3, 0),
        (0, 1, 1, 0), (0, 0, 0, 1), (2, 3, 3, 4), (1, 1, 99, 99)]


def corner(row):
    p = [F(a, sum(row)) for a in row]
    if min(p) == 0:
        return dict(zip(E, p)), dict(zip(E, p))
    v = sorted(p)
    t = next(z for z in (sum(v[:k]) / (k - 1) for k in range(2, 5)) if
             sum(min(1, a / z) for a in p) == 3)
    w = [max(t, a) for a in p]
    assert sum(w) - min(w) == 1
    omit = [1 - a / b for a, b in zip(p, w)]
    assert sum(omit) == 1
    for j, a in enumerate(p):
        assert sum(w[j] * omit[k] for k in range(4) if k != j) == a
    # Product of the four odd blank probabilities equals the even product.
    fourth = [prod((t / b)**(((y ^ a).bit_count()-2)**2)
                   for a, b in zip(E, w)) for y in range(8)]
    assert prod(fourth[y] for y in E) == prod(fourth[y] for y in range(8) if y not in E)
    assert all(fourth[y] == (t / b)**4 for y, b in zip(E, w))
    return dict(zip(E, p)), dict(zip(E, w))


def proposal(seed):
    weights = {}
    for x in product(range(8), repeat=2):
        bits = [(a >> i) & 1 for a in x for i in range(3)]
        score = sum((2 * i + seed) % 5 * a for i, a in enumerate(bits))
        score += sum((((i+2)*(j+5)+seed) % 9 - 4) * bits[i] * bits[j]
                     for i in range(6) for j in range(i))
        weights[x] = F(2)**score
    return {x: a / sum(weights.values()) for x, a in weights.items()}


def deficit(p, w, size):
    if not p:
        return 0
    u = p / w
    return sum(comb(size, h)*u**h*(1-u)**(size-h)*max(0, p - h*w/size)
               for h in range(size+1))


def check():
    laws = [proposal(i) for i in range(3)]
    count = exact = 0
    for (p, w), (q, v) in product(map(corner, rows), repeat=2):
        target = {(x, y): p[x]*q[y] for x, y in product(E, repeat=2)}
        proposals = [[laws[0]], laws[1:], laws]
        if not min(p.values()) and not min(q.values()):
            proposals.append([target])
        for size in [1, 2, 3, 7, 16, 64]:
            expected = sum(deficit(a, w[x]*v[y], size)
                           for (x, y), a in target.items())
            for mix in proposals:
                m = len(mix)
                alpha = sum(min(a, sum(law[u] for law in mix)/m)
                            for u, a in target.items())
                assert 4*size*max(0, expected + alpha - 1)**2 <= m-alpha**2
                if alpha == 1 and m == 1:
                    assert expected == 0
                    exact += 1
                count += 1
    # A deficient sensor with four distinct columns. The boundary law
    # has the same mean Bernoulli observation as the uniform law.
    for p in [[F(1, 4)]*4, [0, F(1, 2), F(1, 2), 0]]:
        assert sum(a*F(i+1, 5) for i, a in enumerate(p)) == F(1, 2)
    print(count, "binomial comparisons,", exact, "zero-remainder cases")


if __name__ == "__main__":
    check()
