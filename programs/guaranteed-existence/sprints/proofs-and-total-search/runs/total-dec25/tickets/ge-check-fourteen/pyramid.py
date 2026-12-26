"""Exact signed source tests by grouping masks at the first hit from
other sources. A last hit gives a necessary and sufficient local test.
Indices of singleton sources start at 0.
"""

from collections import Counter
from itertools import product


def subsets(x):
    yield x
    t = x
    while t:
        t = (t-1) & x
        yield t


def elements(x):
    while x:
        b = x & -x
        yield b
        x -= b


def path(n, turns):
    lo, hi = 0, n-1
    p = [(lo, hi)]
    for side in turns:
        lo += side
        hi -= 1-side
        p.append((lo, hi))
    assert lo == hi
    return p[::-1]


def branches(p):
    # Construct the prefixes, omitting their joining vertices.
    result = {}
    for (a, b), (c, d) in zip(p, p[1:]):
        if a != c:
            assert (a, b) == (c+1, d)
            result[c] = {(c, j) for j in range(c, d)}
        else:
            assert (a, b) == (c, d-1)
            result[d] = {(j, d) for j in range(c+1, d+1)}
    seen = set(p)
    for segment in result.values():
        assert segment and seen.isdisjoint(segment)
        seen.update(segment)
    assert len(result) == len(p)-1
    # Count one vertex for each length added at each step.
    assert len(seen) == len(p)*(len(p)+1)//2
    return result


def audit(n):
    vertex = [(a, a+w) for w in range(n) for a in range(n-w)]
    bit = {v: 1 << j for j, v in enumerate(vertex)}
    paths = []
    for t in product((0, 1), repeat=n-1):
        p = path(n, t)
        branches(p)
        paths.append(tuple(bit[v] for v in p))
    full = (1 << len(vertex))-1
    sources = []
    for mask in range(full+1):
        q = 0
        for p in paths:
            if not mask & sum(p):
                q |= p[0]
        sources.append(q)

    checks = Counter()
    for i in range(n):
        source = 1 << i
        for extra in subsets(full ^ source):
            width = extra.bit_count()+1
            # D contains first hits of the tested set along other paths.
            D = 0
            for p in paths:
                if p[0] != source:
                    D |= next((v for v in p if v & extra), 0)
            for T in subsets(extra):
                U = extra ^ T
                direct = 0
                survivors = 0
                for H in subsets(U):
                    Q = sources[T | H]
                    value = bool(Q) - bool(sources[T | H | source])
                    assert value == (Q == source)
                    direct += (-1)**H.bit_count()*value
                    survivors += value
                checks["masks"] += 1
                if not survivors:
                    continue
                assert D.bit_count() >= n-1
                if survivors > 1 << (width-n):
                    checks["unsigned failure"] += 1
                free = U & D
                total = 0
                for outside in subsets(U ^ free):
                    all_hit = T | outside | D
                    if sources[all_hit] != source:
                        assert all(sources[T | outside | a] != source
                                   for a in subsets(free))
                        continue
                    # Reopen one vertex at a time, then check the entire fiber.
                    forced = sum(v for v in elements(free)
                                 if sources[all_hit ^ v] != source)
                    for a in subsets(free):
                        assert (sources[T | outside | a] == source) == (a & forced == forced)
                    checks["fibers"] += 1
                    if forced == free:
                        total += (-1)**(outside.bit_count()+free.bit_count())
                    else:
                        checks["cancelled"] += 1
                assert total == direct
                assert abs(direct) <= 1 << (width-n)
                if abs(direct) == 1 << (width-n):
                    checks["tight"] += 1
    assert checks["masks"] == n * 3**(len(vertex)-1)
    assert checks["tight"] >= n
    if n >= 3:
        assert checks["unsigned failure"] > 0
    print(n, dict(checks))


if __name__ == "__main__":
    for n in range(2, 5):
        audit(n)
    for n in range(5, 13):
        for t in product((0, 1), repeat=n-1):
            branches(path(n, t))
    print("all paths through n=12 checked")
    n = 32
    tests = set()
    for i in range(n):
        moves = [1]*i + [0]*(n-1-i)
        tests.update([tuple(moves), tuple(moves[::-1]), tuple(moves[::2]+moves[1::2])])
    for turns in tests:
        branches(path(n, turns))
    print("boundary paths", len(tests))
