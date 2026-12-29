"""Check the transposed support identity of costs.md on all small one-use maps."""
from collections import Counter
from itertools import combinations, permutations

from controls import move


def inspect(m):
    totals = Counter()
    for k in range(m+1):
        for slots in combinations(range(2*m), k):
            for coords in permutations(range(m), k):
                names = dict(zip(slots, coords))
                f, g = ([names.get(i+j) for i in range(m)] for j in (0, m))
                p = [move(g, r) for r in range(1 << m)]
                for u in range(1, 1 << m):
                    if p[u]:
                        continue
                    fu = move(f, u)
                    on = p[u ^ fu] == u
                    active = p[-1] & u == u
                    transpose = sum(((u >> i) & 1) << j
                                    for i, j in enumerate(g) if j is not None)
                    misses = sum(((u & pr).bit_count() ^ (fu & r).bit_count()) & 1
                                 for r, pr in enumerate(p))
                    assert on == (active and transpose == fu)
                    assert misses == (0 if transpose == fu else 1 << (m-1))
                    totals["continue" if on else "different" if transpose != fu
                           else "inactive only"] += 1
    print(m, dict(totals))


if __name__ == "__main__":
    for width in range(1, 5):
        inspect(width)
