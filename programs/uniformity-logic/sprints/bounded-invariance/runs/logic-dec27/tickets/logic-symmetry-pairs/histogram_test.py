"""Replay one fixed query on 1, 2, 3 points via partial signed coefficients.

No parser or instance input. Compare against pairs_test.py on every entry
of the joint histogram of the two answer bits and the size of R.
"""

from collections import Counter
from functools import lru_cache
from itertools import product
from math import factorial, prod

from pairs_test import direct, unequal, weighted


def balanced(ports):
    return (ports[0] == 2) == (ports[1] == 2)


@lru_cache(None)
def one(a, b, need, left, finish_a, finish_b):
    # a and b are (out, in). Digons are allowed. 2 denotes marked.
    options = []
    for f, r in product(range(3), repeat=2):
        if (f and (a[0] or b[1])) or (r and (a[1] or b[0])):
            continue
        if not 0 <= need - bool(f) - bool(r) <= 2*left:
            continue
        x, y = (f or a[0], r or a[1]), (r or b[0], f or b[1])
        # A vertex with both a marked and an unmarked incident arc of
        # this symbol can never balance. Check balance also at last use.
        if (1 in x and 2 in x) or (1 in y and 2 in y):
            continue
        if (finish_a and not balanced(x)) or (finish_b and not balanced(y)):
            continue
        options.append((x, y, f, r))
    return options


def odd(record):
    return record[0].count(2) % 2


def predecessors(word, j, m):
    # Retain one coefficient for one specified word. The suffix in the
    # target stays sorted, so choose each distinct first record just once.
    for h in range(j, m):
        if h > j and word[h] == word[h-1]:
            continue
        y = word[:j] + (word[h],) + word[j:h] + word[h+1:]
        cost = odd(word[h])*sum(map(odd, word[j:h]))
        yield y, (-1)**cost


@lru_cache(8000)
def diagrams(n, j, m, ports):
    # Vertices use 0-based indices. New pair {j, m}.
    left = n*(n-1)//2 - (m*(m-1)//2 + j + 1)
    a, b = ports[j], ports[m]
    opts = []
    for h in (0, 2, 4):
        need = n - 1 - sum(bool(p[h]) for p in ports)
        opts.append(one(a[h:h+2], b[h:h+2], need, left, m+1 == n, left == 0))
    old = [(v, h) for v, p in enumerate(ports) for h, x in enumerate(p) if x == 2]
    possible = []
    for triple in product(*opts):
        x, y, f, r = zip(*triple)
        out_a, out_b = sum(x, ()), sum(y, ())
        new = []
        for i in range(3):
            if f[i] == 2:
                new.extend([(j, 2*i), (m, 2*i+1)])
            if r[i] == 2:
                new.extend([(m, 2*i), (j, 2*i+1)])
        inv = sum(t > u for h, t in enumerate(new) for u in new[h+1:])
        inv += sum(t > u for t in old for u in new)
        sign = (-1)**(len(new)//2 + inv)
        # Low two bits are the two choices of T. Third symbol is U.
        fw = bool(f[0]) + 2*bool(f[1])
        rv = bool(r[0]) + 2*bool(r[1])
        conflict = (fw if f[2] else 0) | (rv if r[2] else 0)
        possible.append((out_a, out_b, fw, rv, conflict, sign))
    return possible


def signed(n):
    assert n in (1, 2, 3)
    # Key = record word, number of true R facts, mask of overlap with U.
    # At a vertex store the six ports, capped incoming R count and mask
    # of T choices having an outgoing R edge. P can be summed at the end.
    table = Counter({((), 0, 0): 1})
    negative_lookups = 0
    for m in range(n):
        table = Counter({(w + (((0,)*6, diag, 0),), d+diag, c): value
                         for (w, d, c), value in table.items() for diag in (0, 1)})
        for j in range(m):
            fresh = Counter()
            for (word, d, c), value in table.items():
                for y, reorder in predecessors(word, j, m):
                    negative_lookups += reorder < 0
                    a, b = y[j], y[m]
                    for x, z, fw, rv, conflict, sign in diagrams(
                            n, j, m, tuple(r[0] for r in y)):
                        for u, v in product((0, 1), repeat=2):
                            # u = R(j,m), v = R(m,j). Both evaluations share them.
                            aa = (x, min(2, a[1]+v), a[2] | (fw if u else 0))
                            if j and aa < y[j-1]:
                                continue
                            bb = (z, min(2, b[1]+u), b[2] | (rv if v else 0))
                            if j+1 == m and aa > bb:
                                continue
                            key = y[:j] + (aa,) + y[j+1:m] + (bb,), d+u+v, c | conflict
                            fresh[key] += value*reorder*sign
            table = {k: v for k, v in fresh.items() if v}
            print("size, new vertex, previous vertex, entries", n, m, j, len(table))

    result = Counter()
    for (w, d, conflict), value in table.items():
        assert tuple(sorted(w)) == w and all(not odd(r) for r in w)
        copies = factorial(n) // prod(factorial(t) for t in Counter(w).values())
        for p in range(1 << n):
            hits = 0
            for i, (_, incoming, mask) in enumerate(w):
                if (p >> i) & 1 and incoming >= 2:
                    hits |= mask
            hits &= ~conflict
            result[d, bool(hits & 1), bool(hits & 2)] += copies*value
    if n == 3:
        assert negative_lookups > 0
    print("negative predecessor lookups", negative_lookups)
    return result


if __name__ == "__main__":
    for size in (1, 2, 3):
        actual = signed(size)
        expected = direct(size)[0]
        assert actual == expected, (actual-expected, expected-actual)
        print("matched, ordered disagreement, weighted", size,
              unequal(actual), weighted(size, actual))
