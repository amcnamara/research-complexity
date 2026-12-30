"""Check the cyclic prefix construction and the small exposed face exactly."""
from itertools import combinations


def layout(h, length):
    k, m = 4*h, 2*h
    runs = m-1-length
    # An initial run and runs of length one. One gap between consecutive runs.
    selected = set(range(length-runs+1))
    for _ in range(runs-1):
        selected.add(max(selected)+2)
    a, b = k-1, max(selected)+1
    occupied = selected | {x+1 for x in selected}
    assert len(selected) == length and occupied == set(range(m-1))
    assert a != b and {a, b}.isdisjoint(selected)

    def need(d):
        return {d, (d+1) % k} - occupied

    assert need(a) == {k-1} and need(b) == {m-1}
    return tuple(sorted(selected)) + (a, b)


def exposed(h):
    k, m = 4*h, 2*h
    for y in combinations(range(k), m):
        right = set(y)
        for i in range(k):
            yield tuple(int((i+d) % k in right) + int((i+1+d) % k in right)
                        for d in range(k))


def check():
    ncases = 0
    for h in range(2, 82):
        for l in range(h, 2*h-1):
            layout(h, l)
            ncases += 1
    tests = 0
    for h in (2, 3, 4):
        vectors = set(exposed(h))
        for l in range(h, 2*h-1):
            order = layout(h, l)
            a, b = order[-2:]
            first = {v for v in vectors if all(v[i] == 2 for i in order[:-2])}
            one = {v for v in first if v[a] == 2}
            two = {v for v in first if v[b] == 2}
            assert one and two and one.isdisjoint(two)
            tests += 1
        print("k =", 4*h, "distinct cyclic images", len(vectors))
    print(ncases, "prefixes,", tests, "exhaustive adjacent tests")


if __name__ == "__main__":
    check()
