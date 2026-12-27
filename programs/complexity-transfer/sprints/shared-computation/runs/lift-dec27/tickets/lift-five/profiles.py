"""Local table counts for the six link-enforcer triples."""
from itertools import product

TRIPLES = (
    ("tab", (0, 0, 1)), ("abc", (0, 0, 1)),
    ("bcd", (0, 0, 1)), ("bcd", (0, 0, 0)),
    ("tad", (0, 1, 1)), ("tad", (0, 1, 0)),
)
TABLES = tuple(product((0, 1), repeat=2))


def zeros(b, scope, pattern):
    return [dict(zip(scope, a)) for a in product((0, 1), repeat=3)
            if tuple(b[x][e] for x, e in zip(scope, a)) == pattern]


def surviving(b, blocks):
    if 0 not in b["t"] or all(blocks[1:4]) or any(len(z) >= 4 for z in blocks):
        return False
    for v in b:
        if len(set(b[v])) == 1:
            continue
        if len({z[0][v] for z in blocks if len(z) == 2 and v in z[0]}) == 2:
            return False
    return True


def score_at_a(blocks):
    # In each a half try splitting on any other coordinate,
    # using a possibly different label on each quarter.
    def half(e):
        return max(sum(max(sum(t.get("a") == e and t.get(x) == f for t in z)
                           for z in blocks)
                       for f in (0, 1)) for x in "tbcd")
    return half(0) + half(1)


def check():
    remaining = set()
    count = 0
    for tables in product(TABLES, repeat=5):
        b = dict(zip("tabcd", tables))
        blocks = [zeros(b, *c) for c in TRIPLES]
        if surviving(b, blocks):
            count += 1
            remaining.add("".join(str(u) if u == v else "m" for u, v in tables))
            assert score_at_a(blocks) >= 4
    assert remaining == {"mm10m", "mm11m", "mm1mm", "mmm1m", "mmmm0", "mmmm1"}
    print("1024 table choices,", count, "remaining, each with score at least four")
    print("profiles", sorted(remaining))


if __name__ == "__main__":
    check()
