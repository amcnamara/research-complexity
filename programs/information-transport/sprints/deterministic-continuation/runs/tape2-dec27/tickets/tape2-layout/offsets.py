"""Union of projected tag graphs at every pair of disjoint intervals."""

from itertools import combinations, product

from isolate import checks, isolated, scan, vectors


def catalogue(n):
    # Exact minimum size at most one, binary AND/OR and unary NOT.
    basic = {tuple((a >> j) & 1 for a in range(1 << n)) for j in range(n)}
    basic.update({(0,)*(1 << n), (1,)*(1 << n)})
    return (basic | {tuple(1-b for b in x) for x in basic} |
            {tuple(op(i, j) for i, j in zip(x, y))
             for x, y in combinations(basic, 2) for op in (min, max)})


def main():
    n, m, p = 5, 10, 4
    r = m-p
    words = catalogue(n)
    placements = [(i, j) for i, j in combinations(range((1 << n)-m+1), 2)
                  if i+m <= j]
    edges = {tuple(sorted((w[i:i+m], w[j:j+m])))
             for w in words for i, j in placements if w[i:i+m] != w[j:j+m]}
    assert 4*len(edges) <= (1 << (m+r))
    print('YES rows, placements, edges', len(words), len(placements), len(edges))

    all_x, all_z = vectors(p), vectors(r)
    best = None
    for d in vectors(m-1):
        base = [(x, checks(x, d, (0,)*r)) for x in all_x]
        for z in all_z:
            c = {x + tuple(a ^ b for a, b in zip(y, z)) for x, y in base}
            conflicts = {tuple(sorted(pair)) for pair in combinations(c, 2)} & edges
            if best is None or len(conflicts) < best[0]:
                best = len(conflicts), d, z, c
            if not conflicts:
                break
        if best[0] == 0:
            break
    count, d, z, c = best
    good = isolated(c, edges)
    assert count * (1 << (2*r)) <= len(edges)
    assert 2*len(good) >= 1 << p
    assert all(scan(b, p, d, z) == (b in c) for b in vectors(m))
    rejected = 0
    for a, b in product(good, c):
        if a == b:
            continue
        for i, j in placements:
            # Advance exactly once per intervening data bit to reach the check.
            head = 0
            raw = [None]*(j-i-m)
            for k in range(i+m, j):
                raw[head] = k
                head += 1
            assert head == j-(i+m) and raw == list(range(i+m, j))
            assert all(w[i:i+m] != a or w[j:j+m] != b for w in words)
            rejected += 1
    print('internal conflicts, clean tags, excluded ordered placements', count, len(good), rejected)


if __name__ == '__main__':
    main()
