"""Finite adverse cases for the interleaved path bound."""
from collections import Counter
from itertools import combinations, product


def word(digits):
    v = 0
    for d in digits:
        v = 2*v + d
    return v


def observe(x, guess=None):
    a, b, c, d, e = x
    # Original order NOT a, NOT b, NOT z, NOT t. The first and last
    # gates are in the decoder. The two groups share NOT b.
    nb = 1 - (b if guess is None else guess[0])
    z = nb & c
    nz = 1 - (z if guess is None else guess[1])
    mark = nz & d
    return (b,), (b, a), (b, nb), (b, z), (b, z, mark)


def compare(x, i, threshold):
    # Freeze the group's NOTs to the complements of the proposal digits.
    n = (1, 2, 2, 2, 3)[i]
    bits = [(threshold >> (n-j-1)) & 1 for j in range(n)]
    proposal = bits[:1] + [bits[1] if i >= 3 else 0]
    ge = 1
    for value, digit in reversed(list(zip(observe(x, proposal)[i], bits))):
        ge = (ge & value) if digit else (ge | value)
    return ge


def entry(x):
    a, b, c, d, e = x
    observed = observe(x)
    digits = tuple(map(word, observed))
    nb = observed[2][-1]
    z = observed[3][-1]
    mark = observed[4][-1]
    t = mark | (1-a)
    out = (a | nb) & ((1-a) | (1-t) | e)
    # e is an ordered positive bit. Use the embedded group words for
    # comparisons, but count just the physical digits (b,z,a,t).
    key = (digits[0] + digits[3])*4 + word((a, t))
    return digits + (e,), key, (a, b, z, t), out


def interleaving():
    inputs = list(product(range(2), repeat=5))
    entries = list(map(entry, inputs))
    assert len({k for _, k, _, _ in entries}) <= 2**4
    tests = links = old_falls = tied_falls = 0
    for x in inputs:
        for i, w in enumerate(observe(x)):
            for threshold in range(1 << len(w)):
                assert compare(x, i, threshold) == (word(w) >= threshold)
                tests += 1
    for (e, k, p, a), (f, l, q, b) in product(entries, repeat=2):
        if all(s <= t for s, t in zip(e, f)):
            assert k <= l and (a <= b or k < l)
            links += 1
            old_falls += p > q and a > b
            tied_falls += e[0] == f[0] and e[3] == f[3] and a > b
    assert old_falls and tied_falls
    print('proposal tests, ordered links, falling outputs with a reversed original word, '
          'falling outputs with tied group words', tests, links, old_falls, tied_falls)


V = tuple(range(5))
PARTS = [((0, 1), (2, 3), (4,)), ((0, 2), (1, 3), (4,))]
PARTS.append(PARTS[0])  # Exact dependence.


def dim(group, stars):
    # Complete graph on five vertices. A star is the set of its on-neighbors.
    patterns = set()
    for rows in product(*(stars[u] for u in group)):
        row = dict(zip(group, rows))
        if all((i in row[j]) == (j in row[i]) for i, j in combinations(group, 2)):
            patterns.add(word(int(j in row[i]) for i in group for j in V if j not in group))
    if not patterns:
        return 0
    anchor = patterns.pop()
    span = {0}
    for p in patterns:
        span |= {z ^ p ^ anchor for z in span}
    return len(span).bit_length()-1


def score(mask):
    stars = [[set()] for _ in V]
    for i in V:
        if mask & (1 << (2*i)):
            stars[i].append({(i+1) % 5})
        if mask & (2 << (2*i)):
            stars[i].append({(i-1) % 5, (i+2) % 5})
    return (sum(map(len, stars)),) + tuple(
        sum(dim(group, stars) for group in groups) for groups in PARTS)


def diff(a, b):
    return tuple(x-y for x, y in zip(a, b))


def increments():
    assert dim((0, 1), [[{1}], [set()]]) == dim((0,), [[]]) == 0
    full = {m: score(m) for m in range(1024)}
    for d in range(4):
        table = {m: s[:d+1] for m, s in full.items()}
        types = set()
        for m in table:
            for i in range(10):
                n = m | (1 << i)
                if n != m:
                    v = diff(table[n], table[m])
                    assert v[0] == 1 and all(0 <= a <= 8 for a in v)
                    types.add(v)
        delta = tuple(map(sum, zip(*types)))
        assert min(delta) > 0
        if d:
            assert any(v[1] == 0 for v in types)
        if d == 3:
            assert all(v[1] == v[3] for v in types)

        def padded(mask, prefixes):
            return tuple(w + sum(v[i]*prefixes[v] for v in types)
                         for i, w in enumerate(table[mask]))

        for start in table:
            changes = Counter()
            m = start
            for bit in (9, 1, 6, 8, 3, 0, 5, 4, 7, 2):
                n = m ^ (1 << bit)
                changes[diff(table[max(m, n)], table[min(m, n)])] += 1 if m < n else -1
                m = n
            assert sum(map(abs, changes.values())) <= 10
            for lag in (1, 2, 11):
                i = 10 + lag
                corrected = {v: i+lag-changes[v] for v in types}
                assert min(corrected.values()) >= 0 and max(corrected.values()) <= 2*i
                a = padded(start, dict.fromkeys(types, i))
                b = padded(m, corrected)
                c = padded(start, dict.fromkeys(types, i+2*lag))
                assert diff(b, a) == diff(c, b) == tuple(lag*x for x in delta)
        print('partitions, types, compensated pairs', d, len(types), 3*len(table))


if __name__ == '__main__':
    interleaving()
    increments()
