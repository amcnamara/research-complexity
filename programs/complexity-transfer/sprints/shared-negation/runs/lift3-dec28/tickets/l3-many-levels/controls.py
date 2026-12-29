"""Finite checks for local feasibility, path survival and both row cuts."""
from itertools import combinations
from functools import cache


def columns():
    # Complete graph on five vertices, singleton rank groups. Any odd
    # target vector is obtained by offsets with the fixed charge.
    vertices = range(5)
    edges = list(combinations(vertices, 2))
    stars = [sum(1 << i for i, e in enumerate(edges) if v in e) for v in vertices]
    all_checks = {k: [sum(1 << j for j in sub) for sub in combinations(vertices, k)]
                  for k in range(1, 6)}

    @cache
    def possible(slope, subset):
        # All parity right sides attained on subset by one assignment,
        # allowing unrestricted choices on the external edges.
        b = slope
        values = set()
        while True:
            values.add(sum(((star & b).bit_count() % 2) << i
                           for i, star in enumerate(stars)) & subset)
            if not b:
                return values
            b = (b-1) & slope

    checks = 0
    for slope in range(1 << len(edges)):
        for rhs in range(16):
            rhs |= (1 - rhs.bit_count() % 2) << 4
            loss = sum(1 if star & slope else (4 if (rhs >> i) & 1 else 0)
                       for i, star in enumerate(stars))
            k = min(loss, 5)
            assert any((rhs & s) not in possible(slope, s) for s in all_checks[k])
            checks += 1
    return checks


def paths():
    # Use paths on the square of a cycle with singleton groups.
    # Internal path vertices enforce equality and endpoints fix a bit.
    # Nonpath edges inside the marked part are fixed at zero.
    n = 26
    adj = [{(v+j) % n for j in (1, 2, -1, -2)} for v in range(n)]
    totals = 0
    for k in range(1, 6):
        sets = {frozenset([v]) for v in range(n)}
        for _ in range(1, k):
            sets = {s | {v} for s in sets for u in s for v in adj[u] - s}
        for s in sets:
            # Fill equality from the right-hand endpoint backwards until
            # the first missing vertex. This must permit every inside edge.
            stop = max(i for i in range(k+1) if i not in s)
            rows = {u: {v: int(stop < u <= k and abs(u-v) == 1 and 0 <= v <= k)
                        for v in adj[u]} for u in s}
            for u in s:
                if u == 0:
                    assert not any(rows[u].values())
                if u == k:
                    assert rows[u][k-1]
                if 0 < u < k:
                    assert rows[u][u-1] == rows[u][u+1]
                for v in adj[u] & s:
                    assert rows[u][v] == rows[v][u]
            totals += 1
    return totals


def cuts():
    # A batch OR of pair products responds to just the probed bit.
    # The two first-side tests differ only in the unused zero tuple.
    n = 8
    def count(x, y):
        return sum(bool(x & y & (15 << i)) for i in (0, 4))

    rows = {tuple(count(x, 1 << j) for j in range(n)) for x in range(1 << n)}
    assert len(rows) == 1 << n
    return len(rows)


def prices():
    checks = 0
    for D in range(22, 1024, 2):
        for k in range(21, D+1):
            f0 = (D-2)//7+1
            cut = (D-k+6)//7
            assert f0-(cut+1) >= 1
            checks += 1
    return checks


if __name__ == "__main__":
    print("columns", columns(), "connected restrictions", paths(),
          "rows on either cut", cuts(), "endpoint prices", prices())
