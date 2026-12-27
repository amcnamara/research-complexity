"""Finite truth tables for the directed copy and helper exits."""
from collections import Counter
from itertools import product

bits = tuple(product((0, 1), repeat=2))


def val(p):
    return p[0] & p[1]


def helper(t, a, b, c, d):
    assert t == 0
    if b == 1 or c == 1:
        if a == 0:
            return "P" if b else "Q"
        return "T" if d else "U"
    return "R" if d else "S"


def clauses(t, a, b, c, d):
    return dict(P=t or a or not b, Q=a or b or not c,
                R=b or c or not d, S=b or c or d,
                T=t or not a or not d, U=t or not a or d)


def check_helpers():
    labels = Counter()
    for inputs in product(bits, repeat=5):
        values = tuple(map(val, inputs))
        if not values[0]:
            label = helper(*values)
            assert not clauses(*values)[label]
            labels[label] += 1
    assert set(labels) == set("PQRSTU")
    print("helper exits", dict(sorted(labels.items())))


def reversed_at(x, t, i, owner):
    y = x[(i+1) % 4]
    return all(not (x[i][p] and t[i][p] and (p != owner or not y[p]))
               for p in (0, 1))


def route(x, start, end):
    assert val(x[start])
    i = start
    while i != end:
        j = (i+1) % 4
        if not val(x[j]):
            assert val(x[i]) and (0 in x[j])
            return i
        i = j
    return None


def check_paths():
    counts = Counter()
    for x in product(bits, repeat=4):
        for i in range(4):
            if not val(x[i]):
                continue
            for j in range(4):
                if not val(x[j]):
                    assert route(x, i, j) is not None
                    counts["mismatch"] += 1
        for t in product(bits, repeat=4):
            for j, owner in product(range(4), range(2)):
                if not reversed_at(x, t, j, owner):
                    continue
                for i in range(4):
                    if not val(x[i]):
                        continue
                    u = route(x, i, j)
                    if u is None:
                        assert val(x[j]) and t[j][1-owner] == 0
                        counts["named source"] += 1
                    elif val(t[u]):
                        assert val(x[u]) and not val(x[(u+1) % 4])
                        counts["I"] += 1
                    else:
                        assert 0 in t[u]
                        counts["descent helper"] += 1
    print("copy routes", dict(counts))


if __name__ == "__main__":
    check_helpers()
    check_paths()
