"""Enumerate local clauses, distance controls, and an actual pivotal collision."""

from itertools import combinations, product


def all_sets(m, p):
    return map(frozenset, combinations(range(m), p))


def label(x, m, d):
    return tuple(sum(pow(v, j, m) for v in x) % m for j in range(2*d))


def regional(m, regions, j):
    return [(2**b, frozenset(v for v in group if (pow(v, j, m) >> b) & 1))
            for group in regions for b in range((m-1).bit_length())]


def read(x, rows):
    return tuple(len(x & support) for _, support in rows)


def combine(values, rows, m):
    return sum(x*w for x, (w, _) in zip(values, rows, strict=True)) % m


def clauses():
    # m=5, all clauses, including wrong labels impossible for any input.
    m = 5
    regions = (set(range(2)), set(range(2, m)))
    tested = 0
    for j in range(2):
        rows = regional(m, regions, j)
        for v in range(m):
            forbidden = [z for z in product(range(m), repeat=len(rows))
                         if combine(z, rows, m) != v]
            for size in range(m+1):
                for x in all_sets(m, size):
                    local = read(x, rows)
                    assert combine(local, rows, m) == label(x, m, 1)[j]
                    # CNF with one local count inequality per alternative.
                    ok = all(any(a != b for a, b in zip(local, bad, strict=True))
                             for bad in forbidden)
                    assert ok == (label(x, m, 1)[j] == v)
                    tested += 1
    return tested


def distances():
    pairs = 0
    for m in (5, 7, 11):
        for d in (1, 2, 3):
            for p in range(m+1):
                tags = {x: label(x, m, d) for x in all_sets(m, p)}
                for x, y in combinations(tags, 2):
                    if len(x-y) <= d:
                        assert tags[x] != tags[y]
                        pairs += 1
    return pairs


def near_witness():
    m, p = 11, 4
    witnesses = {frozenset((a*i+b) % m for i in range(1, 4))
                 for a in range(1, m) for b in range(m)}
    # Constants have image size one and are ineligible.
    hits = {x: [w for w in witnesses if w <= x] for x in all_sets(m, p)}
    examples = []
    for x, ws in hits.items():
        if len(ws) != 1:
            continue
        w = ws[0]
        assert all(not any(t <= x-{i} for t in witnesses) for i in w)
        for y, other in hits.items():
            if not other and len(w-y) == 1 and label(x,m,1) == label(y,m,1):
                assert len(x-y) > 1
                examples.append((tuple(sorted(x)), tuple(sorted(w)), tuple(sorted(y))))
    assert ((0,1,2,5), (0,1,2), (0,1,3,4)) in examples
    return len(examples), examples[0]


if __name__ == '__main__':
    print('fully expanded tests', clauses(), 'near pairs', distances())
    print('one-missing collisions, first example', near_witness())
