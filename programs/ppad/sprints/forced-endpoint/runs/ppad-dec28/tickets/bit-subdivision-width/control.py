"""Two varying address digits, possibly in different maps, columns and levels.
Use truth vectors (integers) to exhaust all ten non-reset coordinates at once.
The first bit q is the least significant coordinate here."""
from itertools import product

q, t, b, flag = range(4)


def helpers(r, taken, position):
    mask = 1 << position
    for a in range(r, 2*r):
        if not a & mask and {a, a+mask}.isdisjoint(taken):
            taken.update((a, a+mask))
            return a, a+mask
    raise AssertionError('no helper pair')


def record(K, args=(), func=lambda: 0):
    named = list(args)
    for i in range(K):
        if len(named) < K and i not in named:
            named.append(i)
    named.sort()
    assert len(named) == len(set(named)) == K
    table = tuple(func(*(u >> named.index(i) & 1 for i in args))
                  for u in range(1 << K))
    return tuple(named), table


def print_old(K, r, controls, bits):
    m = 2*K*r
    rows = [[record(K)]*m for _ in (0, 1)]
    S, P = rows
    eq = lambda i: record(K, (i,), lambda x: x)
    S[q] = record(K, (t, q), lambda u, v: u & (1-v))
    P[q] = record(K, (t, b), lambda u, v: u & v)
    S[t], P[t] = eq(t), record(K, (t, flag), lambda u, v: u & v)
    S[b] = record(K, (t, q), lambda u, v: (1-u) | v)
    i, j = (a[0] for a in controls)
    S[flag] = record(K, (i, j), lambda x, y: x ^ y)
    P[flag] = eq(flag)
    for (y, d, c, k, pair), value in zip(controls, bits):
        low, high = pair
        assert (low ^ high) == 1 << k == high-low
        S[high] = eq(t)
        P[low], P[high] = eq(low), eq(high)
        cols = (*range(c), pair[value], *range(2*r, 2*r+K-1-c))
        rows[d][y] = (cols, tuple(u >> c & 1 for u in range(1 << K)))
        rows[1-d][y] = eq(y)
    return rows


def bitprint(m, rows):
    ell = (m-1).bit_length()
    out = {}
    for d, records in enumerate(rows):
        for i, (names, tab) in enumerate(records):
            assert list(names) == sorted(set(names)) and names[-1] < m
            for j, name in enumerate(names):
                for k in range(ell):
                    out[d, i, j, k] = name >> k & 1
            for k, a in enumerate(tab):
                out[d, i, len(names), k] = a
    return out


def apply(row, words, ones):
    names, table = row
    out = 0
    for u, v in enumerate(table):
        if v:
            mask = ones
            for j, name in enumerate(names):
                mask &= words[name] if u >> j & 1 else ones ^ words[name]
            out |= mask
    return out


def edges(rows, active):
    S, P = rows
    m = len(S)
    assert len(active) == 10
    for i in set(range(m))-active:
        assert not any(S[i][1]) and not any(P[i][1])
    assert not any(row[1][0] for row in P)
    count = 1 << len(active)
    ones = (1 << count)-1
    src = [0]*m
    for j, i in enumerate(sorted(active)):
        src[i] = ones // ((1 << (1 << j))+1) << (1 << j)
    dst = [apply(row, src, ones) for row in S]
    ret = [apply(row, dst, ones) for row in P]
    ok = ones
    for x, y in zip(src, ret):
        ok &= ones ^ (x ^ y)
    def word(cols, a):
        return sum((cols[i] >> a & 1) << i for i in active)
    return {(word(src, a), word(dst, a)) for a in range(count) if ok >> a & 1}


def desired(controls, bits):
    result = {(0, 1 << b)}
    if bits[0] != bits[1]:
        z = (1 << t) | (1 << flag)
        for (y, d, c, k, pair), bit in zip(controls, bits):
            z |= (1 << pair[1]) | (bit << y)
        result.update(((z, z | (1 << q)), (z | (1 << q), z | (1 << b))))
    return result


def run():
    for K, k, i, j in [(2, 3, 4, 9), (3, 3, 11, 5), (4, 4, 18, 26)]:
        r = 1 << k
        choices = list(product((0, 1), range(K), range(k)))
        checked = changes = 0
        for a, c in product(choices, repeat=2):
            used = {q, t, b, flag, i, j}
            controls = ((i, *a, helpers(r, used, a[-1])),
                        (j, *c, helpers(r, used, c[-1])))
            for bits in product((0, 1), repeat=2):
                rows = print_old(K, r, controls, bits)
                new = bitprint(2*K*r, rows)
                if bits == (0, 0):
                    base = new
                delta = {name for name in new if base[name] != new[name]}
                assert delta == {(d, y, col, bit)
                                 for v, (y, d, col, bit, _) in zip(bits, controls) if v}
                changes += len(delta)
                assert edges(rows, used) == desired(controls, bits)
                checked += 1
        print('locality', K, 'prints', checked, 'flips', changes, 'tails', checked*1024)


if __name__ == '__main__':
    run()
