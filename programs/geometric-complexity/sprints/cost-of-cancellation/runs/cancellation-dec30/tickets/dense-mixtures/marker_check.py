"""Enumerate two phase orders and their observable marker changes exactly."""
from fractions import Fraction
from itertools import product


def row_rank(rows):
    basis = {}
    for row in rows:
        x = list(map(Fraction, row))
        for i, a in enumerate(x):
            if not a:
                continue
            if i not in basis:
                basis[i] = [b/a for b in x]
                break
            x = [b-a*c for b, c in zip(x, basis[i])]
    return len(basis)


def run(h, ordinary, t):
    p = h+ordinary
    left = list(range(p))
    right = list(range(p, 2*p))
    markers = right[:h]+left[:h]

    def weave(side, pins, gaps):
        order = []
        for i in range(h+1):
            order += [v for v, k in zip(side, gaps) if k == i]
            order += pins[i:i+1]
        return order

    total = 0
    weighted, plain = set(), set()
    rows = set()
    for g in product(range(h+1), repeat=2*ordinary):
        order = (weave(left[h:], right[:h], g[:ordinary]) +
                 weave(right[h:], left[:h], g[ordinary:]))
        b, c = [], []
        for v in markers:
            others = [u for u in order[:order.index(v)] if (u < p) != (v < p)]
            c.append(len(others))
            b.append(sum(2**p + 2**(p-1-u % p) + 2**(p-1-v % p) for u in others))
            for i in range(t):
                # One selector-marker basis direction incorporates all fixed
                # projected coordinates. Also keep all variable payload pairs.
                head = [int((i, v) == key) for key in product(range(t), markers)]
                tail = [int(v == w and u in others) for w in markers
                        for u in (right[h:] if w < p else left[h:])]
                rows.add(tuple(head+tail))
        total += 1
        weighted.add(tuple(b))
        plain.add(tuple(c))
    assert len(weighted) == total > len(plain)
    assert row_rank(rows) == 2*t*h+2*h*ordinary
    print("one-selector orders, perturbed images, uniform images, projected rank",
          total, len(weighted), len(plain), row_rank(rows))


if __name__ == "__main__":
    run(1, 3, 3)
    run(2, 3, 2)
    run(3, 2, 2)
