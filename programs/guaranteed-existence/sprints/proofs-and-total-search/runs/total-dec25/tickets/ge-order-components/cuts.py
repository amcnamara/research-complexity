"""Check nested-cut inclusion-exclusion and both majorants, including minima."""

from itertools import combinations



def subsets(items, s):
    return map(frozenset, combinations(items, s))


def verify(n):
    vertices = frozenset(range(n))
    pairs = list(combinations(range(n), 2))
    groups = [list(subsets(vertices, s)) for s in range(n+1)]
    for mask in range(1 << len(pairs)):
        win = [set() for _ in vertices]
        for bit, (a, b) in enumerate(pairs):
            if mask >> bit & 1:
                win[a].add(b)
            else:
                win[b].add(a)
        reach = [row | {i} for i, row in enumerate(win)]
        for v in vertices:
            for row in reach:
                if v in row:
                    row.update(reach[v])
        lead = sum(r == vertices for r in reach)
        max_size = max(sum(v in reach[u] for u in reach[v]) for v in vertices)
        cycles = sum((j in win[i]) == (l in win[j]) == (i in win[l])
                     for i, j, l in combinations(vertices, 3))
        cuts = []
        for k in range(1, n+1):
            for S in groups[k]:
                if all(vertices - S <= win[i] for i in S):
                    assert not cuts or cuts[-1] < S
                    cuts.append(S)
            if k < 3:
                continue
            e = sum((-1)**(s+1) for s in range(1, len(cuts)+1)
                    for _ in combinations(cuts, s))
            assert e == int(lead <= k)
            assert e + (1-e)*cycles >= 1
            if lead == 1:
                continue
            count = sum(not any(T < S and all(S-T <= win[i] for i in T)
                                for j in range(1, k+1) for T in subsets(S, j))
                        for S in (groups[k+1] if k < n else ()))
            assert e + count >= 1
            if max_size <= k:
                assert e + count == 1
    print(n, 1 << len(pairs), 'tournaments passed')


if __name__ == '__main__':
    for n in range(3, 7):
        verify(n)
