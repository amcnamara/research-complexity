"""Finite direct checks for the certificate-support rank test."""

from itertools import combinations, product


def loss(mask, word):
    h = len(mask & word)
    return (h-1)*(h-2)//2


def grid():
    # Three choices at each index, eight labels per mask, 24 labels.
    rows, items, probes = range(3), range(3, 6), range(6, 9)
    pin, spare, first, second, background = 9, 10, 11, 12, 13
    pad = list(range(14, 24))

    def mask(s):
        return s | set(pad[:8-len(s)])

    item_sets = [set(s) for k in range(4) for s in combinations(items, k)]
    tests = changes = 0
    samples = [mask(set(t)) for k in range(5) for t in combinations(range(14), k)]
    for idx, data in enumerate(product(range(2), repeat=9)):
        masks = [mask({j, k, background} | {i for i in probes if data[3*(i-6)+j]})
                 for j in rows for k in items]
        masks += [mask({pin}), mask({pin, background})]
        for i in probes:
            on = {j for j in rows if data[3*(i-6)+j]}
            for z, y, sign in product([0, 1], item_sets, [first, second]):
                word = {pin, spare, sign} | y | set(rows).difference(on)
                word |= {i} if z else on
                assert all(loss(a, word) == 0 for a in masks)
                tests += len(masks)
            if idx < 8:
                # The subtraction must hold as a quadratic on the whole layer.
                base = {pin, spare, first} | set(rows).difference(on)
                b0, b1 = base | on, base | {i}
                for k in items:
                    for a in samples:
                        delta = (loss(a, b1 | {k}) - loss(a, b1)
                                 - loss(a, b0 | {k}) + loss(a, b0))
                        assert delta == ((i in a) - len(on & a)) * int(k in a)
                        changes += 1
    print("tight losses, layer differences", tests, changes)


def full(m):
    a, b, c, d, e, f, g, h, i = m
    return a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g) != 0


def small(m):
    return all(m[3*i+j] * m[3*k+l] == m[3*i+l] * m[3*k+j]
               for i, k in combinations(range(3), 2) for j, l in combinations(range(3), 2))


def toggles():
    matrices = list(product(range(2), repeat=9))
    choices = [m for m in matrices if full(m)]
    paired = 0
    for b in choices:
        for y in matrices:
            other = tuple(a-t for a, t in zip(y, b))
            assert not (small(y) and small(other))
            paired += 1
    # One row independently chooses the tested coefficient or neither.
    # For the zero baseline exactly one value can pass in each row.
    saturate = 0
    zero = (0,)*9
    for b in choices:
        valid = sum(all(small(b if bit else zero) for bit in bits)
                    for bits in product(range(2), repeat=4))
        assert valid == 1
        saturate += valid
    print("full changes, paired tests, four-row equalities", len(choices), paired, saturate)


if __name__ == "__main__":
    grid()
    toggles()
