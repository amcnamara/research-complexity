"""Finite incidence tests for cyclic.md. The two banks use indices [0,m), [m,2m)."""
from collections import defaultdict
from itertools import combinations, permutations
from math import comb


def group(u, c, m):
    return u if u < m else (u-m-c) % m


def edges(f):
    return combinations(f, 2)


def signature(f, c, m):
    return {tuple(sorted((group(x, c, m), group(y, c, m)))):
            1 if (x < m) == (y < m) else -1 for x, y in edges(f)}


def shifts(f, m):
    return frozenset((j-i) % m for i, j in edges(f) if i < m <= j)


def band(i):
    return (i & -i).bit_length()-1


def control(m):
    cases = 0
    triples = list(combinations(range(2*m), 3))
    incidence = {f: shifts(f, m) for f in triples}
    for f, pair in incidence.items():
        if not pair:
            continue
        s, t = pair
        w = band(abs(s-t))
        same, = (abs(y-x) for x, y in edges(f) if (x < m) == (y < m))
        assert w == band(same)
        for v in range(m.bit_length()-1):
            h = 1 << (v+1)
            reaches = {(offset + (1 << v)) % h for offset in pair}
            assert (v == w) == any(i % h in reaches for i in pair)
        cases += 1

    for c in range(m):
        groups = defaultdict(list)
        movement = set()
        for f, pair in incidence.items():
            ids = tuple(group(x, c, m) for x in f)
            assert (c in pair) == (len(set(ids)) == 2)
            if c in pair:
                for k in {0, m-1}:
                    assert sum((1 if (i < m) == (j < m) else -1)
                               for i, j in edges(f)
                               if group(i, c, m) != group(j, c, m)
                               and k in (group(i, c, m), group(j, c, m))) == 0
                continue
            pattern = tuple(sorted(signature(f, c, m).items()))
            assert len(pattern) == 3
            groups[pattern].append(f)
            movement.add(f)
        assert len(groups) == 4*comb(m, 3)
        for pattern, fs in groups.items():
            assert len(fs) == 2
            assert len(incidence[fs[0]]) == len(incidence[fs[1]]) in (0, 2)
            assert sum(abs(x) for _, x in pattern) == 3
        for d in range(m):
            if d == c:
                continue
            witness = []
            for i in range(m):
                j = (i+d-c) % m
                for k in range(m):
                    if k in (i, j):
                        continue
                    f = tuple(sorted((i, m+(i+d) % m, k)))
                    assert f in movement and d in incidence[f]
                    witness.append(tuple(sorted(signature(f, c, m).items())))
            assert len(set(witness)) == m*(m-2)
    return cases


def other_matches(m):
    tests = 0
    for p in permutations(range(m)):
        c = p[0]
        idx = next((i for i in range(m) if p[i] != (i+c) % m), None)
        if idx is None:
            continue
        # All thirds at the shared pair single out the intended shift.
        common = set(range(m))
        for k in range(2*m):
            if k not in (0, m+c):
                common.intersection_update(shifts(tuple(sorted((0,m+c,k))), m))
        assert common == {c}
        j = (p[idx]-c) % m
        k = next(t for t in range(m) if t not in (idx, j))
        f = tuple(sorted((idx, k, m+p[idx])))
        assert len(signature(f, c, m)) == 3
        assert c not in shifts(f, m)
        tests += 1
    assert tests > 0
    return tests


if __name__ == "__main__":
    print("ambiguous triples", [control(m) for m in (4, 8, 16, 32)])
    print("noncyclic matchings", [other_matches(m) for m in (4, 8)])
