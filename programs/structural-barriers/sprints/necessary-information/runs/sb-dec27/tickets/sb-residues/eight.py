"""Check the four-coordinate cover and every projected table pattern at small sizes."""

from itertools import product


def boxes():
    for s in product(range(2), repeat=4):
        if any(a and b for a, b in zip(s, s[1:])):
            continue
        flags = (0, *s, 0)
        yield tuple(
            0 if selected else 2 - ((flags[i] + flags[i + 2]) % 2)
            for i, selected in enumerate(s)
        )


def expand(report, r):
    for i in range(r):
        x, y = report[2 * i:2 * i + 2]
        yield from (x, y, x ^ y)
    yield from report[2 * r:]


def check(h, b, omitted):
    words = range(1 << b)
    r = h // 3
    k = h - r
    edges = [tuple(i for i in range(h) if i % 3 != miss) for miss in range(3)]
    assert max(map(len, edges)) == k
    covered = set()
    for box in omitted:
        covered.update(product(*(edges[j] for j in box)))
    assert len(covered) == h**4
    patterns = [set() for _ in range(3)]
    for report in product(words, repeat=k):
        row = tuple(expand(report, r))
        assert len(row) == h
        for seen, e in zip(patterns, edges):
            seen.add(tuple(row[i] for i in e))
    for seen, e in zip(patterns, edges):
        assert len(seen) == len(words) ** len(e)
    return len(covered), sum(map(len, patterns))


if __name__ == "__main__":
    omitted = tuple(boxes())
    names = tuple("".join(map(str, w)) for w in omitted)
    assert names == ("2222", "2210", "2101", "1012", "1020", "0122", "0110", "0201")
    print("omissions", *names)
    for b, limit in [(1, 20), (2, 10)]:
        counts = [check(h, b, omitted) for h in range(1, limit + 1)]
        print(f"b={b}, h through {limit}: words, projected patterns", *map(sum, zip(*counts)))
