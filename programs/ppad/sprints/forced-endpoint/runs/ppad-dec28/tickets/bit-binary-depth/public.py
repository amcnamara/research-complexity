"""Check only the conversion in names.md and the finite column collisions."""
from itertools import combinations, product

from check import chains, decode, encode, layout, read, records


def padded(keys, maps, pairs):
    m = len(keys)
    n = sum(b == 'y' for b, _ in keys)
    start = 1 << m.bit_length()
    size = start+n
    extended = []
    for table in maps:
        new = dict(table)
        for i in range(m+1, size+1):
            new[i] = (), (0,)
        for i, (b, row) in enumerate(keys, 1):
            if b in 'y024' and row in pairs:
                assert table[i] == ((), (0,))
                a, z = pairs[row]
                assert start <= a < z <= size
                new[i] = (a, z), (0, 1, 1, 0)
        extended.append(new)
    return tuple(extended)


def fixed_tables(n):
    keys = layout(n)
    m = len(keys)
    j = m.bit_length()
    h = n.bit_length()-1
    start = 1 << j
    size = start+n
    pool = range(start, size+1)
    code_names = [keys.index(('c', 6))+1] + [keys.index(('x', i))+1 for i in range(1, n+1)]
    masks = [{loc: (k >> bit) & 1 for k, loc in enumerate(code_names)}
             for bit in range(h+1)]
    pos = {key: i+1 for i, key in enumerate(keys)}
    base = None
    count = 0
    for chain in chains(n):
        active = {i for i, *_ in chain}
        S, P = records(n, chain)
        pairs = {i: (start+i-1, start+i) for i in range(1, n+1) if i not in active}
        extended = padded(keys, (S, P), pairs)
        raw = encode(size, extended)
        assert decode(size, raw) == extended
        signature = [(len(M[i][0]), M[i][1]) for M in extended for i in range(1, size+1)]
        if base is None:
            base = signature
        assert base == signature
        for i in range(1, n+1):
            y = pos['y', i]
            assert any(read(S[y], v) for v in masks) == (i in active)
            for M in extended:
                assert M[y][0][0] >> j == int(i not in active)
        for M, old in zip(extended, (S, P)):
            for a in M:
                if a > m:
                    assert M[a] == ((), (0,))
                elif M[a] != old[a]:
                    assert old[a] == ((), (0,)) and set(M[a][0]) <= set(pool)
                    assert read(M[a], {k: 0 for k in pool}) == 0
        count += 1
    print("n, old width, new width, bits, chains", n, m, size, len(raw), count)


def delayed_pairs(n):
    h = n.bit_length()-1
    positions = range(n+1)
    count = 0
    for masks in product(range(1 << (n+1)), repeat=h):
        a, b = next((a, b) for a, b in combinations(positions, 2)
                    if all(((v >> a) ^ (v >> b)) & 1 == 0 for v in masks))
        assert all(((v >> a) ^ (v >> b)) & 1 == 0 for v in masks)
        assert ((1 << a) >> a) ^ ((1 << a) >> b) == 1
        count += 1
    print("n, old tests per classified row, pool mask lists", n, h+1, count)


if __name__ == '__main__':
    fixed_tables(4)
    delayed_pairs(4)
    delayed_pairs(5)
