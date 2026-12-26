"""One failed product in a positive proof DAG. Run python3 -B joins.py."""

from collections import Counter
from itertools import combinations
from math import comb
from random import Random

from compiler import Positive, compile_proofs
from cases import packed


def half_table(out, op, items):
    """Compute all operations on subsets of one half. A singleton is free."""
    tab = {0: int(op == '&')}
    for index, (_, value) in enumerate(items):
        for mask in range(1 << index):
            key = mask | (1 << index)
            tab[key] = out.add(op, tab[mask], value) if mask else value
    return tab


def lookup(out, op, bits):
    items = list(bits.items())
    h = len(items) // 2
    a, b = half_table(out, op, items[:h]), half_table(out, op, items[h:])

    def read(selected):
        mask = sum(1 << i for i, (key, _) in enumerate(items) if selected(key))
        return out.add(op, a[mask % (1 << h)], b[mask >> h])

    return read


def resolve(out, d, left, right):
    """One prime parent column. Mark every contained left row and query the right."""
    meet = lookup(out, '&', left.bits)
    join = lookup(out, '|', right.bits)
    terms = []
    for p in left.r:
        mark = meet(lambda i: p in left.cols[i])
        full = right.cols[d | p]
        reply = join(lambda j: right.cols[j] <= full)
        terms.append(out.add('&', mark, reply))
    return out.fold('|', terms)


def layer(w):
    return [sum(1 << i for i in s) for s in combinations(range(w), w//2)]


def make_permutations(w, t, shuffled):
    X = layer(w)
    eligible = [s for s in X if not s & 1]
    size = len(eligible) // t
    assert size
    groups = [eligible[i*size:(i+1)*size] for i in range(t)]
    rng = Random(581)
    maps = []
    for j in range(t):
        pi = {s: s for s in X}
        for i, src in enumerate(groups):
            dst = groups[(i+j) % t][:]
            if shuffled:
                rng.shuffle(dst)
            pi.update(zip(src, dst))
        assert set(pi.values()) == set(X)
        maps.append(pi)
    return maps


def producer(w, t):
    s = Positive(4*w+t)
    parts = {}

    def side(offset):
        prev = {0: 1}
        for i in range(w):
            x = 2 + offset + i
            parts[x] = offset
            curr = {0: 1}
            for j in range(1, min(w//2, i+1)+1):
                take = x if j == 1 else s.add('&', prev[j-1], x)
                parts[take] = offset
                curr[j] = s.add('|', prev[j], take) if j in prev else take
                parts[curr[j]] = offset
            prev = curr
        return prev[w//2]

    L, R = side(0), side(w)
    product = s.add('&', L, R)
    main = s.fold('|', (s.add('&', product, 2+4*w+j) for j in range(t)))
    tags = [s.fold('|', (s.add('&', v, 2+off+i) for i in range(w)))
            for v, off in [(L, 2*w), (R, 3*w)]]
    root = s.fold('|', [main] + tags)
    return s, L, R, product, root, parts


def parts_of(word, w):
    mask = (1 << w) - 1
    return tuple((word >> (w*i)) & mask for i in range(4)) + (word >> (4*w),)


def keep_on_support(word, w, maps):
    x, y, p, q, z = parts_of(word, w)
    assert (z | (p << len(maps)) | (q << (w+len(maps)))).bit_count() == 1
    if z:
        return x != maps[z.bit_length()-1][y]
    return bool((p & x) or (q & y))


def check_matrices(w, first, second, partition):
    """Relabel the opposite word in contexts. Above the join compare row multisets."""
    tables, maps = first
    other, alt = second
    inv = [{a: b for b, a in pi.items()} for pi in maps]
    undo = [{a: b for b, a in pi.items()} for pi in alt]
    for v, tab in tables.items():
        target = other[v]
        if v in partition:
            orig = partition[v]

            def change(c):
                x, y, _, _, tag = parts_of(c, w)
                if tag == 0:
                    return c
                j = tag.bit_length()-1
                if orig == 0:
                    return c ^ ((y ^ undo[j][maps[j][y]]) << w)
                return c ^ x ^ alt[j][inv[j][x]]

            assert Counter((change(c), col) for c, col in tab.cols.items()) == \
                Counter(target.cols.items())
        elif v < 2 + 4*w + len(maps):
            assert Counter(tab.cols.values()) == Counter(target.cols.values())
        else:
            assert Counter(tab.rows.values()) == Counter(target.rows.values())
            assert set(tab.cols) == set(target.cols)


def at_least(x, j, ones):
    prev = [ones] + [0] * j
    for val in x:
        for i in range(j, 0, -1):
            prev[i] |= prev[i-1] & val
    return prev[j]


def check_output(w, maps, out, answer, table):
    """Compare with the full high cofactor, actual guard, and direct upward closure."""
    t, k = len(maps), w//2
    n = 4*w+t
    subset = None
    if n > 18:
        rng = Random(2026)
        subset = sorted(table.rows)
        subset += [rng.getrandbits(n) for _ in range(2048)]
    bits, ones = packed(n, subset)
    X, Y, P, Q = (bits[i*w:(i+1)*w] for i in range(4))
    tags = bits[4*w:]

    def literal_products(x):
        prod = {}
        for S in layer(w):
            prod[S] = ones
            for i, b in enumerate(x):
                if S & (1 << i):
                    prod[S] &= b
        return prod

    def any_of(values):
        acc = 0
        for a in values:
            acc |= a
        return acc

    XS, YS = literal_products(X), literal_products(Y)
    L, R = any_of(XS.values()), any_of(YS.values())
    D0 = L & R & any_of(tags)
    D1, D2 = L & any_of(P), R & any_of(Q)
    D = D0 | D1 | D2
    A = ((D0 & at_least(bits, 2*k+2, ones)) |
         ((D1 | D2) & at_least(bits, k+2, ones)))
    G = any_of(tags[j] & XS[pi[S]] & YS[S]
               for j, pi in enumerate(maps) for S in YS)
    for i in range(w):
        for word, z in ((X, P), (Y, Q)):
            G |= z[i] & at_least(word[:i] + word[i+1:], k, ones)
    J = out.evaluate(bits, ones)[answer]
    expected = 0
    for p in table.rows:
        if not keep_on_support(p, w, maps):
            continue
        term = ones
        while p:
            term &= bits[(p & -p).bit_length()-1]
            p &= p-1
        expected |= term
    assert J == expected
    assert (A | (D & (G ^ ones))) == (A | J)
    return ones.bit_length()


def run(w, t, mode):
    s, L, R, join, root, partition = producer(w, t)
    X = layer(w)
    maps = ([{x: x ^ ((1 << w)-1) for x in X}] if mode == 'complement'
            else make_permutations(w, t, mode == 'shuffle'))
    missed = []

    def repair(out, v, d, l, r, gap):
        assert v == join
        if w >= 6:
            assert gap == len(X)*(len(X)-1)
        missed.append(d)
        start = len(out.gates)
        ans = resolve(out, d, l, r)
        assert len(out.gates)-start <= 4*len(X) + 4*(1 << (w//2))
        return ans

    out, ans, table, width = compile_proofs(
        s, root, lambda p: keep_on_support(p, w, maps), set(s.gates), repair)
    assert width == w and len(table[join].c) == t
    assert len(table[L].r) == len(table[R].r) == comb(w, w//2)
    if mode == 'complement':
        assert not missed
    elif w >= 6:
        assert len(missed) == t
    count = check_output(w, maps, out, ans, table[root])
    print('w', w, 't', t, mode, 'misses', len(missed), 'J', len(out.gates),
          'tested', count)
    return (table, maps), partition


if __name__ == '__main__':
    for w, t in [(4, 1), (6, 1), (6, 3), (6, 6), (8, 1), (8, 4)]:
        first, part = run(w, t, 'shift')
        second, _ = run(w, t, 'shuffle')
        check_matrices(w, first, second, part)
        if t == 1:
            control, _ = run(w, t, 'complement')
            check_matrices(w, first, control, part)
    print('all paired local matrices match')
