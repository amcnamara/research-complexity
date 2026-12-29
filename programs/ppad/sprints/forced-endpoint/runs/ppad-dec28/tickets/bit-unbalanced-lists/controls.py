"""Finite label, detached-component, address and subcube checks on fixed fixtures."""

from collections import Counter
from itertools import combinations, product
from math import comb

def words(n):
    return product((0, 1), repeat=n)


def dist(x, y):
    assert len(x) == len(y)
    return sum(a ^ b for a, b in zip(x, y))


def components(s, m, blue):
    # Each flag and its triple occupy a separate block. Red uses flag 0
    # as the colour. For blue the first position is independently zero.
    base = int(blue)
    assert base + 4*s <= m and (blue or s == 1)
    flags = [base+4*i for i in range(s)]
    triples = [list(range(a+1, a+4)) for a in flags]
    zero = (0,)*m
    f_reads = [a for a in flags for _ in range(3)]
    g_reads = [z[0] for z in triples]
    assert (len(f_reads), len(g_reads)) == (3*s, s)
    assert max(Counter(f_reads + g_reads).values()) == 3

    def tail(u):
        x = list(zero)
        for a, v in zip(flags, u):
            x[a] = v
        return tuple(x)

    def forward(x):
        y = list(zero)
        for a, triple in zip(flags, triples):
            y[a] = 1
            for j in triple:
                y[j] = x[a]
        return tuple(y)

    def backward(y):
        return tail([y[triple[0]] for triple in triples])

    # For all inputs, the backward image is among these tails.
    # Hence this small enumeration also excludes padding impostors.
    edges = {(tail(u), forward(tail(u))) for u in words(s)}
    assert all(backward(y) == x for x, y in edges)
    assert backward(zero) == backward(forward(zero)) == zero
    starts = {x for x, _ in edges}
    ends = {y for _, y in edges}
    middle = forward(zero)
    answer = forward(middle)
    assert starts & ends == {middle} and answer == tuple(
        int(base <= i < base+4*s) for i in range(m))
    assert dist(middle, answer) == 3*s
    sources, sinks = starts - ends - {zero}, ends - starts
    assert len(sources) == 2**s-2 and len(sinks) == 2**s-1
    assert all(y[0] == answer[0] for y in sources | sinks)
    ds = sorted(dist(y, answer) for y in sources)
    dt = sorted(dist(y, answer) for y in sinks)
    return ds, dt


def distance_controls():
    for m, blue in ((4, False), (5, True), (100, False), (100, True)):
        assert components(1, m, blue) == ([], [0])
    for m in (9, 299, 699, 700):
        ds, dt = components(2, m, True)
        assert ds == [7, 7] and dt == [0, 3, 3]
        print(m, 'bits', m//100, 'errors allowed',
              sum(d > m//100 for d in ds), 'bad sources',
              sum(d > m//100 for d in dt), 'bad sinks')
    for s in range(3, 8):
        ds, dt = components(s, 4*s+1, True)
        assert max(ds) == 4*s-1 and max(dt) == 3*s-3


def bank():
    n = 8
    tests = 0
    for address in range(n):
        names = [n+(j ^ address) for j in range(n)]
        selected = 2*n+address
        assert sorted(names) == list(range(n, 2*n))
        assert max(Counter(names+[selected]).values()) == 1
        for data in words(n):
            output = [data[j] * int(i == n) for j, i in enumerate(names)]
            assert output[selected-2*n] == data[address]
            tests += 1
    print('isolated lookup tests', tests)


def partially_fixed():
    # Two four-bit query positions. Up to two bits are pinned.
    full = (1 << 256)-1
    cols = [sum(1 << w for w in range(256) if (w >> i) & 1) for i in range(8)]
    fs = [0, full] + cols + [full ^ v for v in cols]
    parity = [cols[j] ^ cols[j+1] ^ cols[j+2] ^ cols[j+3] for j in (0, 4)]
    tests = 0
    for l in range(3):
        for indices in combinations(range(8), l):
            good = [a for a in range(2) if sum(i//4 == a for i in indices) <= 1]
            for values in words(l):
                permitted = full
                for i, v in zip(indices, values):
                    permitted &= cols[i] if v else full ^ cols[i]
                for f in product(fs, repeat=2):
                    cells = permitted
                    for a in good:
                        cells &= parity[a] ^ f[a]
                    assert cells.bit_count() == 2**(8-l-len(good))
                    for i in range(8):
                        if i not in indices:
                            assert 2*(cells & cols[i]).bit_count() == cells.bit_count()
                    tests += 1
    print('partially fixed literal systems', tests)


def nonlinear():
    # Two five-bit queries. Every pair of bits must still be fair.
    cols = [sum(1 << w for w in range(1024) if (w >> i) & 1) for i in range(10)]
    par = [cols[j] ^ cols[j+1] ^ cols[j+2] ^ cols[j+3] ^ cols[j+4] for j in (0, 5)]
    pairs = [a & b for a, b in combinations(cols, 2)]
    fs = pairs + [a ^ b for a, b in combinations(cols, 2)]
    tests = 0
    for f, g in product(fs, repeat=2):
        cells = (par[0] ^ f) & (par[1] ^ g)
        assert cells.bit_count() == 256
        assert all((cells & c).bit_count() == 128 for c in cols)
        assert all((cells & v).bit_count() == 64 for v in pairs)
        tests += 1
    print('two-input zero decoders', tests)


def adaptive():
    # Each field requires a header value and a nonnull two-bit string.
    # The tests share header and address variables, in a cyclic order.
    n = 6
    fields = [(j, bit, invert) for j in range(n) for bit, invert in words(2)]

    def active(a, row):
        j, h, sign = row
        return a[j] == h and ((a[(j+1) % n] ^ sign) or a[(j+2) % n])

    def choose(row, pins):
        j, h, sign = row
        for i, bit in (((j+1) % n, 1 ^ sign), ((j+2) % n, 1)):
            need = {j: h, i: bit}
            if all(pins.get(p, b) == b for p, b in need.items()):
                return {p: b for p, b in need.items() if p not in pins}
        return None

    leaves = Counter()

    def expose(pins, tried, wins):
        if len(tried) == n:
            free = [j for j in range(n) if j not in pins]
            for bits in words(len(free)):
                sample = pins | dict(zip(free, bits))
                assert wins <= sum(active(sample, row) for row in tried)
            leaves[n-wins] += 1
            return
        options = [(f, choose(f, pins)) for f in fields if f not in tried]
        row, need = next((f, t) for f, t in options if t is not None)
        for coins in words(2):
            fresh = dict(zip(need, coins))
            match = fresh == need and not any(coins[len(need):])
            expose(pins | fresh, tried | {row}, wins+match)
    expose({}, set(), 0)
    assert leaves == Counter({j: comb(n, j)*3**j for j in range(n+1)})
    assert sum((2**j)*c for j, c in leaves.items()) == 7**n
    print('adaptive certificate histories', sum(leaves.values()))


if __name__ == '__main__':
    distance_controls()
    bank()
    partially_fixed()
    nonlinear()
    adaptive()
