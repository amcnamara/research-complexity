"""Strict-rank identities on one four-comparison mixture control.

The three displayed losses are direct pair indicators. This does not
evaluate the supplied comparison graph or decide any matrix rank.
"""
from itertools import combinations, product


def check(r):
    pairs = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5)]
    rows = sorted({tuple(int(i in a and j in a) for i, j in pairs)
                   for a in combinations(range(3*r), r)})
    patterns = set()
    assigned = list(product((0, 1), repeat=3))[1:]
    total = tied = small = zeros = blocks = 0
    for a, b in product(rows, repeat=2):
        for p, q in [(1, 0), (1, 1), (10**48, 1), (1, 10**64)]:
            # h=sum_i max(0,-g_i)+max(w34,w45). Common mass p+q.
            y = [p*i+q*j for i, j in zip(a, b)]
            s = [(0, g) for g in y[:3]]
            h = max(y[-2:])
            s.append((h-y[-2], h-y[-1]))
            tags = [sum(x*y for x, y in zip(t, y[:3])) for t in assigned]
            support = [int(d > 0) for pair in s for d in pair]
            flags = [int(A == 0) for A in tags]
            positive = support + flags
            patterns.add(tuple(positive))
            for l, t in enumerate(assigned):
                for j in (0, 1):
                    choice = (*t, j)
                    allowed = [int(i != b) for b in choice for i in (0, 1)]
                    target = allowed + [int(i != l) for i in range(len(tags))]
                    count = sum(x*(1-z) for x, z in zip(positive, target))
                    mismatches = sum(s[i][z] > 0 for i, z in enumerate(choice))
                    gap = sum(s[i][z] for i, z in enumerate(choice))
                    assert gap == tags[l] + h-y[3+j]
                    assert 2*gap-tags[l] >= 0
                    assert count == mismatches+flags[l] > 0
                    if tags[l]:
                        assert gap > 0 and mismatches > 0
                        blocks += 1
                    if h == y[3+j] and any(y[i] == 0 for i in range(3)):
                        tied += 1
                    if not gap:
                        assert flags[l] == count == 1
                        zeros += 1
                    small += 0 < gap*10**40 < p+q
                    total += 1
    print(f"r={r} patterns={len(patterns)} entries={total} tied={tied} "
          f"tiny positive gaps={small} zero gaps={zeros} active={blocks}")


if __name__ == "__main__":
    check(3)
    check(4)
