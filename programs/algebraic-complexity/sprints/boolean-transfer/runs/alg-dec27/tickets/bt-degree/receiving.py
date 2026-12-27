"""Compare marker restoration with the existing Hasse correction over F2."""
from itertools import combinations, product
from math import comb, log2

from markers import parity
from reverse import mul, one


def positions(word, order):
    # A leaf contributes either its y identifier or its own private x copy.
    # Only the chosen y identifiers can merge while reducing a marker term.
    def generate():
        for marked in combinations(range(len(word)), order):
            for use_y in product((False, True), repeat=order):
                take = {j for j, b in zip(marked, use_y) if b}
                ids = {word[j] for j in take}
                others = [x for j, x in enumerate(word) if j not in take]
                yield tuple(sorted(others + list(ids)))
    return parity(generate())


def hasse(powers):
    # For each identifier, form every binomial coefficient times
    # x^(m-j) [ x(1+x)^j + (1+x)x^j ]. Keep ordinary powers in the result.
    layers = [one]
    for i, m in enumerate(powers):
        line = []
        for j in range(m+1):
            first = {(i,)*(1+b) for b in range(j+1) if comb(j, b) % 2}
            second = {(i,)*j, (i,)*(j+1)}
            line.append(mul({(i,)*(m-j)}, first ^ second) if comb(m, j) % 2 else set())
        nxt = [set() for _ in range(len(layers)+m)]
        for a, before in enumerate(layers):
            for b, entry in enumerate(line):
                nxt[a+b] ^= mul(before, entry)
        layers = nxt
    return layers


def replay():
    count = 0
    for powers in product(range(9), repeat=3):
        if sum(powers) > 8:
            continue
        word = tuple(i for i, m in enumerate(powers) for _ in range(m))
        layers = hasse(powers)
        assert len(layers) == len(word) + 1
        for order, layer in enumerate(layers):
            assert positions(word, order) == layer
            count += 1
        assert parity(mon for layer in layers for mon in layer) == {tuple(sorted(set(word)))}
    # If the two private x symbols are merged before L, y^2+x^2 becomes
    # y+x, which vanishes on setting y=x. The true order-two layer is nonzero.
    assert positions((0, 0), 2) == {(0,), (0, 0)}
    print("homogeneous Hasse layers checked", count)


def counts():
    # Base-N log of the respective counts, divided by the degree bound.
    for d in (16, 64, 256, 1024):
        n = d*d
        supports = sum(comb(n, j) for j in range(d+1))
        terms = comb(n+d, d)
        assert comb(n, d) <= supports <= min(terms, 1 << n)
        scale = d*log2(n)
        print(f"D={d}  supports={log2(supports)/scale:.4f}  "
              f"ordinary={log2(terms)/scale:.4f}  cube={n/scale:.4f}")


if __name__ == "__main__":
    replay()
    counts()
