"""Exact finite checks of the conditional moment with ordered names.

Words index their low bit first. A row is a bit mask of the Boolean
function, with multiplicity computed from all distinct padded prints.
"""
from collections import Counter
from functools import lru_cache
from itertools import product, permutations
from math import perm, prod


@lru_cache(None)
def rows(m):
    weights = Counter()
    for arity in range(4):
        for names in permutations(range(m), arity):
            locations = [sum(((word >> name) & 1) << (arity - j - 1)
                             for j, name in enumerate(names))
                         for word in range(1 << m)]
            for table in range(1 << (1 << arity)):
                f = sum(((table >> a) & 1) << word for word, a in enumerate(locations))
                weights[f] += 1
    assert sum(weights.values()) == sum(perm(m, j)*(1 << (1 << j)) for j in range(4))
    return weights


def bit(f, u):
    return (f >> u) & 1


def plant(m, p, q, dropped):
    # Rows are S first, P second. Dropping equations from the planting
    # is independent of omitting them from the candidate edge count.
    out = []
    for j in range(2*m):
        i = j % m
        if i in dropped:
            out.append(rows(m))
            continue
        tests = [(0, bit(p, i)), (p, bit(q, i))] if j < m else [
            (0, 0), (p, 0), (q, bit(p, i))]
        out.append({f: n for f, n in rows(m).items()
                    if all(bit(f, u) == y for u, y in tests)})
    return out


def by_histogram(m, p, q, dropped, omitted, t):
    laws = plant(m, p, q, dropped)
    indices = [j for j in range(2*m) if j not in omitted]
    words = list(product(range(1 << m), repeat=t))
    target = {u: tuple(tuple(bit(w, i) for w in u) for i in range(m)) for u in words}

    @lru_cache(None)
    def column(j, u):
        counts = Counter()
        for f, n in laws[j].items():
            counts[tuple(bit(f, w) for w in u)] += n
        assert sum(counts.values()) == sum(laws[j].values())
        return counts

    denom = prod(sum(laws[j].values()) for j in indices)
    assert denom > 0
    types = {}
    total = Counter()
    for u, v in product(words, repeat=2):
        symbol = tuple(sorted((i in dropped, bit(p, i), bit(q, i),
                               target[u][i], target[v][i]) for i in range(m)))
        distributions = tuple(column(j, u if j < m else v) for j in indices)
        if symbol in types:
            assert types[symbol] == distributions
        else:
            types[symbol] = distributions
        needed = target[v] + target[u]
        total[symbol] += prod(law[needed[j]] for j, law in zip(indices, distributions))
    assert all(n <= denom * (1 << (t*len(omitted))) for n in total.values())
    return sum(total.values()), denom, len(types)


def direct(m, p, q, dropped, omitted, t):
    # Independently enumerate whole functions, then take the t-th power.
    laws = plant(m, p, q, dropped)
    indices = [j for j in range(2*m) if j not in omitted]
    den = prod(sum(laws[j].values()) for j in indices)
    pairs = list(product(range(1 << m), repeat=2))
    masks = {(j, f): sum(1 << k for k, (u, v) in enumerate(pairs)
                          if (bit(f, u) == bit(v, j) if j < m
                              else bit(f, v) == bit(u, j-m)))
             for j in indices for f in laws[j]}
    value = 0
    for maps in product(*(laws[j] for j in indices)):
        mask, multiplicity = (1 << len(pairs))-1, 1
        for j, f in zip(indices, maps):
            mask &= masks[j, f]
            multiplicity *= laws[j][f]
        value += multiplicity * mask.bit_count()**t
    return value, den


if __name__ == '__main__':
    checked = 0
    for dropped in [(), (0,), (1,), (0, 1)]:
        for flag in range(16):
            omitted = tuple(j for j in range(4) if bit(flag, j))
            for t in (1, 2, 3):
                args = (2, 1, 2, dropped, omitted, t)
                assert by_histogram(*args)[:2] == direct(*args)
                checked += 1
    print('Two coordinates, direct moments:', checked)
    # Positions 2 and 3 have the same tags and can be permuted. Retain
    # the check on row 3 even in the case where row 2 is omitted.
    for omitted in [(), (0, 2, 6)]:
        num, den, types = by_histogram(4, 1, 2, (0,), omitted, 2)
        print('Four coordinates, second moment, omitted', omitted,
              'types', types, 'lists', 16**4, 'moment', round(num / den, 6))
        assert types == 16*16*(16*17//2)
    # Repeated inputs are perfectly correlated, even on an unbiased row.
    counts = Counter()
    for f, n in rows(2).items():
        counts[bit(f, 0), bit(f, 0)] += n
    assert counts == {(0, 0): 21, (1, 1): 21}
    print('Repeated input, joint counts:', dict(counts))
