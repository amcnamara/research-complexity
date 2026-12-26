"""Check the altered transition, integer prices and the finite coding bounds.
Graphs here are prescribed test families, with the witnesses given explicitly.
"""
from itertools import product
from collections import Counter
from math import comb
from lanes import parts


def altered(m):
    # Encoding as in lanes.py. 0 on the left and 1 on the right are the roots.
    # In the notation here label offsets are u=0,w=1,v=2.
    def pos(i, b, offset):
        return 1+6*i+3*b+offset

    def arc(i, j):
        return (2*i, 2*j+1)

    n = 6*m+1
    pins = {arc(x, x) for x in range(1, n)}
    toll = {}
    for i in range(m):
        for b in range(2):
            u, w, v = (pos(i, b, d) for d in range(3))
            toll[arc(u, w)] = toll[arc(w, v)] = i
            if i == 0:
                pins.add(arc(0, u))
            if i == m-1:
                pins.add(arc(v, 0))
            else:
                for c in range(2):
                    bypass = int((i, b, c) == (0, 0, 0))
                    pins.add(arc(v, pos(i+1, c, bypass)))
    assert max(Counter(x for e in pins | set(toll) for x in e).values()) <= 3

    # Use the three period-two words with initial pair 01, 10 or 11.
    tests = set()
    good = 0
    for word in product(range(2), repeat=m):
        skip = word[:2] == (0, 0)
        seq = [0] + [pos(i, b, j) for i, b in enumerate(word) for j in range(3)
                     if not (skip and i == 1 and j == 0)]
        M = {arc(x, y) for x, y in zip(seq, seq[1:]+[0])}
        M.update(arc(x, x) for x in range(1, n) if x not in seq)
        assert len(M) == n and len({x for e in M for x in e}) == 2*n
        assert M <= pins | set(toll)
        q = Counter(toll[e] for e in M if e in toll)
        assert all(q[i] == 2-(skip and i == 1) for i in range(m))
        good += not skip
        if not skip and all(word[i] == word[i-2] for i in range(2, m)):
            tests |= M & pins

    blocks = list(parts(tests))
    seen = {x for part in blocks for x in part}
    blocks += [{v} for v in range(2*n) if v not in seen]
    rows = {}
    for block in blocks:
        key = min(block)
        for v in block:
            rows[v] = key

    def incidence(i, b):
        table = Counter()
        for x, y in toll:
            if x//2 in (pos(i, b, 0), pos(i, b, 1)):
                table[rows[x]] += 1
                table[rows[y]] -= 1
        return {j: a for j, a in table.items() if a}

    X = [incidence(i, 0) for i in range(m)]
    Y = [incidence(i, 1) for i in range(m)]
    assert X == Y
    keys = sorted(set().union(*(set(c) for c in X)))
    assert len(keys) == m+1
    # The left end of each chosen first marked edge is in its own
    # common component, after possibly switching at the incoming pin.
    assert len({rows[2*pos(i, 0, 0)] for i in range(m)}) == m
    assert all(rows[2*pos(i, 0, 0)] == rows[2*pos(i, 1, 0)] for i in range(m))

    codes = set()
    for price in product(range(2), repeat=m):
        z = 0
        val = [0]*(2*n)
        for i, c in enumerate(price):
            # At the second group only the final step is guaranteed.
            h = z if i == 1 else z-c
            for b in range(2):
                j = 2*pos(i, b, 0)
                val[j:j+6] = [z, z, h, h, h-c, h-c]
            z = h-c
        val[1] = z
        assert -z == 2*sum(price)-price[1]
        assert all(val[x] == val[y] for x, y in pins)
        assert all(val[x]-val[y] <= price[i] for (x, y), i in toll.items())
        if price[1] == 0:
            code = {v: val[v] % 3 for v in keys}
            assert all(sum(code[j]*a for j, a in row.items()) % 3 == 2*price[i]
                       for i, row in enumerate(X))
            codes.add(tuple(code.values()))
    assert good == 3*2**(m-2) and len(codes) == 2**(m-1)
    return good, len(codes), len(keys)


def cut_check():
    # Arbitrary ternary values on a tree rooted at 0. Suppress degree-two
    # internal vertices 1 and 5. Terminal differences add along each path.
    segments = [(0, 1, 2), (2, 3), (2, 4), (0, 5, 6)]
    trials = 0
    for val in product(range(3), repeat=7):
        jumps = [(val[p[-1]]-val[p[0]]) % 3 for p in segments]
        lost = sum(val[x] != val[y] for p in segments for x, y in zip(p, p[1:]))
        assert sum(bool(a) for a in jumps) <= lost
        result = {0: val[0]}
        for p, jump in zip(segments, jumps):
            result[p[-1]] = (result[p[0]]+jump) % 3
        assert all(val[x] == y for x, y in result.items())
        trials += 1
    return trials


if __name__ == "__main__":
    print("altered graph, good words, codes, active rows", altered(16))
    print("tree colourings", cut_check())
    for m in list(range(1, 301)) + [512, 1024, 2048, 4096]:
        q = (515*m)//65536
        patterns = sum(comb(17*m, j)*2**j for j in range(q+1))
        assert (3**(m//2)*patterns)**16 < 2**(15*m)
    print("304 integer comparisons")
