"""Check all labelled simple graphs through six vertices and larger path controls."""
from itertools import combinations
from collections import Counter


def accepted(g, root, h):
    def neighbors(points):
        return {v for u in points for v in g[u]}

    seen = layer = {root}
    for distance in range(1, 2*h):
        layer = neighbors(layer) - seen
        seen = seen | layer
        if distance < h or len(layer) != 1:
            continue
        scan = [layer, neighbors(layer)]
        for _ in range(2, 2*h):
            scan.append(neighbors(scan[-1]) - scan[-2])
        occupied = set().union(*scan)
        if any(len(u) != 1 for u in scan) or len(occupied) < 2*h or root not in occupied:
            continue
        padded = [set()] + scan + [set()]
        if all(neighbors(z) == a | b for a, z, b in
               zip(padded, padded[1:], padded[2:])):
            return True
    return False


def components(g):
    remaining = set(range(len(g)))
    while remaining:
        stack = [remaining.pop()]
        group = set(stack)
        while stack:
            new = g[stack.pop()] & remaining
            stack.extend(new)
            group |= new
            remaining -= new
        yield group


def check(g, h):
    expected = set()
    for group in components(g):
        if len(group) == 2*h and sorted(len(g[v]) for v in group) == [1, 1] + [2]*(2*h-2):
            expected |= group
    votes = {v for v in range(len(g)) if accepted(g, v, h)}
    assert votes == expected
    return len(votes)


def exhaustive():
    count = 0
    answers = set()
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            g = [set() for _ in range(n)]
            for i, (u, v) in enumerate(pairs):
                if mask >> i & 1:
                    g[u].add(v)
                    g[v].add(u)
            count += 1
            for h in (1, 2, 3):
                b = check(g, h)
                if max(map(len, g)) <= 3 and n == 6 and h == 1:
                    answers.add(b)
    assert answers == {0, 2, 4, 6}
    print(count, "simple graphs, h = 1, 2, 3. Subcubic sizes of success set at n=6, h=1", sorted(answers))


def unions():
    cases = 0
    for h in range(1, 7):
        for k in (1, 3, 8):
            n = 2*h*(2*k+1)
            rows = []
            for copies in (k, k+1):
                g = [set() for _ in range(n)]
                for a in range(0, 2*h*copies, 2*h):
                    for i in range(a, a+2*h-1):
                        g[i].add(i+1)
                        g[i+1].add(i)
                assert check(g, h) == 2*h*copies
                # Rooted path types are the unordered distances to the ends.
                row = Counter()
                for group in components(g):
                    for v in group:
                        row[tuple(sorted((v-min(group), max(group)-v)))] += 1
                rows.append(row)
            left, right = rows
            assert left.keys() == right.keys()
            assert all(min(left[t], right[t]) >= k and (left[t]+right[t]) % 2 == 0
                       for t in left)
            assert left[0, 2*h-1]+right[0, 2*h-1] == 2*(2*k+1)
            cases += 1
    print(cases, "pairs of capped histograms")


if __name__ == "__main__":
    exhaustive()
    unions()
