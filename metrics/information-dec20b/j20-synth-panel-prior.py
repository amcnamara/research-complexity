"""Exact checks of one panel's likelihood and its four-query simulation."""
from itertools import product
from math import prod


def instance(w):
    parts = [range(w*j, w*j+w) for j in range(3)]
    masks = [sum(1 << i for i in p) for p in parts]
    edges = [sum(1 << i for i in e) for e in product(*parts)]
    return masks, edges, range(1 << (3*w))


def parity(z, edge):
    return (z & edge).bit_count() % 2


def single(w):
    # A set bit represents a negative sign.
    masks, edges, words = instance(w)
    full = len(words)-1
    for e in edges + [None]:
        def ask(u):
            return e is not None and (u & e) == e
        counts = [0]*len(words)
        for z in words:
            if not ask(full):
                counts[z] += 4
                continue
            odd = sum(ask((full ^ a) | z) for a in masks) % 2
            counts[z ^ (masks[0]*odd)] += 3
            counts[z ^ (masks[0]*(1-odd))] += 1
        for z in words:
            assert counts[z] == (4 if e is None else 6-4*parity(z, e))
    return (len(edges)+1)*len(words)


def mixture(w, t):
    _, edges, words = instance(w)
    # 2^t times each product likelihood, summed over edges.
    rows = [[3-2*parity(z, e) for e in edges] for z in words]
    scale = len(edges)*(2**t)
    residual = 0
    for history in product(rows, repeat=t):
        num = sum(prod(col) for col in zip(*history))
        residual += (num-scale)**2
    assert residual == len(words)**t * len(edges) * (5**t - 4**t)
    return len(words)**t


if __name__ == "__main__":
    print("simulation bins", sum(single(w) for w in range(1, 5)))
    print("mixture histories", sum(mixture(2, t) for t in range(1, 4)))
