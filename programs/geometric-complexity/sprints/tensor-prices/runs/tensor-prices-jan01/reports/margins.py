"""Exact checks for the two structural margin comparisons. No optimization."""
from itertools import product
from random import Random
from fractions import Fraction


def encode(bits):
    a = 1
    for j, b in enumerate(reversed(bits), 1):
        a = (1 << j) + (a if b else -a)
    return a


def uneven(x, side, table, sizes):
    """Packing with distinct address sizes. Scale is P cubed."""
    i, j, k = x
    a, b, c = sizes
    z = table[i, j]
    p = 2 << c
    for u in range(a):
        yield int(i == u) if side else p * (p*p*(i != u) - (table[u, j]-z)**2)
    for t in (0, p):
        for v in range(b):
            if side:
                yield p*p*(j != v) + (table[i, v]-t)**2 - (z-t)**2
            else:
                yield (j == v) * (z if t else p-z)
    for l in range(c):
        z -= 1 << (c-l)
        pos, neg, hit = max(z, 0), max(-z, 0), int(k == l)
        if side:
            yield from (4*p*(pos-hit), 4*p*hit, 4*p*neg, p*(p*p-4)*hit)
        else:
            yield from (neg, neg-hit, pos, 1-hit)
        z = abs(z)
    assert z == 1
    for val, size in zip(x, sizes):
        for u in range(size):
            yield int(val == u) if side else p**3*((val ^ u).bit_count() - (val != u))


def line(x, lengths):
    k, weight = 0, 1
    for val, length in reversed(list(zip(x, lengths))):
        for j in range(length):
            k = (2*((val >> j) & 1)-1) * (weight + k)
            weight *= 2
    return k


def check_packing():
    rng = Random(125)
    entries = tight = 0
    for sizes in [(1, 2, 2), (2, 4, 1), (8, 4, 2), (4, 8, 4), (2, 4, 8)]:
        a, b, c = sizes
        p = 2 << c
        domain = list(product(*(range(d) for d in sizes)))
        points = {x: line(x, [d.bit_length()-1 for d in sizes]) for x in domain}
        assert sorted(points.values()) == list(range(1-len(domain), len(domain), 2))
        patterns = range(1 << len(domain)) if len(domain) <= 8 else [
            rng.getrandbits(len(domain)) for _ in range(4)]
        for mask in patterns:
            col = {x: (mask >> i) & 1 for i, x in enumerate(domain)}
            table = {(i, j): encode([col[i, j, k] for k in range(c)])
                     for i, j in product(range(a), range(b))}
            vectors = {x: list(uneven(x, col[x], table, sizes)) for x in domain}
            for v in vectors.values():
                assert min(v) >= 0 and len(v) == 2*a + 3*b + 5*c
            for x, y in product([x for x in domain if col[x]],
                                [x for x in domain if not col[x]]):
                ham = sum((u ^ v).bit_count() for u, v in zip(x, y))
                dist = (points[x]-points[y])**2
                assert dist >= ham
                val = sum(s*t for s, t in zip(vectors[x], vectors[y]))
                assert val == p**3 * ham - 4*p
                for budget in (c, c+2):
                    scale = 4**budget
                    paid = scale * val + p**3 * (scale*(dist-ham) + scale//4**c - 1)
                    assert paid == p**3 * (scale*dist - 1)
                    tight += budget == c
                    entries += 1
    return entries, tight


def check_comparison():
    count = 0
    for n in range(1, 8):
        words = list(product((0, 1), repeat=n))
        for y in words:
            # Affine functional with negative value on y.
            slope = [(-1 if bit else 1)*(i+1) for i, bit in enumerate(y)]
            m = max(map(abs, slope))
            delta = Fraction(1, 4*m)
            by = -Fraction(1, 2)
            for x in words:
                if x == y:
                    continue
                bx = by + sum((a-b)*c for a, b, c in zip(x, y, slope))
                labels = [Fraction(1) - Fraction((a-b)*c, m)
                          for a, b, c in zip(x, y, slope) if a != b]
                terms = [bx/m, -by/m-delta, *labels]
                assert min(terms) >= 0 and sum(terms) == len(labels)-delta
                count += 1
    return count


if __name__ == "__main__":
    print("scaled entries, tight budgets", *check_packing())
    print("affine payments", check_comparison())
